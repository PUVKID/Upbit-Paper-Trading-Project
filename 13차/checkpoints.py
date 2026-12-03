"""Strict completed-fit and completed-stage checkpoints for a future worker.

Not imported by the running revision12 service. In-flight boosting rounds cannot
be recovered; only a completed and verified fit can be reused.
"""
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import tempfile
import uuid
import warnings

from controls import atomic,read


class CheckpointError(ValueError): pass


def digest(raw): return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf-8')


def model_class():
    from xgboost import XGBRegressor
    return XGBRegressor


def runtime_fingerprint():
    import numpy
    import xgboost
    import sklearn
    import scipy
    result=subprocess.run(['nvidia-smi','--query-gpu=name,driver_version','--format=csv,noheader'],
                          capture_output=True,check=True,timeout=10)
    if not xgboost.build_info().get('USE_CUDA'):
        raise CheckpointError('CUDA build required')
    return dict(python=platform.python_version(),platform=platform.platform(),numpy=numpy.__version__,
                xgboost=xgboost.__version__,sklearn=sklearn.__version__,scipy=scipy.__version__,
                build=xgboost.build_info(),gpu=result.stdout.decode().strip())


def array_fingerprint(value):
    import numpy as np
    array=np.ascontiguousarray(value)
    if array.dtype.hasobject or not np.isfinite(array).all():
        raise CheckpointError('Only finite numeric inputs can be frozen')
    return dict(shape=list(array.shape),dtype=str(array.dtype),sha256=digest(array.tobytes()))


def name(value):
    if not isinstance(value,str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,80}',value):
        raise CheckpointError('Invalid checkpoint key')
    return value


def validate_condition(condition):
    required={'input','split','config','seed','runtime','code','preprocessing'}
    if not isinstance(condition,dict) or not required.issubset(condition):
        raise CheckpointError('Incomplete stage fingerprint')
    for key in ('input','split','config','runtime','preprocessing'):
        if not isinstance(condition[key],dict) or not condition[key]:
            raise CheckpointError('Missing fingerprint: '+key)
    if not isinstance(condition['seed'],int) or isinstance(condition['seed'],bool):
        raise CheckpointError('Missing seed')
    if any(not condition['runtime'].get(key) for key in ('python','platform','numpy','xgboost','sklearn','scipy','build','gpu')):
        raise CheckpointError('Missing measured runtime fingerprint')
    if not isinstance(condition['preprocessing'].get('kind'),str) or not condition['preprocessing']['kind']:
        raise CheckpointError('Missing preprocessing description')
    for key in ('x','y'):
        item=condition['input'].get(key,{})
        if not isinstance(item,dict) or not re.fullmatch(r'[a-f0-9]{64}',str(item.get('sha256',''))) or not item.get('shape') or not item.get('dtype'):
            raise CheckpointError('Missing actual input digest')
    if not condition['split'].get('train') or not condition['split'].get('test'):
        raise CheckpointError('Missing split boundaries')
    code=condition['code']
    if not isinstance(code,list) or not code or any(not isinstance(c,dict) or not c.get('name') or not re.fullmatch(r'[a-f0-9]{64}',str(c.get('sha256',''))) for c in code):
        raise CheckpointError('Missing code digests')
    canonical(condition)


class Checkpoints:
    def __init__(self,root):
        self.root=Path(root)
        self.root.mkdir(parents=True,exist_ok=True)
        self.new_fits=0
        self.reused_fits=0

    def slot(self,kind,key,condition):
        return self.root/kind/name(key)/digest(canonical(condition))

    def entry(self,slot,condition):
        pointer=read(slot/'index.json')
        if pointer is None: return None
        identifier=pointer.get('entry','')
        if not re.fullmatch(r'[a-f0-9]{32}',identifier): raise CheckpointError('Invalid entry pointer')
        directory=slot/identifier
        receipt=read(directory/'receipt.json')
        if not receipt or receipt.get('complete') is not True or receipt.get('condition')!=condition:
            raise CheckpointError('Incomplete or mismatching checkpoint')
        if digest(canonical(receipt))!=pointer.get('receipt_sha256'):
            raise CheckpointError('Receipt digest mismatch')
        artifacts=receipt.get('artifacts')
        if not isinstance(artifacts,dict) or not artifacts: raise CheckpointError('Missing artifacts')
        for filename,expected in artifacts.items():
            if Path(filename).name!=filename or not re.fullmatch(r'[A-Za-z0-9_-]+\.(ubj|json|npy)',filename):
                raise CheckpointError('Invalid artifact path')
            path=directory/filename
            if not path.is_file() or digest(path.read_bytes())!=expected:
                raise CheckpointError('Artifact digest mismatch: '+filename)
        return directory,receipt

    def commit(self,slot,directory,condition,artifacts,extra=None):
        receipt=dict(complete=True,condition=condition,artifacts={p:digest((directory/p).read_bytes()) for p in artifacts},
                     **(extra or {}))
        atomic(directory/'receipt.json',receipt)
        atomic(slot/'index.json',dict(entry=directory.name,receipt_sha256=digest(canonical(receipt))))

    def fit(self,*,key,x,y,split,config,seed,preprocessing,code_paths,reuse_only=False):
        import numpy as np
        x=np.array(x,copy=True,order='C'); y=np.array(y,copy=True,order='C')
        x.flags.writeable=False; y.flags.writeable=False
        split,config,preprocessing=json.loads(canonical([split,config,preprocessing]))
        if config.get('device')!='cuda:0' or config.get('tree_method')!='hist':
            raise CheckpointError('GPU-only hist training required')
        if not code_paths or not preprocessing or not split: raise CheckpointError('Incomplete fit conditions')
        condition=dict(input=dict(x=array_fingerprint(x),y=array_fingerprint(y)),split=split,
                       config=config,seed=seed,runtime=runtime_fingerprint(),preprocessing=preprocessing,
                       code=[dict(name=Path(p).name,sha256=digest(Path(p).read_bytes())) for p in code_paths],
                       checkpoint_code=digest(Path(__file__).read_bytes()))
        # Canonicalization normalizes tuples and JSON scalars for strict reload comparisons.
        condition=json.loads(canonical(condition))
        validate_condition(condition)
        slot=self.slot('fits',key,condition)
        previous=self.entry(slot,condition)
        if previous is None and reuse_only:
            raise CheckpointError('No matching completed fit; restore-only mode never starts training')
        model=model_class()(**config,random_state=seed)
        if previous:
            directory,receipt=previous
            if set(receipt['artifacts'])!={'model.ubj','preprocessing.json'}:
                raise CheckpointError('Missing finished-model artifacts')
            model.load_model(str(directory/'model.ubj'))
            self.reused_fits+=1
            return dict(model=model,reused=True,directory=str(directory),condition=condition)
        slot.mkdir(parents=True,exist_ok=True)
        directory=slot/uuid.uuid4().hex
        directory.mkdir()
        with warnings.catch_warnings():
            warnings.filterwarnings('error',message='.*(No visible GPU|not compiled with CUDA).*')
            model.fit(x,y)
        self.new_fits+=1
        if condition['input']!=dict(x=array_fingerprint(x),y=array_fingerprint(y)) or condition['code']!=[
                dict(name=Path(p).name,sha256=digest(Path(p).read_bytes())) for p in code_paths] or (
                condition['checkpoint_code']!=digest(Path(__file__).read_bytes()) or condition['runtime']!=runtime_fingerprint()):
            raise CheckpointError('Frozen conditions changed during fit; checkpoint not committed')
        device=json.loads(model.get_booster().save_config())['learner']['generic_param']['device']
        if not device.startswith('cuda'): raise CheckpointError('CPU fallback rejected; no completed checkpoint saved')
        temporary=directory/'pending.ubj'
        model.save_model(str(temporary))
        with temporary.open('r+b') as stream: os.fsync(stream.fileno())
        os.replace(temporary,directory/'model.ubj')
        atomic(directory/'preprocessing.json',preprocessing)
        self.commit(slot,directory,condition,['model.ubj','preprocessing.json'],dict(training_device=device))
        return dict(model=model,reused=False,directory=str(directory),condition=condition)

    def save_stage(self,key,condition,artifacts):
        validate_condition(condition)
        condition=json.loads(canonical(condition))
        if not artifacts: raise CheckpointError('Missing stage artifacts')
        slot=self.slot('stages',key,condition)
        slot.mkdir(parents=True,exist_ok=True)
        directory=slot/uuid.uuid4().hex; directory.mkdir()
        for filename,raw in artifacts.items():
            if not re.fullmatch(r'[A-Za-z0-9_-]+\.(json|npy)',filename) or not isinstance(raw,bytes):
                raise CheckpointError('Unsafe stage artifact')
            with (directory/filename).open('xb') as stream:
                stream.write(raw); stream.flush(); os.fsync(stream.fileno())
        self.commit(slot,directory,condition,list(artifacts))

    def restore_stage(self,key,condition):
        validate_condition(condition)
        condition=json.loads(canonical(condition))
        previous=self.entry(self.slot('stages',key,condition),condition)
        if previous is None: return None
        directory,receipt=previous
        return {filename:(directory/filename).read_bytes() for filename in receipt['artifacts']}

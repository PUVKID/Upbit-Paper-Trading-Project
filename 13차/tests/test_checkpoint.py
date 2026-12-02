import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import numpy as np

from checkpoints import Checkpoints, CheckpointError


class Model:
    fits=0
    def __init__(self,**config): self.config=config
    def fit(self,x,y): Model.fits+=1; return self
    def save_model(self,path): Path(path).write_text(json.dumps(self.config))
    def load_model(self,path): self.config=json.loads(Path(path).read_text())
    def get_booster(self): return self
    def save_config(self): return json.dumps({'learner':{'generic_param':{'device':'cuda:0'}}})


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.code=self.root/'source.py'; self.code.write_text('version1')
        self.kw=dict(key='candidate3',x=np.ones((12,2)),y=np.zeros(12),split={'train':[1,2],'test':[3,4]},
                     config={'device':'cuda:0','tree_method':'hist','n_estimators':2},seed=12,
                     preprocessing={'kind':'causal_identity','features':2},code_paths=[self.code])
        self.patch=patch('checkpoints.model_class',return_value=Model); self.patch.start()
        self.runtime=patch('checkpoints.runtime_fingerprint',return_value={'python':'test','platform':'test',
                           'numpy':'test','xgboost':'test','sklearn':'test','scipy':'test','build':{'USE_CUDA':True},'gpu':'testgpu'})
        self.runtime.start()
    def tearDown(self): self.patch.stop(); self.runtime.stop(); self.tmp.cleanup()
    def test_finished_model_restores_in_new_store_without_fit(self):
        store=Checkpoints(self.root/'cache')
        result=store.fit(**self.kw)
        before=Model.fits
        new=Checkpoints(self.root/'cache')
        restored=new.fit(**self.kw)
        self.assertEqual(Model.fits,before)
        self.assertEqual((store.new_fits,new.reused_fits),(1,1))
        self.assertFalse(result['reused']); self.assertTrue(restored['reused'])
    def test_conditions_change_never_reuses_old_fit(self):
        store=Checkpoints(self.root/'cache'); store.fit(**self.kw)
        for field,value in [('seed',99),('split',{'train':[2],'test':[9]}),('preprocessing',{'kind':'other'})]:
            changed=dict(self.kw,**{field:value})
            self.assertFalse(store.fit(**changed)['reused'])
        self.code.write_text('version2')
        self.assertFalse(store.fit(**self.kw)['reused'])
    def test_tampered_or_incomplete_model_is_rejected(self):
        store=Checkpoints(self.root/'cache'); result=store.fit(**self.kw)
        Path(result['directory'],'model.ubj').write_bytes(b'broken')
        with self.assertRaises(CheckpointError): Checkpoints(self.root/'cache').fit(**self.kw)
        Path(result['directory'],'receipt.json').unlink()
        with self.assertRaises(CheckpointError): Checkpoints(self.root/'cache').fit(**self.kw)
    def test_stage_receipts_protect_actual_outputs(self):
        store=Checkpoints(self.root/'cache')
        condition=store.fit(**self.kw)['condition']
        store.save_stage('validation',condition,{'prediction.json':b'[0.1,0.2]','metrics.json':b'{"trades":2}'})
        self.assertEqual(store.restore_stage('validation',condition)['prediction.json'],b'[0.1,0.2]')
        self.assertIsNone(store.restore_stage('validation',dict(condition,seed=2)))
        receipt=next((self.root/'cache'/'stages').rglob('metrics.json')); receipt.write_bytes(b'changed')
        with self.assertRaises(CheckpointError): store.restore_stage('validation',condition)

    def test_empty_fingerprints_cannot_be_saved_or_restored(self):
        store=Checkpoints(self.root/'cache')
        condition={key:None for key in ['input','split','config','seed','runtime','code','preprocessing']}
        with self.assertRaises(CheckpointError): store.save_stage('bad',condition,{'metrics.json':b'{}'})
        with self.assertRaises(CheckpointError): store.restore_stage('bad',condition)

    def test_restore_only_never_fits_changed_conditions(self):
        store=Checkpoints(self.root/'cache'); store.fit(**self.kw)
        before=Model.fits
        with self.assertRaises(CheckpointError): store.fit(**dict(self.kw,seed=99),reuse_only=True)
        self.assertEqual(Model.fits,before)

    def test_fit_uses_frozen_copy_and_rejects_code_change(self):
        store=Checkpoints(self.root/'cache')
        original=Model.fit
        def change_external(model,x,y):
            self.kw['x'][:]=2
            self.assertEqual(float(x.sum()),24)
            return original(model,x,y)
        with patch.object(Model,'fit',change_external): store.fit(**self.kw)
        self.kw['x'][:]=1
        self.assertTrue(store.fit(**self.kw)['reused'])
        def change_code(model,x,y):
            self.code.write_text('changed during fit')
            return original(model,x,y)
        with patch.object(Model,'fit',change_code):
            with self.assertRaises(CheckpointError): store.fit(**dict(self.kw,seed=77))

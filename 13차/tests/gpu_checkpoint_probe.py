"""Isolated serialization probe, not a market performance experiment."""
import argparse
import json
import os
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from checkpoints import Checkpoints


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('phase',choices=['interrupt','restore'])
    parser.add_argument('directory',type=Path)
    args=parser.parse_args()
    rng=np.random.default_rng(1303)
    x=rng.normal(size=(1024,18)).astype(np.float32)
    y=(x[:,0]*.02+x[:,1]*.003).astype(np.float32)
    store=Checkpoints(args.directory)
    item=store.fit(key='gpu_probe',x=x,y=y,split={'train':list(range(1024)),'test':list(range(1024,1056))},
                   config={'device':'cuda:0','tree_method':'hist','n_estimators':16,'max_depth':3,'n_jobs':2},
                   seed=1303,preprocessing={'kind':'identity','feature_count':18,'dtype':'float32'},
                   code_paths=[Path(__file__),Path(__file__).resolve().parents[1]/'checkpoints.py'],reuse_only=args.phase=='restore')
    prediction=item['model'].predict(x[:8])
    condition=item['condition']
    artifacts=store.restore_stage('prediction_probe',condition)
    if args.phase=='interrupt':
        store.save_stage('prediction_probe',condition,{'predictions.json':json.dumps(prediction.tolist()).encode()})
        print(json.dumps({'phase':'interrupted_after_completed_fit','new_fits':store.new_fits,
                          'reused_fits':store.reused_fits,'directory':item['directory']}),flush=True)
        os._exit(17)
    if artifacts is None: raise RuntimeError('Completed stage missing')
    expected=np.asarray(json.loads(artifacts['predictions.json']))
    if not np.allclose(prediction,expected,rtol=0,atol=1e-8): raise RuntimeError('Restored prediction mismatch')
    if store.new_fits!=0 or store.reused_fits!=1: raise RuntimeError('Restore unexpectedly trained')
    print(json.dumps({'phase':'restored_in_new_process','new_fits':store.new_fits,
                      'reused_fits':store.reused_fits,'prediction_match':True}),flush=True)

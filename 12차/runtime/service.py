from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import threading
import time
import traceback

from .collector import PublicFeed, collect_once
from .core import Account, MARKETS, STRATEGY_VERSION, eligible, features, trade_decision, utc
from .storage import atomic, read

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT/'work'/'runtime12'


def train_worker():
    from .learning import research_once
    def progress(value):
        atomic(WORK/'training.json',value)
    lockpath = WORK/'study.lock'
    try:
        fd = os.open(lockpath,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
    except FileExistsError:
        print('Another study owns study.lock; no duplicate GPU run',file=sys.stderr)
        return 2
    os.close(fd)
    try:
        progress(research_once(WORK,progress))
        return 0
    except Exception as error:
        progress(dict(state='error',step=0,total_steps=4,error=f'{type(error).__name__}: {error}',updated_at=utc()))
        traceback.print_exc()
        return 1
    finally:
        lockpath.unlink(missing_ok=True)


class Service:
    def __init__(self):
        WORK.mkdir(parents=True,exist_ok=True)
        self.stop = threading.Event()
        self.lock = threading.RLock()
        self.account = Account()
        self.markets = []
        self.decisions = []
        self.collection = read(WORK/'collection.json',dict(state='starting',rows=0,target_rows=30000))
        self.errors = {}
        self.model = None
        self.model_run = None
        self.child = None
        self.cycles = 0
        self.curve = []

    @contextmanager
    def writer(self):
        lockpath = WORK/'service.lock'
        fd = os.open(lockpath,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
        try:
            with os.fdopen(fd,'w') as file:
                file.write(str(os.getpid()))
            self.account = Account(read(WORK/'account.json',{}))
            self.curve = read(WORK/'curve.json',[])
            yield
        finally:
            lockpath.unlink(missing_ok=True)

    def error(self, key, error):
        with self.lock:
            self.errors[key] = f'{key}: {type(error).__name__}: {error}'
        try:
            self.publish()
        except (OSError, ValueError) as reporting_error:
            with self.lock:
                self.errors['status'] = f'status: {type(reporting_error).__name__}: {reporting_error}'
            print(self.errors['status'],file=sys.stderr,flush=True)

    def publish(self):
        with self.lock:
            paper = read(WORK/'paper.json',dict(state='starting',cash=self.account.cash,
                        initial_cash=10000000,equity=None,pnl=None,drawdown=None,trades=[]))
            paper['trades'] = paper.get('trades', [])[-100:]
            paper['decisions'] = list(self.decisions[-50:])
            paper['cycles'] = self.cycles
            paper['curve'] = self.curve[-500:]
            status = dict(revision=12,mode='spot-paper',updated_at=utc(),
                          collection=self.collection,training=read(WORK/'training.json',
                          dict(state='waiting_data',step=0,total_steps=4)),paper=paper,
                          markets=self.markets,errors=[v for k,v in self.errors.items() if k != 'status'],
                          active_model=read(WORK/'active_model.json',None),
                          runtime=dict(pid=os.getpid(),platform=sys.platform,
                                       quote_seconds=10,dashboard_poll_seconds=1,
                                       model_training='CUDA-only XGBoost',real_orders=False))
            atomic(WORK/'status.json',status)
            self.errors.pop('status',None)

    def collect(self):
        feed = PublicFeed()
        def progress(value):
            with self.lock:
                self.collection = value
                self.errors.pop('collection',None)
                atomic(WORK/'collection.json',value)
            self.publish()
        while not self.stop.is_set():
            try:
                collect_once(WORK,feed,6000,progress)
            except Exception as error:
                self.error('collection',error)
            self.stop.wait(3 if self.collection.get('rows',0)<30000 else 30)

    def load_model(self):
        meta = read(WORK/'active_model.json',None)
        if not meta:
            return None,None
        if meta.get('strategy_version') != STRATEGY_VERSION or not meta.get('accepted') or not eligible(meta.get('metrics',{})):
            raise ValueError('Active model does not match the approved execution contract')
        if meta['run'] != self.model_run:
            from xgboost import XGBRegressor
            path = (WORK/meta['path']).resolve()
            if not path.is_relative_to(WORK.resolve()/'experiments'):
                raise ValueError('Model path outside approved directory')
            if hashlib.sha256(path.read_bytes()).hexdigest() != meta['sha256']:
                raise ValueError('Active model digest mismatch')
            model = XGBRegressor()
            model.load_model(str(path))
            self.model,self.model_run = model,meta['run']
        return self.model,meta

    def paper(self, once=False):
        feed = PublicFeed()
        while not self.stop.is_set():
            try:
                markets = feed.ticker()
                prices = {r['market']:r['price'] for r in markets}
                now = time.time()
                with self.lock:
                    self.markets = markets
                    self.errors.pop('paper',None)
                    snapshot = self.account.snapshot(prices)
                    model,meta = self.load_model()
                    for market in MARKETS:
                        key = f'{market}:{int(now//300)}'
                        price = prices[market]
                        position = self.account.positions.get(market)
                        prediction,override = None,None
                        if position is None and model is not None and not self.account.halted:
                            rows = read(WORK/'data'/f'{market}.json',[])
                            x,_,times = features(rows,inference=True)
                            if not times or now-times[-1] > 650:
                                override = '완료 봉 갱신 지연'
                            else:
                                import numpy as np
                                prediction = float(model.predict(np.asarray([x[-1]],dtype=np.float32))[0])
                        age = now-datetime.fromisoformat(position['time']).timestamp() if position else 0
                        action,reason = trade_decision(position,price,age,prediction,
                                                       meta['threshold'] if meta else .0025,self.account.halted)
                        reason = override or reason
                        if action == 'sell':
                            if not self.account.sell(market,price,reason,key+':sell'):
                                action='hold'
                        elif action == 'buy':
                            budget = min(1000000,snapshot['equity']*.1)
                            if not self.account.buy(market,price,budget,reason,key+':buy'):
                                action='hold'
                        self.decisions.append(dict(time=utc(),market=market,action=action,reason=reason))
                    self.decisions = self.decisions[-50:]
                    snapshot = self.account.snapshot(prices)
                    if once:
                        snapshot['state'] = 'checked_once'
                        snapshot['reason'] = 'Single actual-quote paper decision; continuous worker is not running'
                    self.cycles += 1
                    self.curve.append(dict(time=utc(),equity=snapshot['equity']))
                    self.curve = self.curve[-500:]
                    # Persist the ledger before exposing successful decisions to the UI.
                    atomic(WORK/'account.json',snapshot)
                    atomic(WORK/'paper.json',snapshot)
                    atomic(WORK/'curve.json',self.curve)
                self.publish()
            except Exception as error:
                self.error('paper',error)
                if once:
                    return 1
            if once:
                return 0
            self.stop.wait(10)

    def train(self):
        while not self.stop.is_set():
            try:
                if self.collection.get('rows',0) >= 30000:
                    with (WORK/'training.log').open('ab') as log:
                        self.child = subprocess.Popen([sys.executable,'-B','-X','utf8','-m','runtime.service','train-once'],
                                                      cwd=ROOT,stdout=log,stderr=log)
                        started = time.monotonic()
                        while self.child.poll() is None:
                            if self.stop.wait(1) or time.monotonic()-started>3600:
                                self.child.terminate()
                                try:
                                    self.child.wait(timeout=10)
                                except subprocess.TimeoutExpired:
                                    self.child.kill()
                                    self.child.wait()
                                break
                            self.publish()
                        returncode = self.child.returncode
                        self.child = None
                        if returncode not in (0,2):
                            raise RuntimeError(f'Training worker exited with code {returncode}; see training.log')
                        if returncode == 0:
                            with self.lock:
                                self.errors.pop('training',None)
                        self.publish()
                self.stop.wait(60)
            except Exception as error:
                self.error('training',error)
                self.stop.wait(60)

    def run(self):
        with self.writer():
            self._run_locked()

    def _run_locked(self):
        threads = []
        try:
            signal.signal(signal.SIGTERM,lambda *_: self.stop.set())
            signal.signal(signal.SIGINT,lambda *_: self.stop.set())
            atomic(WORK/'service.json',dict(pid=os.getpid(),started_at=utc(),mode='spot-paper'))
            self.publish()
            for target in (self.collect,self.paper,self.train):
                thread = threading.Thread(target=target,daemon=True)
                thread.start()
                threads.append(thread)
            while not self.stop.wait(1):
                if (WORK/'STOP').exists():
                    self.stop.set()
        finally:
            self.stop.set()
            for thread in threads:
                thread.join(timeout=65)
            atomic(WORK/'service.json',dict(pid=os.getpid(),state='stopped',updated_at=utc()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('command',choices=['run','train-once','collect-once','paper-once'])
    args = parser.parse_args()
    WORK.mkdir(parents=True,exist_ok=True)
    if args.command == 'train-once':
        sys.exit(train_worker())
    elif args.command == 'paper-once':
        service = Service()
        with service.writer():
            service.collection = dict(state='ready', rows=sum(len(read(WORK/'data'/f'{m}.json',[])) for m in MARKETS),
                                      target_rows=30000,updated_at=utc())
            atomic(WORK/'collection.json',service.collection)
            sys.exit(service.paper(once=True))
    elif args.command == 'collect-once':
        result = collect_once(WORK,PublicFeed())
        print({m:len(rows) for m,rows in result.items()})
    else:
        Service().run()

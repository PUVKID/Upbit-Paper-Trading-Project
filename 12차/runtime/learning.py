from __future__ import annotations

import hashlib
from datetime import datetime, timezone
from itertools import groupby
import json
from pathlib import Path
import time
import uuid
import warnings

from .core import Account, HORIZON, MARKETS, STRATEGY_VERSION, eligible, features, trade_decision, utc
from .storage import atomic, read


def isolated_partitions(times, previous):
    times = sorted(set(times))
    if len(times) < 1000:
        raise ValueError('Insufficient common timestamps')
    cutoff = int(len(times)*.8)
    test = [t for t in times[cutoff:] if t > previous.get('last_test',0)]
    if len(test) < 200:
        raise ValueError('At least 200 unseen evaluation timestamps required')
    protected = previous.get('test_ranges',[])
    prefix = [t for t in times[:cutoff] if t+HORIZON*300 < test[0]
              and not any(a-HORIZON*300 <= t <= b+HORIZON*300 for a,b in protected)]
    split = int(len(prefix)*.75)
    tune = prefix[split:]
    train = [t for t in prefix[:split] if t+HORIZON*300 < tune[0]]
    if min(len(train),len(tune)) < 100:
        raise ValueError('Insufficient isolated training/calibration timestamps')
    return train,tune,test


def evaluate(model, samples, rows, threshold, start, end, cost_multiplier=1, allowed_times=None, include_trades=False):
    """Shared decisions on next-bar opens; intrabar ticker fills remain unmodelled."""
    import numpy as np
    predictions = []
    for market in MARKETS:
        x, y, times = samples[market]
        indices = [i for i,t in enumerate(times) if start <= t <= end and (allowed_times is None or t in allowed_times)]
        if not indices:
            continue
        scores = model.predict(np.asarray([x[i] for i in indices],dtype=np.float32))
        candles = {r['t']:r for r in rows[market]}
        for i, score in zip(indices, scores):
            t = times[i]
            if t+300 in candles:
                predictions.append((t, market, float(score), y[i], candles[t+300]))
    account = Account(cost_multiplier=cost_multiplier)
    prices = {}
    max_dd = 0.
    curve = []
    correct = count = 0
    ordered = sorted(predictions,key=lambda p:(p[0],MARKETS.index(p[1])))
    for t, group in groupby(ordered,key=lambda p:p[0]):
        group = list(group)
        prices.update({market:candle['o'] for _,market,_,_,candle in group})
        state = account.snapshot(prices)
        max_dd = max(max_dd,state['drawdown'])
        for _,market,score,target,candle in group:
            price = candle['o']
            position = account.positions.get(market)
            age = t+300-datetime.fromisoformat(position['time']).timestamp() if position else 0
            action,reason = trade_decision(position,price,age,score,threshold,account.halted)
            timestamp = datetime.fromtimestamp(t+300,timezone.utc).isoformat()
            if action == 'sell':
                account.sell(market,price,reason,f'{market}:{t}:sell',timestamp)
            elif action == 'buy':
                account.buy(market,price,min(1000000,state['equity']*.1),reason,f'{market}:{t}:buy',timestamp)
            correct += int((score > 0) == (target > 0))
            count += 1
        equity = account.mark(prices)
        account.peak = max(account.peak,equity)
        max_dd = max(max_dd,1-equity/account.peak)
        account.halted = account.halted or max_dd >= .10
        curve.append({'time':t+300,'equity':equity})
    # Close using the last available decision's opening price, never a future label price.
    for market in list(account.positions):
        account.sell(market, prices[market], 'evaluation_end', f'{market}:final')
    max_dd = max(max_dd, 1-account.cash/account.peak)
    result = dict(trades=sum(r['side']=='sell' for r in account.trades),
                **{'return':account.cash/account.initial_cash-1}, drawdown=max_dd,
                directional_accuracy=correct/count if count else None, samples=count, curve=curve[::max(1,len(curve)//300)])
    if include_trades:
        result['trade_audit'] = account.trades
    return result


def cuda_model(depth, rounds):
    from xgboost import XGBRegressor, build_info
    if not build_info().get('USE_CUDA'):
        raise RuntimeError('Installed XGBoost has no CUDA support; CPU fallback forbidden')
    return XGBRegressor(tree_method='hist', device='cuda:0', objective='reg:squarederror',
                        max_depth=depth, n_estimators=rounds, learning_rate=.03,
                        reg_lambda=20, min_child_weight=30, subsample=.8,
                        colsample_bytree=.8, random_state=1202, n_jobs=4)


def verify_cuda(model):
    config = json.loads(model.get_booster().save_config())
    device = config['learner']['generic_param']['device']
    if not device.startswith('cuda'):
        raise RuntimeError(f'GPU training required, actual device={device}')
    return device


def research_once(root: Path, progress=lambda value: None):
    import numpy as np
    rows = {m:read(root/'data'/f'{m}.json', []) for m in MARKETS}
    samples = {m:features(rows[m]) for m in MARKETS}
    if min(len(s[0]) for s in samples.values()) < 1000:
        return dict(state='waiting_data',step=0,total_steps=4,error=None,updated_at=utc())
    # Common timestamp boundaries prevent cross-coin future leakage.
    common = sorted(set.intersection(*(set(s[2]) for s in samples.values())))
    last_test = common[-1] if common else 0
    previous = read(root/'research_cursor.json', {})
    if last_test <= previous.get('last_test', 0)+86400:
        return dict(state='waiting_new_data',step=0,total_steps=4,updated_at=utc(),
                    reason='New day of completed labels required; prior test is not reused')
    # Upgrade the earlier cursor without silently forgetting its evaluated period.
    if previous and 'test_ranges' not in previous:
        old = read(root/'experiments'/previous['run']/'result.json')
        previous['test_ranges'] = [[old['test_start'],old['test_end']]]
    try:
        train_times,tune_times,test_times = isolated_partitions(common,previous)
    except ValueError as error:
        return dict(state='waiting_new_data',step=0,total_steps=4,reason=str(error),updated_at=utc())
    train_set,tune_set,test_set = set(train_times),set(tune_times),set(test_times)
    train_end,tune_start,tune_end = train_times[-1],tune_times[0],tune_times[-1]
    test_start = test_times[0]
    train_x, train_y = [], []
    for x,y,times in samples.values():
        for f,target,t in zip(x,y,times):
            if t in train_set:
                train_x.append(f)
                train_y.append(max(-.2,min(.2,target)))
    run = time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-'+uuid.uuid4().hex[:8]
    directory = root/'experiments'/run
    directory.mkdir(parents=True)
    best = None
    for step,(depth,rounds) in enumerate(((3,256),(5,256),(3,512),(5,512)),1):
        progress(dict(state='training',step=step-1,total_steps=4,run=run,updated_at=utc(),
                      train_rows=len(train_y),test_start=test_start,test_end=last_test))
        model = cuda_model(depth, rounds)
        with warnings.catch_warnings():
            warnings.filterwarnings('error',message='.*(No visible GPU|not compiled with CUDA).*')
            model.fit(np.asarray(train_x,dtype=np.float32), np.asarray(train_y,dtype=np.float32))
        device = verify_cuda(model)
        for threshold in (.0025,.004,.006,.01):
            metric = evaluate(model,samples,rows,threshold,tune_start,tune_end,allowed_times=tune_set)
            score = metric['return'] if metric['trades'] >= 10 and metric['drawdown'] < .1 else -float('inf')
            if best is None or score > best[0]:
                best = score, model, threshold, depth, rounds, device
        progress(dict(state='training',step=step,total_steps=4,run=run,updated_at=utc(),device=device))
    _, model, threshold, depth, rounds, device = best
    # Consume the test before observing it; a crash must not allow it to be retuned.
    reservation = dict(last_test=last_test,run=run,phase='reserved',
                       test_ranges=previous.get('test_ranges',[])+[[test_start,last_test]])
    atomic(root/'research_cursor.json',reservation)
    test = evaluate(model,samples,rows,threshold,test_start,last_test,allowed_times=test_set)
    stress = evaluate(model,samples,rows,threshold,test_start,last_test,2,allowed_times=test_set)
    test['stress_return'] = stress['return']
    accepted = eligible(test)
    incumbent = read(root/'active_model.json', {})
    if accepted and incumbent:
        from xgboost import XGBRegressor
        old = XGBRegressor()
        old.load_model(str(root/incumbent['path']))
        prior = evaluate(old,samples,rows,incumbent['threshold'],test_start,last_test,allowed_times=test_set)
        test['incumbent_return'] = prior['return']
        accepted = test['return'] > prior['return'] and test['drawdown'] <= max(prior['drawdown'], .02)
    model_path = directory/'model.ubj'
    model.save_model(str(model_path))
    digest = hashlib.sha256(model_path.read_bytes()).hexdigest()
    result = dict(state='complete',step=4,total_steps=4,run=run,updated_at=utc(),device=device,
                  strategy_version=STRATEGY_VERSION,
                  metrics=test,accepted=accepted,threshold=threshold,depth=depth,rounds=rounds,
                  train_rows=len(train_y),train_end=train_end,tune_start=tune_start,tune_end=tune_end,
                  test_start=test_start,test_end=last_test,
                  path=str(model_path.relative_to(root)),sha256=digest,
                  limitations=['Retrospective chronological study; not guaranteed future profit',
                               'Constant cost simulation; no order-book liquidity model'])
    atomic(directory/'result.json',result)
    if accepted:
        atomic(root/'active_model.json',result)
    atomic(root/'research_cursor.json',dict(reservation,phase='complete'))
    return result

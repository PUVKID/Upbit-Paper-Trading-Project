from __future__ import annotations

import math
from datetime import datetime, timezone

MARKETS = ('KRW-BTC', 'KRW-SOL', 'KRW-ETH', 'KRW-XRP', 'KRW-DOGE')
HORIZON = 12
FEE = .0005
SLIPPAGE = .0005
STRATEGY_VERSION = 'shared_exit_v1'


def utc():
    return datetime.now(timezone.utc).isoformat()


def positive(value):
    if not math.isfinite(value) or value <= 0:
        raise ValueError('Expected positive finite number')
    return value


def completed_candles(rows, now, interval=60):
    return sorted({r['t']: r for r in rows if r['t'] + interval <= now}.values(), key=lambda r: r['t'])


def chronological_split(n, horizon=HORIZON):
    a, b = int(n*.6), int(n*.8)
    if min(a-horizon, b-a-horizon, n-b) < 30:
        raise ValueError('Not enough independent temporal samples')
    return list(range(a-horizon)), list(range(a, b-horizon)), list(range(b, n))


def features(rows, horizon=HORIZON, inference=False):
    """All rolling features end at the decision candle; labels are separate."""
    x, y, times = [], [], []
    for i in range(192, len(rows) if inference else len(rows)-horizon):
        window = rows[i-192:i+1]
        if any(b['t']-a['t'] != 300 for a, b in zip(window, window[1:])):
            continue
        if not inference and rows[i+horizon]['t']-rows[i]['t'] != 300*horizon:
            continue
        c = positive(rows[i]['c'])
        returns = [math.log(positive(rows[j]['c'])/positive(rows[j-1]['c'])) for j in range(i-47,i+1)]
        f = [math.log(c/positive(rows[i-k]['c'])) for k in (1,3,6,12,36,72,192)]
        f += [sum(returns[-k:])/k for k in (6,12,48)]
        f += [(sum(v*v for v in returns[-k:])/k)**.5 for k in (6,12,48)]
        f += [(rows[i]['h']-rows[i]['l'])/c, (c-rows[i]['o'])/c,
              math.log1p(rows[i]['v'])-sum(math.log1p(r['v']) for r in rows[i-11:i+1])/12]
        f += [math.sin(rows[i]['t']/86400*2*math.pi), math.cos(rows[i]['t']/86400*2*math.pi)]
        if not all(math.isfinite(v) for v in f):
            continue
        x.append(f)
        y.append(None if inference else rows[i+horizon]['c']/c-1)
        times.append(rows[i]['t'])
    return x, y, times


def eligible(metrics):
    keys = ('trades','return','stress_return','drawdown')
    return all(k in metrics and math.isfinite(metrics[k]) for k in keys) and (
        metrics['trades'] >= 20 and metrics['return'] > 0 and
        metrics['stress_return'] > 0 and 0 <= metrics['drawdown'] < .10)


def trade_decision(position, price, age, prediction, threshold, halted):
    positive(price)
    if position:
        ret = price/positive(position['entry'])-1
        if halted:
            return 'sell','위험 한도'
        if ret <= -.02:
            return 'sell','손절'
        if ret >= .03:
            return 'sell','익절'
        if age >= HORIZON*300:
            return 'sell','보유 시간 종료'
        return 'hold','보유 중'
    if halted:
        return 'hold','낙폭 한도: 신규 진입 중단'
    if prediction is None:
        return 'hold','검증 모델 준비 중'
    if not math.isfinite(prediction):
        raise ValueError('Non-finite forecast')
    reason = f'예상 변동 {prediction*100:.2f}% / 진입 기준 {threshold*100:.2f}%'
    return ('buy' if prediction > threshold else 'hold'),reason


class Account:
    def __init__(self, saved=None, cost_multiplier=1):
        saved = saved or {}
        self.cost_multiplier = positive(cost_multiplier)
        self.initial_cash = 10000000
        self.cash = saved.get('cash', self.initial_cash)
        self.positions = saved.get('positions', {})
        self.trades = saved.get('trades', [])
        self.seen = set(saved.get('seen', []))
        self.peak = saved.get('peak', self.initial_cash)
        self.halted = saved.get('halted', False)

    def mark(self, prices):
        return self.cash + sum(p['quantity']*positive(prices[m]) for m,p in self.positions.items())

    def buy(self, market, price, budget, reason, key, timestamp=None):
        positive(price)
        positive(budget)
        if market not in MARKETS:
            raise ValueError('Market not allowed')
        if key in self.seen or market in self.positions or self.halted:
            return False
        budget = min(budget, self.cash, self.initial_cash*.1)
        if budget < 5000:
            return False
        execution = price*(1+SLIPPAGE*self.cost_multiplier)
        quantity = budget/(execution*(1+FEE*self.cost_multiplier))
        self.cash -= budget
        self.positions[market] = {'quantity':quantity,'entry':execution,'time':timestamp or utc(), 'budget':budget}
        self._trade(market,'buy',execution,quantity,quantity*execution*FEE*self.cost_multiplier,reason,key,timestamp)
        return True

    def sell(self, market, price, reason, key, timestamp=None):
        positive(price)
        if key in self.seen or market not in self.positions:
            return False
        p = self.positions.pop(market)
        execution = price*(1-SLIPPAGE*self.cost_multiplier)
        gross = execution*p['quantity']
        self.cash += gross*(1-FEE*self.cost_multiplier)
        self._trade(market,'sell',execution,p['quantity'],gross*FEE*self.cost_multiplier,reason,key,timestamp)
        return True

    def _trade(self, market, side, price, quantity, fee, reason, key, timestamp):
        self.seen.add(key)
        self.trades.append(dict(time=timestamp or utc(), market=market, side=side, price=price,
                                quantity=quantity, fee=fee, reason=reason, key=key))

    def snapshot(self, prices):
        equity = self.mark(prices)
        self.peak = max(self.peak, equity)
        drawdown = 1-equity/self.peak
        self.halted = self.halted or drawdown >= .10
        return dict(state='risk_halt' if self.halted else 'running', cash=self.cash,
                    equity=equity, initial_cash=self.initial_cash, pnl=equity-self.initial_cash,
                    drawdown=drawdown, peak=self.peak, halted=self.halted, positions=self.positions,
                    trades=self.trades, seen=sorted(self.seen), updated_at=utc())

from datetime import datetime, timezone
import json
import math
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError

from .core import MARKETS, completed_candles, positive, utc
from .storage import atomic, read


class PublicFeed:
    """Only public GET quotation endpoints. No order endpoint or credentials."""
    def __init__(self):
        self.last = 0.

    def get(self, endpoint, params):
        if endpoint not in ('candles/minutes/5', 'ticker'):
            raise ValueError('Public endpoint not permitted')
        for attempt in range(4):
            time.sleep(max(0, .2-(time.monotonic()-self.last)))
            self.last = time.monotonic()
            try:
                request = Request('https://api.upbit.com/v1/'+endpoint+'?'+urlencode(params),
                                  headers={'Accept':'application/json','User-Agent':'UpbitPaperResearch12'})
                with urlopen(request, timeout=15) as response:
                    raw = response.read(1024*1024+1)
                    if len(raw) > 1024*1024:
                        raise ValueError('Public response exceeds limit')
                    return json.loads(raw)
            except HTTPError as error:
                if error.code not in (429, 500, 502, 503, 504) or attempt == 3:
                    raise
                time.sleep(min(30, 2**attempt))
        raise RuntimeError('No quotation response')

    def ticker(self):
        now = time.time()
        rows = self.get('ticker', {'markets':','.join(MARKETS)})
        result = []
        for r in rows:
            if r['market'] not in MARKETS:
                raise ValueError('Unexpected ticker market')
            t = r['timestamp']/1000
            if not math.isfinite(t) or abs(now-t) > 60:
                raise ValueError('Stale ticker snapshot')
            result.append(dict(market=r['market'], price=positive(float(r['trade_price'])),
                               updated_at=datetime.fromtimestamp(t, timezone.utc).isoformat()))
        if {r['market'] for r in result} != set(MARKETS):
            raise ValueError('Incomplete ticker snapshot')
        return result

    def candles(self, market, before=None):
        params = {'market':market,'count':200}
        if before is not None:
            params['to'] = datetime.fromtimestamp(before, timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        raw = self.get('candles/minutes/5', params)
        rows = []
        for r in raw:
            if r['market'] != market:
                raise ValueError('Unexpected candle market')
            t = datetime.fromisoformat(r['candle_date_time_utc']).replace(tzinfo=timezone.utc).timestamp()
            candle = dict(t=int(t), o=float(r['opening_price']), h=float(r['high_price']),
                          l=float(r['low_price']), c=float(r['trade_price']), v=float(r['candle_acc_trade_volume']))
            for k in ('o','h','l','c'):
                positive(candle[k])
            if not math.isfinite(candle['v']) or candle['v'] < 0 or not (
                candle['l'] <= min(candle['o'], candle['c']) <= max(candle['o'],candle['c']) <= candle['h']):
                raise ValueError('Invalid OHLCV')
            rows.append(candle)
        return completed_candles(rows, time.time(), interval=300)


def collect_once(root, feed, target_rows=6000, progress=lambda value: None):
    all_rows = {}
    for market in MARKETS:
        path = root/'data'/f'{market}.json'
        old = read(path, [])
        latest = feed.candles(market)
        merged = {r['t']:r for r in old+latest}
        if len(merged) < target_rows and merged:
            older = feed.candles(market, min(merged))
            merged.update({r['t']:r for r in older})
        rows = sorted(merged.values(), key=lambda r:r['t'])
        atomic(path, rows)
        all_rows[market] = rows
        total = sum(len(v) for v in all_rows.values())+sum(
            len(read(root/'data'/f'{m}.json', [])) for m in MARKETS if m not in all_rows)
        target = target_rows*len(MARKETS)
        progress(dict(state='ready' if total >= target else 'collecting',rows=total,
                      goal_rows=min(total,target),target_rows=target,updated_at=utc()))
    return all_rows

import unittest
from runtime.core import Account, chronological_split, features, completed_candles, eligible


class SafetyTests(unittest.TestCase):
    def test_temporal_gap(self):
        a, b, c = chronological_split(1000, 12)
        self.assertLess(a[-1] + 12, b[0])
        self.assertLess(b[-1] + 12, c[0])
        self.assertEqual(c[-1], 999)

    def test_costs_reduce_cash_and_equity(self):
        account = Account()
        account.buy('KRW-BTC', 100, 100000, 'test', 'a')
        self.assertLess(account.mark({'KRW-BTC': 100}), 10000000)
        account.sell('KRW-BTC', 100, 'test', 'b')
        self.assertLess(account.cash, 10000000)
        self.assertFalse(account.positions)

    def test_duplicate_decision_cannot_rebuy(self):
        account = Account()
        account.buy('KRW-BTC', 100, 100000, 'test', 'a')
        account.buy('KRW-BTC', 100, 100000, 'test', 'a')
        self.assertEqual(len(account.trades), 1)

    def test_invalid_prices_rejected(self):
        for price in [0, -1, float('nan'), float('inf')]:
            with self.assertRaises(ValueError):
                Account().buy('KRW-BTC', price, 100000, 'test', 'a')

    def test_dedupe_and_exclude_open_candle(self):
        rows = [{'t': 0, 'c': 100}, {'t': 0, 'c': 101}, {'t': 60, 'c': 102}]
        got = completed_candles(rows, now=90)
        self.assertEqual(got, [{'t': 0, 'c': 101}])

    def test_features_causal(self):
        candles = [{'t': i*300, 'o':100+i, 'h':102+i, 'l':99+i,
                    'c':101+i, 'v':10+i} for i in range(250)]
        x, _, times = features(candles, horizon=12)
        self.assertGreater(len(x),0)
        candles[230]['c'] *= 10
        changed, _, changed_times = features(candles, horizon=12)
        k = sum(t < 230*300 for t in times)
        self.assertGreater(k,0)
        self.assertEqual(x[:k], changed[:k])
        self.assertNotEqual(x[k:],changed[k:])
        self.assertEqual(times, changed_times)

    def test_promotion_requires_cost_stress(self):
        self.assertFalse(eligible({'trades':30,'return':.02,'stress_return':-.001,'drawdown':.04}))
        self.assertFalse(eligible({'trades':1,'return':.02,'stress_return':.01,'drawdown':.04}))
        self.assertTrue(eligible({'trades':30,'return':.02,'stress_return':.01,'drawdown':.04}))


if __name__ == '__main__':
    unittest.main()

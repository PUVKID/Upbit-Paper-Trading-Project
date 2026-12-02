import unittest
from runtime.core import MARKETS, Account
from runtime.learning import evaluate


class ConstantModel:
    def __init__(self,value):
        self.value=value
    def predict(self,values):
        return [self.value]*len(values)


class EvaluationTests(unittest.TestCase):
    def fixture(self):
        times=list(range(0,300*36,300))
        samples={m:([[0]]*len(times),[.01]*len(times),times) for m in MARKETS}
        rows={m:[dict(t=t,o=100,h=100,l=100,c=100,v=1) for t in times+[times[-1]+300]] for m in MARKETS}
        return samples,rows,times

    def test_flat_prices_lose_fees_and_stress_worse(self):
        samples,rows,times=self.fixture()
        normal=evaluate(ConstantModel(.01),samples,rows,.004,times[0],times[-1])
        stress=evaluate(ConstantModel(.01),samples,rows,.004,times[0],times[-1],2)
        self.assertGreater(normal['trades'],0)
        self.assertLess(normal['return'],0)
        self.assertLess(stress['return'],normal['return'])

    def test_no_signal_no_forced_trades(self):
        samples,rows,times=self.fixture()
        got=evaluate(ConstantModel(0),samples,rows,.004,times[0],times[-1])
        self.assertEqual(got['trades'],0)
        self.assertEqual(got['return'],0)

    def test_double_costs_double_fee_rate_and_slippage(self):
        account=Account(cost_multiplier=2)
        account.buy(MARKETS[0],100,10000,'cost','a')
        trade=account.trades[0]
        self.assertAlmostEqual(trade['price'],100.1)
        self.assertAlmostEqual(trade['fee']/(trade['quantity']*trade['price']),.001)

    def test_validation_stop_and_no_same_step_reentry(self):
        samples,rows,times=self.fixture()
        for market in MARKETS:
            rows[market][2]['o']=97
        got=evaluate(ConstantModel(.01),samples,rows,.004,times[0],times[-1],include_trades=True)
        events=got['trade_audit']
        first=next(e for e in events if e['side']=='sell')
        self.assertEqual(first['reason'],'손절')
        for event in events:
            if event['side']=='sell' and event['reason']!='evaluation_end':
                self.assertFalse(any(other['side']=='buy' and other['market']==event['market'] and
                                     other['time']==event['time'] for other in events))

    def test_drawdown_halt_persists_after_recovery(self):
        account=Account()
        account.buy(MARKETS[0],100,1000000,'test','one')
        account.peak=12000000
        state=account.snapshot({MARKETS[0]:100})
        self.assertTrue(state['halted'])
        recovered=Account(state)
        self.assertFalse(recovered.buy(MARKETS[1],100,10000,'test','two'))

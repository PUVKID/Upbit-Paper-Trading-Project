from email.message import Message
from datetime import datetime, timezone
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

from runtime.core import MARKETS, trade_decision
from runtime.learning import evaluate, isolated_partitions
from runtime.service import Service
from runtime.storage import atomic
from server import trusted_request


class ReviewRegressionTests(unittest.TestCase):
    def test_old_holdout_cannot_enter_train_or_tune(self):
        times=[i*300 for i in range(3000)]
        previous={'last_test':2000*300,'test_ranges':[[1600*300,2000*300]]}
        train,tune,test=isolated_partitions(times,previous)
        protected=set(times[1600:2013])
        self.assertFalse(protected.intersection(train+tune))
        self.assertTrue(all(t>previous['last_test'] for t in test))
        self.assertLess(train[-1]+12*300,tune[0])
        self.assertLess(tune[-1]+12*300,test[0])

    def test_shared_exit_rules_no_immediate_reentry(self):
        position={'entry':100,'time':'2026-01-01T00:00:00+00:00'}
        for price,age,halted,reason in [(97,300,False,'손절'),(104,300,False,'익절'),
                                        (100,3600,False,'보유 시간 종료'),(100,300,True,'위험 한도')]:
            action,got=trade_decision(position,price,age,.2,.004,halted)
            self.assertEqual((action,got),('sell',reason))
        self.assertEqual(trade_decision(position,100,10,.2,.004,False)[0],'hold')
        self.assertEqual(trade_decision(None,100,0,.2,.004,True)[0],'hold')

    def test_untrusted_host_and_origin_rejected(self):
        for host,origin,expected in [('127.0.0.1:8765',None,True),('localhost:8765',None,True),
                                     ('evil.example:8765',None,False),('localhost:80',None,False),
                                     ('127.0.0.1:8765','https://evil.example',False)]:
            headers=Message()
            headers['Host']=host
            if origin:
                headers['Origin']=origin
            self.assertEqual(trusted_request(headers,8765),expected)
        headers=Message()
        self.assertFalse(trusted_request(headers,8765))
        headers['Host']='127.0.0.1:8765'
        headers['Host']='evil.example'
        self.assertFalse(trusted_request(headers,8765))

    def test_restore_occurs_after_writer_lock(self):
        with tempfile.TemporaryDirectory() as d, patch('runtime.service.WORK',Path(d)):
            service=Service()
            atomic(Path(d)/'account.json',{'cash':9999900,'seen':['newer-writer']})
            with service.writer():
                self.assertEqual(service.account.cash,9999900)
                self.assertIn('newer-writer',service.account.seen)
                self.assertTrue((Path(d)/'service.lock').exists())
            self.assertFalse((Path(d)/'service.lock').exists())

    def test_same_quote_path_produces_same_paper_and_validation_fills(self):
        base=1800000000
        class Model:
            def predict(self,values):
                return [.01]*len(values)
        model=Model()
        samples={m:([[0]]*3,[.01]*3,[base+i*300 for i in range(3)]) for m in MARKETS}
        rows={m:[dict(t=base+i*300,o=p,h=p,l=p,c=p,v=1)
                 for i,p in enumerate([100,100,97,100])] for m in MARKETS}
        evaluated=evaluate(model,samples,rows,.004,base,base+600,include_trades=True)
        with tempfile.TemporaryDirectory() as d,patch('runtime.service.WORK',Path(d)):
            service=Service()
            for step,price in enumerate([100,97,100]):
                now=base+(step+1)*300
                stamp=datetime.fromtimestamp(now,timezone.utc).isoformat()
                history=[dict(t=now-(193-i)*300,o=100,h=100,l=100,c=100,v=1) for i in range(193)]
                for market in MARKETS:
                    atomic(Path(d)/'data'/f'{market}.json',history)
                quotes=[dict(market=m,price=price,updated_at=stamp) for m in MARKETS]
                with patch('runtime.service.PublicFeed') as feed,patch('runtime.service.time.time',return_value=now),\
                     patch('runtime.core.utc',return_value=stamp),patch('runtime.service.utc',return_value=stamp),\
                     patch.object(service,'load_model',return_value=(model,{'threshold':.004})):
                    feed.return_value.ticker.return_value=quotes
                    with service.writer():
                        self.assertEqual(service.paper(once=True),0)
            actual=service.account.trades
            expected=[t for t in evaluated['trade_audit'] if t['reason']!='evaluation_end']
            self.assertEqual(len(actual),len(expected))
            for a,b in zip(actual,expected):
                self.assertEqual((a['market'],a['side'],a['reason'],a['time']),
                                 (b['market'],b['side'],b['reason'],b['time']))
                self.assertAlmostEqual(a['price'],b['price'])
                self.assertAlmostEqual(a['quantity'],b['quantity'])

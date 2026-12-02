from pathlib import Path
import tempfile
import unittest
from runtime.collector import collect_once
from runtime.core import MARKETS
from runtime.storage import atomic


class CollectionGoalTests(unittest.TestCase):
    def test_initial_goal_does_not_replace_accumulated_row_count(self):
        class Feed:
            def candles(self,market,before=None):
                return [{'t':1200,'o':1,'h':1,'l':1,'c':1,'v':1}]
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for market in MARKETS:
                atomic(root/'data'/f'{market}.json',[{'t':t,'o':1,'h':1,'l':1,'c':1,'v':1} for t in [0,300,600,900]])
            values=[]
            collect_once(root,Feed(),target_rows=4,progress=values.append)
            self.assertEqual(values[-1]['rows'],25)
            self.assertEqual(values[-1]['goal_rows'],20)
            self.assertEqual(values[-1]['target_rows'],20)
            self.assertEqual(values[-1]['state'],'ready')

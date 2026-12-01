import unittest,tempfile,sqlite3
from pathlib import Path
import pandas as pd
from core import initialize,metrics,briefing
class CoreTests(unittest.TestCase):
    def test_seed_and_metrics(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'test.db'; initialize(path); initialize(path)
            with sqlite3.connect(path) as c:
                p=pd.read_sql_query('SELECT * FROM projects',c); i=pd.read_sql_query('SELECT * FROM incidents',c)
            self.assertEqual(len(p),4); self.assertEqual(metrics(p,i),{'Active projects':4,'Projects at risk':2,'Open incidents':3,'Critical open incidents':2})
            self.assertIn('VPN outage',briefing(p,i))
            i.loc[i.priority=='Critical','status']='Resolved'
            self.assertEqual(metrics(p,i)['Critical open incidents'],0)
            self.assertNotIn('VPN outage',briefing(p,i))
if __name__=='__main__': unittest.main()

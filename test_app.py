import unittest
import math
from app import run

class TestTrim(unittest.TestCase):
    def setUp(self):
        self.turns=[{'id':'a','cost':3,'messages':['u','a']},{'id':'b','cost':4,'messages':['call','result']}]
    def test_recency(self):
        r=run({'budget':4,'turns':self.turns}); self.assertEqual([x['id'] for x in r['turns']],['b']); self.assertEqual(r['omitted_ids'],['a'])
    def test_all(self):
        self.assertEqual(run({'budget':7,'turns':self.turns})['used'],7)
    def test_oversized_latest(self):
        self.assertEqual(run({'budget':3,'turns':self.turns})['turns'],[])
    def test_zero_cost(self):
        self.assertEqual(run({'budget':0,'turns':[{'id':'x','cost':0,'messages':['x']}]})['used'],0)
    def test_duplicate(self):
        with self.assertRaises(ValueError): run({'budget':9,'turns':[self.turns[0],self.turns[0]]})
    def test_bad_budget(self):
        with self.assertRaises(ValueError): run({'budget':-1,'turns':[]})

if __name__ == "__main__":
    unittest.main()

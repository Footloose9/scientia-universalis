import unittest
from examples.assumption_dependencies import dependencies

class Dependencies(unittest.TestCase):
    def test_selective_retraction(self):
        r=dependencies(3,[(0,1),(1,2)])
        self.assertEqual(r["claims"],[{"edge":(0,2),"polarity":"impossible","minimal_supports":[("acyclic",)]}])
        w={x["withdrawn"]:x for x in r["withdrawals"]}
        self.assertEqual(w["acyclic"]["candidate_count"],2)
        self.assertEqual(w["acyclic"]["retracted"],r["claims"])
        self.assertEqual(w["connected"]["retracted"],[])
    def test_bridge(self):
        r=dependencies(3,[(0,1)],[(0,2)])
        self.assertEqual(r["claims"][0]["minimal_supports"],[("connected",)])
    def test_recover_inconsistent(self):
        r=dependencies(3,[(0,1),(1,2),(0,2)])
        self.assertEqual(r["status"],"inconsistent")
        self.assertEqual(r["claims"],[])
        self.assertEqual(r["withdrawals"][0]["status"],"unique")
    def test_no_assumptions(self):
        self.assertEqual(dependencies(3,assumptions=())["claims"],[])

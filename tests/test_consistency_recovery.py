import unittest
from examples.consistency_recovery import recover
from examples.constraint_registry import default_registry,Registry

class SyntheticRegistry:
    def query(self,n,r,f,*,assumptions):
        a=set(assumptions)
        return {"status":"unsat" if {"a","b"}<=a or {"b","c"}<=a else "sat"}

class RecoveryTests(unittest.TestCase):
    def test_alternative_repairs(self):
        result=recover(SyntheticRegistry(),0,assumptions=["a","b","c"])
        self.assertEqual([p["withdraw"] for p in result["proposals"]],[["b"],["a","c"]])
        self.assertTrue(all(p["minimal"] for p in result["proposals"]))
        self.assertTrue(result["complete"])
    def test_cycle(self):
        result=recover(default_registry(),3,[(0,1),(1,2),(0,2)],assumptions=["connected","acyclic"])
        self.assertEqual(result["proposals"][0]["withdraw"],["acyclic"])
        self.assertFalse(result["evidence_modified"])
    def test_observational_conflict(self):
        result=recover(default_registry(),3,[(0,1)],[(0,1)],assumptions=["connected"])
        self.assertEqual(result["proposals"],[])
        self.assertTrue(result["complete"])
    def test_unknown(self):
        result=recover(Registry(),3,assumptions=["custom"])
        self.assertFalse(result["complete"])
        self.assertEqual(result["unresolved"],[[]])

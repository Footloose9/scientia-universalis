import unittest
from examples.contradiction_diagnosis import diagnose
from examples.constraint_registry import default_registry,Registry

class DiagnosisTests(unittest.TestCase):
    def test_cycle(self):
        r=diagnose(default_registry(),3,[(0,1),(1,2),(0,2)],assumptions=["connected","acyclic"])
        self.assertEqual(r["conflict"],["acyclic"])
        self.assertTrue(r["minimal"])
    def test_observations(self):
        r=diagnose(default_registry(),3,[(0,1)],[(0,1)],assumptions=["connected"])
        self.assertEqual(r["conflict"],[])
        self.assertTrue(r["minimal"])
    def test_unknown(self):
        self.assertFalse(diagnose(Registry(),3,assumptions=["custom"])["minimal"])
    def test_satisfiable(self):
        self.assertIsNone(diagnose(default_registry(),3,assumptions=["connected","acyclic"])["conflict"])

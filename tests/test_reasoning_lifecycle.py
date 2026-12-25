import unittest
from examples.reasoning_lifecycle import Engine

class LifecycleTests(unittest.TestCase):
    def test_investigation(self):
        e=Engine(":memory:")
        try:
            args=(3,[(0,1)],[(0,2)])
            r=e.investigate(*args,assumptions=["connected"],propositions=[(1,2)])
            self.assertEqual(r["claims"][0]["status"],"necessary")
            self.assertTrue(e.investigate(*args,assumptions=["connected"])["base"]["reused"])
        finally:
            e.close()
    def test_recovery(self):
        e=Engine(":memory:")
        try:
            r=e.investigate(3,[(0,1),(1,2),(0,2)],assumptions=["connected","acyclic"])
            self.assertEqual(r["diagnosis"]["conflict"],["acyclic"])
            self.assertEqual(r["recovery"]["proposals"][0]["withdraw"],["acyclic"])
            self.assertFalse(r["evidence_modified"])
        finally:
            e.close()

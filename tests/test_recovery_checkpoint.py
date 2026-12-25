import tempfile
import unittest
from pathlib import Path
from examples.reasoning_lifecycle import Engine
from examples.recovery_checkpoint import Recovery

class RecoveryCheckpointTests(unittest.TestCase):
    def test_resume(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"knowledge.db"
            edges=[(0,1),(1,2),(0,2)]
            e=Engine(path)
            r=Recovery(e,3,edges,assumptions=["connected","acyclic"])
            first=r.advance(limit=1)
            self.assertFalse(first["complete"])
            e.close()
            e=Engine(path)
            try:
                r=Recovery(e,3,edges,assumptions=["acyclic","connected"])
                self.assertEqual(first["key"],r.key)
                result=r.advance()
                self.assertTrue(result["complete"])
                self.assertEqual(result["proposals"],[{"withdraw":["acyclic"],"minimal":True}])
                self.assertEqual(r.advance()["processed"],0)
            finally:
                e.close()

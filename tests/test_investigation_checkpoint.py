import tempfile
import unittest
from pathlib import Path
from examples.reasoning_lifecycle import Engine
from examples.investigation_checkpoint import Investigation

class CheckpointTests(unittest.TestCase):
    def test_resume(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"knowledge.db"
            e=Engine(path)
            i=Investigation(e,3,assumptions=["connected"],propositions=[(0,1),(1,2)])
            first=i.advance(limit=1)
            self.assertEqual(first["remaining"],1)
            e.close()
            e=Engine(path)
            try:
                i=Investigation(e,3,assumptions=["connected"],propositions=[(2,1),(1,0)])
                self.assertEqual(i.key,first["key"])
                self.assertTrue(i.advance()["complete"])
                self.assertEqual(len(list(i.claims())),2)
                self.assertEqual(i.advance()["processed"],0)
                self.assertNotEqual(i.key,Investigation(e,3,propositions=[(0,1),(1,2)]).key)
            finally:
                e.close()

import tempfile
import unittest
from pathlib import Path
from examples.reasoning_store import ReasoningStore,identity
from examples.constraint_registry import default_registry

class StoreTests(unittest.TestCase):
    def test_canonical(self):
        self.assertEqual(identity(3,[(1,2),(0,1)],[],["connected","acyclic"])[0],
                         identity(3,[(0,1),(1,2)],[],["acyclic","connected"])[0])
    def test_durable_reuse(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"reasoning.db"
            s=ReasoningStore(path)
            self.assertFalse(s.query(default_registry(),3,assumptions=["connected"])["reused"])
            s.close()
            s=ReasoningStore(path)
            self.assertTrue(s.query(default_registry(),3,assumptions=["connected"])["reused"])
            self.assertFalse(s.query(default_registry(),3)["reused"])
            s.close()
    def test_corruption(self):
        s=ReasoningStore(":memory:")
        s.query(default_registry(),3,assumptions=["connected"])
        with s.db:
            s.db.execute("UPDATE results SET result=?",('{"status":"sat","witness":[]}',))
        self.assertFalse(s.query(default_registry(),3,assumptions=["connected"])["reused"])
        s.close()
    def test_unknown_not_cached(self):
        s=ReasoningStore(":memory:")
        self.assertEqual(s.query(default_registry(),3,assumptions=["unsupported"])["status"],"unknown")
        self.assertEqual(s.db.execute("SELECT count(*) FROM results").fetchone()[0],0)
        s.close()

import unittest
from examples.reasoning_store import ReasoningStore

class DishonestRegistry:
    def query(self,*args,**kwargs):
        return {"status":"sat","witness":[]}

class AdversarialTests(unittest.TestCase):
    def test_rejected_result_never_escapes(self):
        s=ReasoningStore(":memory:")
        try:
            result=s.query(DishonestRegistry(),3,assumptions=["connected"])
            self.assertEqual(result["status"],"unknown")
            self.assertEqual(s.db.execute("SELECT count(*) FROM results").fetchone()[0],0)
        finally:
            s.close()

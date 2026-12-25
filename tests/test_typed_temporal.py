import unittest
from examples.typed_temporal import analyze

def edge(a,b,r="precedes"):
    return {"source":a,"target":b,"relation":r,"evidence":"synthetic"}

class TypedTemporalTests(unittest.TestCase):
    def test_transitive(self):
        result=analyze(["a","b","c"],[edge("a","b"),edge("b","c")])
        self.assertIn({"source":"a","target":"c","relation":"precedes","witness":["a","b","c"]},result["conditional_precedence"])
        self.assertFalse(result["historical_existence_established"])
    def test_cycle(self):
        result=analyze(["a","b"],[edge("a","b"),edge("b","a")])
        self.assertFalse(result["precedence_consistent"])
        self.assertEqual(result["conditional_precedence"],[])
    def test_relation_separation(self):
        result=analyze(["a","b","c"],[edge("a","b","consumes"),edge("b","c")])
        self.assertEqual(len(result["conditional_precedence"]),1)
    def test_unknown_identity(self):
        with self.assertRaises(ValueError):
            analyze(["a"],[edge("a","b")])

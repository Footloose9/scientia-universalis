import unittest
from examples.closure_falsification import assess

class Falsification(unittest.TestCase):
    def test_triangle_false_absence(self):
        r=assess(3,[(0,1),(1,2),(0,2)],[(0,1),(1,2)],require_acyclic=True)
        self.assertEqual(r["false_negative"],1)
    def test_disconnected_false_presence(self):
        r=assess(3,[(0,1)],[(0,1)],[(0,2)],require_connected=True)
        self.assertEqual(r["false_positive"],1)
    def test_unconstrained_families(self):
        families=[(3,[(0,1),(1,2)]),(3,[(0,1),(1,2),(0,2)]),(4,[(0,1),(1,2),(2,3),(0,3)]),(4,[(0,1),(0,2),(0,3)]),(4,[(0,2),(0,3),(1,2),(1,3)])]
        for n,truth in families:
            with self.subTest(truth=truth):
                r=assess(n,truth,truth[:1])
                self.assertEqual((r["false_positive"],r["false_negative"]),(0,0))
    def test_contradictory_truth(self):
        with self.assertRaises(ValueError):
            assess(3,[],[(0,1)])
    def test_inconsistent(self):
        r=assess(3,[(0,1),(1,2),(0,2)],[(0,1),(1,2),(0,2)],require_acyclic=True)
        self.assertIsNone(r["false_negative"])

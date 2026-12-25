import unittest
from examples.conditional_closure import closure

class ConditionalClosure(unittest.TestCase):
    def test_path_bridge(self):
        required=[(0,1),(2,3)]
        forbidden=[(0,2),(0,3),(1,3)]
        plain=closure(4,required,forbidden)
        conditional=closure(4,required,forbidden,require_connected=True)
        self.assertEqual(plain["ambiguous"],[(1,2)])
        self.assertEqual(conditional["necessary"],[(1,2)])
        self.assertEqual(conditional["conditional_count"],1)
    def test_triangle_ambiguity(self):
        r=closure(3,require_connected=True)
        self.assertEqual(r["conditional_count"],4)
        self.assertEqual(r["necessary"],[])
        self.assertEqual(len(r["ambiguous"]),3)
    def test_inconsistent_assumption(self):
        r=closure(3,[(0,1)],[(0,2),(1,2)],require_connected=True)
        self.assertEqual(r["status"],"inconsistent")
        self.assertIsNone(r["necessary"])
    def test_star(self):
        r=closure(4,[(0,1),(0,2)],[(1,2),(1,3),(2,3)],require_connected=True)
        self.assertEqual(r["necessary"],[(0,3)])

    def test_tree_assumption_false_discovery(self):
        observed=[(0,1),(1,2)]
        r=closure(3,observed,require_connected=True,require_acyclic=True)
        self.assertEqual(r["impossible"],[(0,2)])
        # A triangle is a valid observational completion, but falsifies the tree assumption.
        truth=set(observed+[(0,2)])
        self.assertEqual(len(truth & set(r["impossible"])),1)
        self.assertEqual(closure(3,observed)["ambiguous"],[(0,2)])
    def test_cycle_falsifies_acyclicity(self):
        r=closure(3,[(0,1),(1,2),(0,2)],require_acyclic=True)
        self.assertEqual(r["status"],"inconsistent")
        self.assertEqual(r["assumptions"],["acyclic"])
    def test_tree_family(self):
        r=closure(4,require_connected=True,require_acyclic=True)
        self.assertEqual(r["conditional_count"],16)
        self.assertEqual(r["necessary"],[])
        self.assertEqual(len(r["ambiguous"]),6)

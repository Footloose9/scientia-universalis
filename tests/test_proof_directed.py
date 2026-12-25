import unittest
from itertools import combinations, product
from examples.proof_directed import classify_edge, feasible
from examples.conditional_closure import closure

class ProofDirected(unittest.TestCase):
    def test_exhaustive_equivalence(self):
        edges=list(combinations(range(4),2))
        for states in product(range(3),repeat=len(edges)):
            r=[e for e,s in zip(edges,states) if s==1]
            f=[e for e,s in zip(edges,states) if s==2]
            for c,a in product((False,True),repeat=2):
                ref=closure(4,r,f,require_connected=c,require_acyclic=a)
                for e,s in zip(edges,states):
                    if s:
                        continue
                    expected="inconsistent" if ref["status"]=="inconsistent" else next(k for k in ("necessary","impossible","ambiguous") if e in ref[k])
                    self.assertEqual(classify_edge(4,e,r,f,connected=c,acyclic=a)["status"],expected)
    def test_large_sparse_witness(self):
        n=1000
        r=feasible(n,connected=True,acyclic=True)
        self.assertEqual(r["status"],"sat")
        self.assertEqual(len(r["witness"]),n-1)
    def test_required_cycle(self):
        self.assertEqual(feasible(3,[(0,1),(1,2),(0,2)],acyclic=True)["status"],"unsat")

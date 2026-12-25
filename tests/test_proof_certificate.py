import json
import unittest
from examples.proof_certificate import issue,validate,digest

class CertificateTests(unittest.TestCase):
    def test_roundtrip(self):
        p=issue(3,[],[],["connected"],{"status":"sat","witness":[[0,1],[1,2]]})
        self.assertTrue(validate(json.loads(json.dumps(p)),p["query_key"]))
        self.assertFalse(validate(p,"wrong"))
    def test_forged_claim(self):
        p=issue(3,[],[],["connected"],{"status":"sat","witness":[[0,1],[1,2]]})
        p["claim"]["witness"]=[]
        p["digest"]=digest({k:v for k,v in p.items() if k!="digest"})
        self.assertFalse(validate(p))
    def test_unsat(self):
        p=issue(2,[(0,1)],[(0,1)],[],{"status":"unsat"})
        self.assertTrue(validate(p))
    def test_unverified(self):
        with self.assertRaises(ValueError):
            issue(3,[],[],["connected"],{"status":"unsat"})

    def test_exhaustive_three_vertex_claims(self):
        from itertools import combinations, product
        from examples.proof_verification import verify

        n = 3
        edges = list(combinations(range(n), 2))
        graphs = [set(e for e, bit in zip(edges, bits) if bit)
                  for bits in product((False, True), repeat=len(edges))]
        for required, forbidden in product(graphs, repeat=2):
            for connected, acyclic in product((False, True), repeat=2):
                assumptions = [name for name, enabled in
                               (("connected", connected), ("acyclic", acyclic)) if enabled]
                # On exactly three vertices, connectivity requires at least two
                # edges and a cycle exists exactly when all three are present.
                witnesses = [g for g in graphs if required <= g and not g & forbidden
                             and (not connected or len(g) >= 2)
                             and (not acyclic or len(g) < 3)]
                with self.subTest(required=required, forbidden=forbidden, assumptions=assumptions):
                    self.assertEqual(verify(n, required, forbidden, assumptions,
                                            {"status": "unsat"}), not witnesses)
                    for graph in graphs:
                        self.assertEqual(verify(n, required, forbidden, assumptions,
                                                {"status": "sat", "witness": sorted(graph)}),
                                         graph in witnesses)

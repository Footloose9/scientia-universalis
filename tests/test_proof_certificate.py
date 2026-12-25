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

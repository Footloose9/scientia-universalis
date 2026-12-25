import unittest
from examples.constraint_registry import Registry,Solver,graph_solver

class TrustTests(unittest.TestCase):
    def test_dishonest_callback(self):
        r=Registry()
        r.register(Solver("false",frozenset({"connected"}),lambda *a:{"status":"sat","witness":[]},lambda *a:True))
        self.assertEqual(r.query(3,assumptions=["connected"])["status"],"unknown")
    def test_malformed_fallback(self):
        r=Registry()
        r.register(Solver("malformed",frozenset({"connected"}),lambda *a:None))
        r.register(Solver("graph",frozenset({"connected"}),graph_solver))
        self.assertEqual(r.query(3,assumptions=["connected"])["solver"],"graph")

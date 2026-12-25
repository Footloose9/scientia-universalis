import unittest
from examples.constraint_registry import Registry,Solver,default_registry,classify,graph_solver

from examples.proof_verification import verify

class RegistryTests(unittest.TestCase):
    def test_unsupported(self):
        r=default_registry().query(3,assumptions=("bipartite",))
        self.assertEqual(r["status"],"unknown")
    def test_fallback(self):
        registry=Registry()
        registry.register(Solver("inconclusive",frozenset({"connected"}),lambda *args: {"status":"unknown"}))
        registry.register(Solver("graph",frozenset({"connected","acyclic"}),graph_solver,verify))
        r=registry.query(3,assumptions=("connected",))
        self.assertEqual(r["status"],"sat")
        self.assertEqual(r["attempts"],["inconclusive","graph"])
    def test_unknown_not_impossible(self):
        self.assertEqual(classify(Registry(),3,(0,1))["status"],"undetermined")
    def test_bridge(self):
        r=classify(default_registry(),3,(1,2),[(0,1)],[(0,2)],assumptions=("connected",))
        self.assertEqual(r["status"],"necessary")
    def test_extension(self):
        registry=default_registry()
        registry.register(Solver("custom",frozenset({"custom"}),lambda *args: {"status":"unknown"}))
        self.assertEqual(registry.query(3,assumptions=("custom",))["attempts"],["custom"])
    def test_reject_false_witness(self):
        registry=Registry()
        registry.register(Solver("bad",frozenset({"connected"}),lambda *args: {"status":"sat","witness":[]},verify))
        self.assertEqual(registry.query(3,assumptions=("connected",))["status"],"unknown")
    def test_reject_false_unsat(self):
        registry=Registry()
        registry.register(Solver("bad",frozenset(),lambda *args: {"status":"unsat"},verify))
        self.assertEqual(registry.query(3)["status"],"unknown")

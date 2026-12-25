"""Solver selection by declared constraint coverage, not graph size."""
from dataclasses import dataclass
from .proof_directed import feasible
from .proof_verification import verify
from time import perf_counter_ns

@dataclass(frozen=True)
class Solver:
    name: str
    constraints: frozenset
    solve: object
    verifier: object = None

class Registry:
    def __init__(self):
        self._solvers={}
        self.metrics={}
        self.telemetry=None
    def register(self, solver):
        if solver.name in self._solvers:
            raise ValueError("duplicate solver")
        self._solvers[solver.name]=solver
    def query(self,n,required=(),forbidden=(),*,assumptions=()):
        active=frozenset(assumptions)
        r,f=tuple(map(tuple,required)),tuple(map(tuple,forbidden))
        attempts=[]
        solvers=[s for s in self._solvers.values() if active<=s.constraints]
        key=self.telemetry.workload(n,r,f,active) if self.telemetry else None
        if self.telemetry:
            solvers=self.telemetry.rank(key,solvers)
        for solver in solvers:
            if not active<=solver.constraints:
                continue
            start=perf_counter_ns()
            try:
                result=solver.solve(n,r,f,active)
                status=result.get("status") if isinstance(result,dict) else None
                accepted=status in {"sat","unsat"} and verify(n,r,f,active,result)
            except (ValueError,TypeError,KeyError,IndexError,ArithmeticError):
                accepted=False
            elapsed=perf_counter_ns()-start
            if not self.telemetry:
                self.metrics.setdefault(solver.name,[]).append(elapsed)
            attempts.append(solver.name)
            if self.telemetry:
                self.telemetry.record(key,solver.name,accepted,perf_counter_ns()-start)
            if accepted:
                return {**result,"solver":solver.name,"attempts":attempts}
        return {"status":"unknown","reason":"no decisive compatible solver","attempts":attempts}

def graph_solver(n,r,f,active):
    return feasible(n,r,f,connected="connected" in active,acyclic="acyclic" in active)

def default_registry():
    registry=Registry()
    registry.register(Solver("graph-extremal-v1",frozenset({"connected","acyclic"}),graph_solver,verify))
    return registry

def classify(registry,n,edge,required=(),forbidden=(),*,assumptions=()):
    r,f=tuple(map(tuple,required)),tuple(map(tuple,forbidden))
    e=tuple(edge)
    p=registry.query(n,r+(e,),f,assumptions=assumptions)
    q=registry.query(n,r,f+(e,),assumptions=assumptions)
    status={("sat","sat"):"ambiguous",("sat","unsat"):"necessary",
            ("unsat","sat"):"impossible",("unsat","unsat"):"inconsistent"}.get((p["status"],q["status"]),"undetermined")
    return {"status":status,"present":p,"absent":q}

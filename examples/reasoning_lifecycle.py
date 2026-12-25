"""Integrated graph reasoning lifecycle with persistent verified query reuse."""
from .constraint_registry import default_registry,classify
from .reasoning_store import ReasoningStore
from .solver_telemetry import Telemetry
from .contradiction_diagnosis import diagnose
from .consistency_recovery import recover

class Engine:
    def __init__(self,path,registry=None):
        self.registry=registry if registry is not None else default_registry()
        self.store=ReasoningStore(path)
        self.registry.telemetry=Telemetry(self.store.db)
    def close(self):
        self.store.close()
    def query(self,n,required=(),forbidden=(),*,assumptions=()):
        return self.store.query(self.registry,n,required,forbidden,assumptions=assumptions)
    def investigate(self,n,required=(),forbidden=(),*,assumptions=(),propositions=()):
        r,f=tuple(map(tuple,required)),tuple(map(tuple,forbidden))
        a=tuple(sorted(set(assumptions)))
        base=self.query(n,r,f,assumptions=a)
        report={"base":base,"assumptions":a,"claims":[],"evidence_modified":False}
        if base["status"]=="unsat":
            report["diagnosis"]=diagnose(self,n,r,f,assumptions=a)
            report["recovery"]=recover(self,n,r,f,assumptions=a)
        elif base["status"]=="sat":
            for edge in propositions:
                report["claims"].append({"edge":tuple(edge),**classify(self,n,edge,r,f,assumptions=a)})
        return report

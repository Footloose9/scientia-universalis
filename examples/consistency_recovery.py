"""Enumerate inclusion-minimal assumption withdrawals without changing evidence."""
from .contradiction_diagnosis import diagnose

def recover(registry,n,required=(),forbidden=(),*,assumptions=(),frontier=None):
    r,f=tuple(map(tuple,required)),tuple(map(tuple,forbidden))
    active=frozenset(assumptions)
    pending=[frozenset()] if frontier is None else [frozenset(x) for x in frontier]
    seen=set()
    repairs=[]
    unresolved=[]
    while pending:
        removed=pending.pop()
        if not removed<=active:
            raise ValueError("invalid withdrawal")
        if removed in seen or any(x<=removed for x in repairs):
            continue
        seen.add(removed)
        d=diagnose(registry,n,r,f,assumptions=active-removed)
        if d["status"]=="sat":
            repairs=[x for x in repairs if not removed<x]
            repairs.append(removed)
        elif d["status"]=="unsat":
            for a in d["conflict"]:
                pending.append(removed|{a})
        else:
            unresolved.append(removed)
    # Independently check minimality, including when other branches are unknown.
    proposals=[]
    for removed in repairs:
        checks={a:registry.query(n,r,f,assumptions=active-(removed-{a}))["status"] for a in removed}
        proposals.append({"withdraw":sorted(removed),"minimal":all(s=="unsat" for s in checks.values()),"checks":checks})
    return {"proposals":sorted(proposals,key=lambda x:(len(x["withdraw"]),x["withdraw"])),
            "unresolved":[sorted(x) for x in unresolved],
            "complete":not unresolved and frontier is None,
            "evidence_modified":False}

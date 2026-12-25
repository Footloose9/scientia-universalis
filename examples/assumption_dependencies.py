"""Exact assumption supports within the declared finite graph universe."""
from itertools import combinations
from .conditional_closure import closure

def dependencies(n, required=(), forbidden=(), *, assumptions=("connected","acyclic"), **limits):
    required, forbidden = tuple(required), tuple(forbidden)
    if len(set(assumptions)) != len(assumptions) or not set(assumptions)<= {"connected","acyclic"}:
        raise ValueError("invalid assumptions")
    subsets=[s for k in range(len(assumptions)+1) for s in combinations(sorted(assumptions),k)]
    states={s:closure(n,required,forbidden,require_connected="connected" in s,
                      require_acyclic="acyclic" in s,**limits) for s in subsets}
    full=states[tuple(sorted(assumptions))]
    claims=[]
    if full["status"]!="inconsistent":
        for polarity in ("necessary","impossible"):
            for edge in full[polarity]:
                supports=[]
                for s in subsets:
                    if states[s]["status"]!="inconsistent" and edge in states[s][polarity]:
                        if not any(set(t)<=set(s) for t in supports):
                            supports.append(s)
                claims.append({"edge":edge,"polarity":polarity,"minimal_supports":supports})
    withdrawals=[]
    for a in sorted(assumptions):
        remaining=tuple(sorted(set(assumptions)-{a}))
        state=states[remaining]
        withdrawals.append({"withdrawn":a,"status":state["status"],
                            "candidate_count":state["conditional_count"],
                            "retracted":[c for c in claims if not any(set(s)<=set(remaining) for s in c["minimal_supports"])]})
    return {"status":full["status"],"candidate_count":full["conditional_count"],
            "claims":claims,"withdrawals":withdrawals}

"""Exact conditional closure over the existing bounded completion universe."""
from .graph_inference import enumerate_graph_completions

def connected(n, edges):
    if n == 0:
        return False
    seen = {0}
    while True:
        expanded = seen | {b for a,b in edges if a in seen} | {a for a,b in edges if b in seen}
        if expanded == seen:
            return len(seen) == n
        seen = expanded

def closure(n, required=(), forbidden=(), *, require_connected=False, **limits):
    required, forbidden = tuple(required), tuple(forbidden)
    candidates = enumerate_graph_completions(n, required, forbidden, **limits)
    admitted = [set(c) for c in candidates if not require_connected or connected(n,c)]
    if not admitted:
        return {"status":"inconsistent","unconstrained_count":len(candidates),
                "conditional_count":0,"necessary":None,"impossible":None,"ambiguous":None}
    universe = {(a,b) for a in range(n) for b in range(a+1,n)}
    necessary = set.intersection(*admitted)
    possible = set.union(*admitted)
    observed = {tuple(sorted(e)) for e in required}
    absent = {tuple(sorted(e)) for e in forbidden}
    return {"status":"unique" if len(admitted)==1 else "ambiguous",
            "unconstrained_count":len(candidates),"conditional_count":len(admitted),
            "assumption":"connected" if require_connected else "none",
            "necessary":sorted(necessary-observed),
            "impossible":sorted(universe-possible-absent),
            "ambiguous":sorted(possible-necessary)}

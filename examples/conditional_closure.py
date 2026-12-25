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

def acyclic(n, edges):
    parent = list(range(n))
    def root(a):
        while parent[a] != a:
            a = parent[a]
        return a
    for a,b in edges:
        x,y = root(a),root(b)
        if x == y:
            return False
        parent[x] = y
    return True

def closure(n, required=(), forbidden=(), *, require_connected=False, require_acyclic=False, **limits):
    required, forbidden = tuple(required), tuple(forbidden)
    candidates = enumerate_graph_completions(n, required, forbidden, **limits)
    assumptions = [name for name, enabled in (("connected", require_connected), ("acyclic", require_acyclic)) if enabled]
    admitted = [set(c) for c in candidates if (not require_connected or connected(n,c)) and (not require_acyclic or acyclic(n,c))]
    if not admitted:
        return {"status":"inconsistent","unconstrained_count":len(candidates),
                "conditional_count":0,"assumptions":assumptions,"necessary":None,"impossible":None,"ambiguous":None}
    universe = {(a,b) for a in range(n) for b in range(a+1,n)}
    necessary = set.intersection(*admitted)
    possible = set.union(*admitted)
    observed = {tuple(sorted(e)) for e in required}
    absent = {tuple(sorted(e)) for e in forbidden}
    return {"status":"unique" if len(admitted)==1 else "ambiguous",
            "unconstrained_count":len(candidates),"conditional_count":len(admitted),
            "assumptions":assumptions,
            "necessary":sorted(necessary-observed),
            "impossible":sorted(universe-possible-absent),
            "ambiguous":sorted(possible-necessary)}

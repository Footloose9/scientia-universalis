"""Proof-directed graph feasibility using extremal witnesses.

No enumeration ceiling. Explicit graph universe construction remains quadratic.
"""
from itertools import combinations
from .graph_profiles import normalize_simple_graph

def feasible(n, required=(), forbidden=(), *, connected=False, acyclic=False):
    if type(n) is not int or n < 0:
        raise ValueError("invalid vertex count")
    r=set(normalize_simple_graph(n,required))
    f=set(normalize_simple_graph(n,forbidden))
    if r&f:
        return {"status":"unsat","reason":"contradictory observations"}
    parent=list(range(n))
    def root(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    def join(a,b):
        x,y=root(a),root(b)
        if x==y:
            return False
        parent[x]=y
        return True
    witness=set(r)
    for a,b in sorted(r):
        if not join(a,b) and acyclic:
            return {"status":"unsat","reason":"required cycle"}
    if connected:
        if n==0:
            return {"status":"unsat","reason":"empty graph disconnected"}
        for a,b in combinations(range(n),2):
            if (a,b) not in f and join(a,b):
                witness.add((a,b))
        if any(root(i)!=root(0) for i in range(n)):
            return {"status":"unsat","reason":"allowed graph disconnected"}
    return {"status":"sat","witness":sorted(witness)}

def classify_edge(n, edge, required=(), forbidden=(), **constraints):
    r,f=tuple(required),tuple(forbidden)
    e=tuple(normalize_simple_graph(n,[edge]))[0]
    present=feasible(n,set(r)|{e},f,**constraints)
    absent=feasible(n,r,set(f)|{e},**constraints)
    states=(present["status"],absent["status"])
    status={("sat","sat"):"ambiguous",("sat","unsat"):"necessary",
            ("unsat","sat"):"impossible",("unsat","unsat"):"inconsistent"}[states]
    return {"status":status,"present":present,"absent":absent}

"""Conditional precedence reasoning; observations retain their provenance."""
from collections import defaultdict

RELATIONS={"consumes","implements","supersedes","equivalent","conflicts","precedes"}

def analyze(nodes,observations):
    nodes=list(nodes)
    if any(not isinstance(n,str) or not n.strip() for n in nodes) or len(set(nodes))!=len(nodes):
        raise ValueError("invalid node identities")
    universe=set(nodes)
    adjacency=defaultdict(set)
    evidence=[]
    for observation in observations:
        a,b=observation["source"],observation["target"]
        relation=observation["relation"]
        ref=observation["evidence"]
        if a not in universe or b not in universe or relation not in RELATIONS or not isinstance(ref,str) or not ref.strip():
            raise ValueError("invalid observation")
        evidence.append(dict(observation))
        if relation=="precedes":
            adjacency[a].add(b)
    closure=[]
    cycles=[]
    for start in sorted(nodes):
        paths={start:[start]}
        pending=[start]
        while pending:
            current=pending.pop(0)
            for target in sorted(adjacency[current]):
                if target==start:
                    cycles.append(paths[current]+[start])
                elif target not in paths:
                    paths[target]=paths[current]+[target]
                    pending.append(target)
        for target,path in sorted(paths.items()):
            if target!=start:
                closure.append({"source":start,"target":target,"relation":"precedes","witness":path})
    return {"schema":"typed-temporal-v1","observations":evidence,"precedence_consistent":not cycles,"cycle_witnesses":cycles,"conditional_precedence":closure if not cycles else [],"evidence_authenticated":False,"historical_existence_established":False}

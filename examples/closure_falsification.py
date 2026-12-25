"""Finite falsification experiment; ground truth is supplied, not inferred."""
from .conditional_closure import closure
from .graph_profiles import normalize_simple_graph

def assess(n, truth, required=(), forbidden=(), **assumptions):
    truth=set(normalize_simple_graph(n,truth))
    required=normalize_simple_graph(n,required)
    forbidden=normalize_simple_graph(n,forbidden)
    if not set(required)<=truth or set(forbidden)&truth:
        raise ValueError("ground truth contradicts observations")
    result=closure(n,required,forbidden,**assumptions)
    if result["status"]=="inconsistent":
        return {"status":"inconsistent","false_positive":None,"false_negative":None}
    positive=set(result["necessary"])
    negative=set(result["impossible"])
    return {"status":result["status"],"positive_claims":len(positive),
            "negative_claims":len(negative),"false_positive":len(positive-truth),
            "false_negative":len(negative&truth)}

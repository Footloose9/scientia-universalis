"""Exhaustive finite experiment over graph truths and observation masks."""
from itertools import combinations, product
from .conditional_closure import closure, connected, acyclic

def experiment(n=4):
    if type(n) is not int or not 1 <= n <= 4:
        raise ValueError("reference experiment supports one to four vertices")
    edges=tuple(combinations(range(n),2))
    totals={name:dict(cases=0,inconsistent=0,excluded_truth=0,
                      false_presence=0,false_absence=0,ambiguity_removed=0)
            for name in ("connected","acyclic","tree")}
    for states in product(range(3),repeat=len(edges)):
        required=[e for e,s in zip(edges,states) if s==1]
        forbidden=[e for e,s in zip(edges,states) if s==2]
        base=closure(n,required,forbidden)
        unknown=base["ambiguous"]
        for name,c,a in (("connected",True,False),("acyclic",False,True),("tree",True,True)):
            result=closure(n,required,forbidden,require_connected=c,require_acyclic=a)
            row=totals[name]
            for bits in product((False,True),repeat=len(unknown)):
                truth=set(required)|{e for e,b in zip(unknown,bits) if b}
                row["cases"]+=1
                if (c and not connected(n,truth)) or (a and not acyclic(n,truth)):
                    row["excluded_truth"]+=1
                if result["status"]=="inconsistent":
                    row["inconsistent"]+=1
                    continue
                row["false_presence"]+=len(set(result["necessary"])-truth)
                row["false_absence"]+=len(set(result["impossible"])&truth)
                row["ambiguity_removed"]+=len(unknown)-len(result["ambiguous"])
    return totals

if __name__=="__main__":
    import json
    print(json.dumps(experiment(),indent=2,sort_keys=True))

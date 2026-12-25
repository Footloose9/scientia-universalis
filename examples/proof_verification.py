"""Independent traversal-based verification, without invoking the solver."""
from .graph_profiles import normalize_simple_graph

def components(n,edges):
    adj=[[] for _ in range(n)]
    for a,b in edges:
        adj[a].append(b)
        adj[b].append(a)
    unseen=set(range(n))
    count=0
    while unseen:
        count+=1
        stack=[unseen.pop()]
        while stack:
            for v in adj[stack.pop()]:
                if v in unseen:
                    unseen.remove(v)
                    stack.append(v)
    return count

def allowed_connected(n,forbidden):
    """Traverse the implicit complement graph without materializing its edges."""
    if not n:
        return False
    unseen=set(range(1,n))
    stack=[0]
    while stack and unseen:
        u=stack.pop()
        reached={v for v in unseen if (min(u,v),max(u,v)) not in forbidden}
        unseen.difference_update(reached)
        stack.extend(reached)
    return not unseen

def verify(n,required,forbidden,active,result):
    if type(n) is not int or n<0 or not set(active)<={"connected","acyclic"}:
        return False
    r=set(normalize_simple_graph(n,required))
    f=set(normalize_simple_graph(n,forbidden))
    if result["status"]=="sat":
        w=set(normalize_simple_graph(n,result["witness"]))
        if not r<=w or w&f:
            return False
        c=components(n,w)
        return ("connected" not in active or c==1) and ("acyclic" not in active or len(w)==n-c)
    if result["status"]=="unsat":
        if r&f:
            return True
        if "acyclic" in active and len(r)>n-components(n,r):
            return True
        if "connected" in active:
            return not allowed_connected(n,f)
    return False

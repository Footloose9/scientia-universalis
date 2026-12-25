"""Find one inclusion-minimal conflict without enumerating assumption subsets."""
def diagnose(registry,n,required=(),forbidden=(),*,assumptions=()):
    r,f=tuple(map(tuple,required)),tuple(map(tuple,forbidden))
    active=sorted(set(assumptions))
    def query(a):
        return registry.query(n,r,f,assumptions=a)["status"]
    initial=query(active)
    if initial!="unsat":
        return {"status":initial,"conflict":None,"minimal":False}
    for a in tuple(active):
        trial=[b for b in active if b!=a]
        if query(trial)=="unsat":
            active=trial
    checks={a:query([b for b in active if b!=a]) for a in active}
    return {"status":"unsat","conflict":active,
            "minimal":all(s=="sat" for s in checks.values()),
            "withdrawal_checks":checks}

"""Durable conflict-directed recovery, single coordinator per investigation."""
import json
from .reasoning_store import identity
from .contradiction_diagnosis import diagnose

class Recovery:
    def __init__(self,engine,n,required=(),forbidden=(),*,assumptions=()):
        self.engine=engine
        self.db=engine.store.db
        self.key,self.p=identity(n,required,forbidden,assumptions)
        with self.db:
            self.db.execute("CREATE TABLE IF NOT EXISTS recovery_frontier (key TEXT, withdrawal TEXT, state TEXT, PRIMARY KEY(key,withdrawal))")
            self.db.execute("INSERT OR IGNORE INTO recovery_frontier VALUES (?,?,'pending')",(self.key,"[]"))
    def advance(self,limit=None):
        if limit is not None and (type(limit) is not int or limit<0):
            raise ValueError("invalid allowance")
        p=self.p
        active=set(p["assumptions"])
        processed=0
        attempted=set()
        while limit is None or processed<limit:
            rows=self.db.execute("SELECT withdrawal,state FROM recovery_frontier WHERE key=?",(self.key,)).fetchall()
            repairs=[set(json.loads(w)) for w,s in rows if s=="sat"]
            pending=sorted(w for w,s in rows if s in ("pending","unknown") and w not in attempted)
            if not pending:
                break
            w=pending[0]
            attempted.add(w)
            removed=set(json.loads(w))
            children=[]
            if any(r<=removed for r in repairs):
                state="dominated"
            else:
                d=diagnose(self.engine,p["n"],p["required"],p["forbidden"],assumptions=active-removed)
                state=d["status"]
                if state=="unsat":
                    children=[json.dumps(sorted(removed|{a})) for a in d["conflict"]]
            with self.db:
                for child in children:
                    self.db.execute("INSERT OR IGNORE INTO recovery_frontier VALUES (?,?,'pending')",(self.key,child))
                self.db.execute("UPDATE recovery_frontier SET state=? WHERE key=? AND withdrawal=?",(state,self.key,w))
            processed+=1
        rows=self.db.execute("SELECT withdrawal,state FROM recovery_frontier WHERE key=?",(self.key,)).fetchall()
        repairs=[set(json.loads(w)) for w,s in rows if s=="sat"]
        proposals=[]
        for r in repairs:
            if any(q<r for q in repairs):
                continue
            checks={a:self.engine.query(p["n"],p["required"],p["forbidden"],assumptions=active-(r-{a}))["status"] for a in r}
            proposals.append({"withdraw":sorted(r),"minimal":all(s=="unsat" for s in checks.values())})
        unresolved=[json.loads(w) for w,s in rows if s in ("pending","unknown")]
        return {"key":self.key,"processed":processed,"proposals":proposals,"unresolved":unresolved,"complete":not unresolved,"evidence_modified":False}

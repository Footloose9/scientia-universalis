"""Persistent proposition obligations; completed claims are reverified on retrieval."""
import hashlib
import json
from .reasoning_store import identity
from .constraint_registry import classify

class Investigation:
    def __init__(self,engine,n,required=(),forbidden=(),*,assumptions=(),propositions=()):
        self.engine=engine
        self.db=engine.store.db
        _,self.packet=identity(n,required,forbidden,assumptions)
        edges=sorted({tuple(sorted(e)) for e in propositions})
        self.packet["propositions"]=edges
        encoded=json.dumps(self.packet,sort_keys=True,separators=(",",":"))
        self.key=hashlib.sha256(encoded.encode()).hexdigest()
        with self.db:
            self.db.execute("CREATE TABLE IF NOT EXISTS investigations (key TEXT PRIMARY KEY, packet TEXT NOT NULL)")
            self.db.execute("CREATE TABLE IF NOT EXISTS obligations (key TEXT, edge TEXT, status TEXT NOT NULL, PRIMARY KEY(key,edge))")
            self.db.execute("INSERT OR IGNORE INTO investigations VALUES (?,?)",(self.key,encoded))
            for edge in edges:
                self.db.execute("INSERT OR IGNORE INTO obligations VALUES (?,?,'pending')",(self.key,json.dumps(edge)))
    def advance(self,limit=None):
        if limit is not None and (type(limit) is not int or limit<0):
            raise ValueError("invalid execution allowance")
        p=self.packet
        args=(p["n"],p["required"],p["forbidden"])
        base=self.engine.query(*args,assumptions=p["assumptions"])
        if base["status"]!="sat":
            return {"key":self.key,"base":base,"complete":False,"processed":0}
        rows=self.db.execute("SELECT edge FROM obligations WHERE key=? AND status IN ('pending','undetermined') ORDER BY edge",(self.key,)).fetchall()
        processed=0
        for (edge,) in rows:
            if limit is not None and processed>=limit:
                break
            result=classify(self.engine,args[0],json.loads(edge),*args[1:],assumptions=p["assumptions"])
            with self.db:
                self.db.execute("UPDATE obligations SET status=? WHERE key=? AND edge=?",(result["status"],self.key,edge))
            processed+=1
        remaining=self.db.execute("SELECT count(*) FROM obligations WHERE key=? AND status IN ('pending','undetermined')",(self.key,)).fetchone()[0]
        return {"key":self.key,"base":base,"complete":remaining==0,"processed":processed,"remaining":remaining}
    def claims(self):
        p=self.packet
        for edge, in self.db.execute("SELECT edge FROM obligations WHERE key=? AND status NOT IN ('pending','undetermined') ORDER BY edge",(self.key,)).fetchall():
            yield {"edge":json.loads(edge),**classify(self.engine,p["n"],json.loads(edge),p["required"],p["forbidden"],assumptions=p["assumptions"])}

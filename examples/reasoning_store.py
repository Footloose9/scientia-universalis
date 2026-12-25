"""SQLite result cache; cached claims are reverified before reuse."""
import hashlib
import json
import sqlite3
from .graph_profiles import normalize_simple_graph
from .proof_verification import verify

def identity(n,required,forbidden,assumptions):
    if type(n) is not int or n<0:
        raise ValueError("invalid vertex count")
    packet={"semantics":"simple-undirected-graph-v1","n":n,
            "required":sorted(normalize_simple_graph(n,required)),
            "forbidden":sorted(normalize_simple_graph(n,forbidden)),
            "assumptions":sorted(set(assumptions))}
    encoded=json.dumps(packet,sort_keys=True,separators=(",",":"))
    return hashlib.sha256(encoded.encode()).hexdigest(),packet

class ReasoningStore:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS results (key TEXT PRIMARY KEY, packet TEXT NOT NULL, result TEXT NOT NULL)")
        self.db.commit()
    def close(self):
        self.db.close()
    def query(self,registry,n,required=(),forbidden=(),*,assumptions=()):
        key,p=identity(n,required,forbidden,assumptions)
        r,f,a=p["required"],p["forbidden"],p["assumptions"]
        row=self.db.execute("SELECT packet,result FROM results WHERE key=?",(key,)).fetchone()
        if row:
            try:
                result=json.loads(row[1])
                if json.loads(row[0])==json.loads(json.dumps(p)) and verify(n,r,f,a,result):
                    return {**result,"query_key":key,"reused":True}
            except (ValueError,TypeError,KeyError):
                pass
        result=registry.query(n,r,f,assumptions=a)
        if result["status"] in {"sat","unsat"} and verify(n,r,f,a,result):
            with self.db:
                self.db.execute("INSERT OR REPLACE INTO results VALUES (?,?,?)",
                                (key,json.dumps(p),json.dumps(result)))
        return {**result,"query_key":key,"reused":False}

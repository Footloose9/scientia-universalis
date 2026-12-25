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
        self.db.execute("CREATE INDEX IF NOT EXISTS results_universe ON results(json_extract(packet, '$.semantics'), json_extract(packet, '$.n'), json_extract(result, '$.status'))")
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
        # Reuse witnesses under weaker premises and contradictions under stronger premises.
        def edges(xs):
            return {tuple(e) for e in xs}
        for old_key,old_packet,old_result in self.db.execute("SELECT key,packet,result FROM results WHERE json_extract(packet, '$.semantics')=? AND json_extract(packet, '$.n')=? AND json_extract(result, '$.status') IN ('sat','unsat')",(p["semantics"],n)):
            try:
                q=json.loads(old_packet)
                candidate=json.loads(old_result)
                if q["n"]!=n or q["semantics"]!=p["semantics"]:
                    continue
                weaker=edges(r)<=edges(q["required"]) and edges(f)<=edges(q["forbidden"]) and set(a)<=set(q["assumptions"])
                stronger=edges(r)>=edges(q["required"]) and edges(f)>=edges(q["forbidden"]) and set(a)>=set(q["assumptions"])
                if not ((candidate["status"]=="sat" and weaker) or (candidate["status"]=="unsat" and stronger)):
                    continue
                if verify(n,r,f,a,candidate):
                    result={**candidate,"inherited_from":old_key}
                    with self.db:
                        self.db.execute("INSERT OR REPLACE INTO results VALUES (?,?,?)",(key,json.dumps(p),json.dumps(result)))
                    return {**result,"query_key":key,"reused":True}
            except (ValueError,TypeError,KeyError):
                continue
        result=registry.query(n,r,f,assumptions=a)
        if result["status"] in {"sat","unsat"}:
            try:
                accepted=verify(n,r,f,a,result)
            except (ValueError,TypeError,KeyError,IndexError):
                accepted=False
            if not accepted:
                return {"status":"unknown","reason":"independent verification rejected result","query_key":key,"reused":False}
            with self.db:
                self.db.execute("INSERT OR REPLACE INTO results VALUES (?,?,?)",
                                (key,json.dumps(p),json.dumps(result)))
        return {**result,"query_key":key,"reused":False}

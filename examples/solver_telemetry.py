"""Aggregate measured solver outcomes without retaining unbounded timing lists."""
import json

class Telemetry:
    def __init__(self,db):
        self.db=db
        db.execute("CREATE TABLE IF NOT EXISTS solver_stats (workload TEXT, solver TEXT, attempts INTEGER, verified INTEGER, elapsed_ns INTEGER, PRIMARY KEY(workload,solver))")
        db.commit()
    @staticmethod
    def workload(n,r,f,a):
        return json.dumps([n.bit_length(),len(r).bit_length(),len(f).bit_length(),sorted(a)],separators=(",",":"))
    def record(self,key,solver,verified,elapsed):
        with self.db:
            self.db.execute("INSERT INTO solver_stats VALUES (?,?,1,?,?) ON CONFLICT(workload,solver) DO UPDATE SET attempts=attempts+1,verified=verified+excluded.verified,elapsed_ns=elapsed_ns+excluded.elapsed_ns",(key,solver,int(verified),elapsed))
    def rank(self,key,solvers):
        rows={s:(a,v,t) for s,a,v,t in self.db.execute("SELECT solver,attempts,verified,elapsed_ns FROM solver_stats WHERE workload=?",(key,))}
        def score(s):
            if s.name not in rows:
                return (0,0,0)
            a,v,t=rows[s.name]
            return (1,-v/a,t/max(v,1))
        return sorted(solvers,key=score)

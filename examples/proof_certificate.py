"""Portable graph proof packets; hashes bind content, not author identity."""
import hashlib
import json
from .reasoning_store import identity
from .proof_verification import verify

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def issue(n,required,forbidden,assumptions,result):
    key,p=identity(n,required,forbidden,assumptions)
    claim={"status":result["status"]}
    if claim["status"]=="sat":
        claim["witness"]=result["witness"]
    body={"schema":"graph-proof-v1","query_key":key,"premises":p,"claim":claim}
    packet={**body,"digest":digest(body)}
    if not validate(packet):
        raise ValueError("unverified claim")
    return packet

def validate(packet,expected_query_key=None):
    try:
        body={k:packet[k] for k in ("schema","query_key","premises","claim")}
        if set(packet)!=set(body)|{"digest"} or body["schema"]!="graph-proof-v1" or digest(body)!=packet["digest"]:
            return False
        p=body["premises"]
        key,canonical=identity(p["n"],p["required"],p["forbidden"],p["assumptions"])
        if digest(p)!=digest(canonical) or key!=body["query_key"]:
            return False
        if expected_query_key is not None and key!=expected_query_key:
            return False
        return verify(p["n"],p["required"],p["forbidden"],p["assumptions"],body["claim"])
    except (ValueError,TypeError,KeyError,IndexError,AttributeError):
        return False

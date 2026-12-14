"""Generate reference-only OpenAI Math catalogue from an exact public Git revision."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

def build(repo, revision):
    base = ["git", "-C", str(repo)]
    def get(*args):
        return subprocess.check_output(base + list(args))
    if get("rev-parse", revision+"^{commit}").decode().strip() != revision:
        raise ValueError("Use a full commit identity")
    tree = {}
    for row in get("ls-tree", "-r", "-z", revision).split(b"\0"):
        if row:
            head, path = row.split(b"\t", 1)
            mode, kind, oid = head.decode().split()
            if kind == "blob":
                tree[path.decode("utf-8")] = oid
    raw = get("show", revision+":CONTENTS.md")
    families = []
    current = None
    pattern = r"^(?:<a name=.family-\d+.></a>)?\*\*(\d{3,4})\.\s+(.*?)\*\*"
    for i, line in enumerate(raw.decode("utf-8").splitlines(), 1):
        m = re.match(pattern, line)
        if m:
            current = {"id":m.group(1), "title":m.group(2), "line":i,
                       "manuscripts":[], "formalization_scope":None}
            p = "lean/docs/"+current["id"]+".md"
            if p in tree:
                current["formalization_scope"] = {"path":p, "git_blob":tree[p],
                    "status":"upstream_scope_document_present_not_independently_checked"}
            families.append(current)
        for link in re.finditer(r"\[([^\]\n]+)\]\((preprints/.*?\.pdf)\)", line, re.I):
            title, path = link.groups()
            if current is None or path not in tree:
                raise ValueError("Unresolved catalogue link at "+str(i))
            current["manuscripts"].append({"title":title,"path":path,"git_blob":tree[path],
                "line":i,"status":"upstream_catalogued_not_independently_verified"})
    ids = [f["id"] for f in families]
    papers = [p["path"] for f in families for p in f["manuscripts"]]
    if len(set(ids)) != len(ids) or len(set(papers)) != len(papers):
        raise ValueError("Duplicate identities require review")
    history = get("show", revision+":history.md")
    return {"schema_version":1,"publisher":"OpenAI","repository":"https://github.com/openai/math",
        "revision":revision,"repository_license":"Apache-2.0",
        "catalogue":{"path":"CONTENTS.md","sha256":hashlib.sha256(raw).hexdigest(),"git_blob":tree["CONTENTS.md"]},
        "history":{"path":"history.md","git_blob":tree["history.md"],"sha256":hashlib.sha256(history).hexdigest()},
        "family_count":len(families),"manuscript_count":len(papers),
        "scope_document_count":sum(f["formalization_scope"] is not None for f in families),
        "scope":"Reference metadata; no proof checker executed. Family-level scope documents do not certify each manuscript.",
        "families":families}

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("repository",type=Path)
    p.add_argument("revision")
    p.add_argument("output",type=Path)
    a=p.parse_args()
    result=build(a.repository,a.revision)
    a.output.write_text(json.dumps(result,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")
    print({k:result[k] for k in ("family_count","manuscript_count","scope_document_count")})

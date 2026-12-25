"""Machine-readable investigation interface."""
import argparse
import json
from .reasoning_lifecycle import Engine

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("request",help="JSON investigation request")
    parser.add_argument("--database",required=True)
    args=parser.parse_args()
    with open(args.request,encoding="utf-8") as source:
        request=json.load(source)
    allowed={"n","required","forbidden","assumptions","propositions"}
    if not isinstance(request,dict) or "n" not in request or not set(request)<=allowed:
        parser.error("invalid investigation request")
    engine=Engine(args.database)
    try:
        print(json.dumps(engine.investigate(**request),sort_keys=True))
    finally:
        engine.close()

if __name__=="__main__":
    main()

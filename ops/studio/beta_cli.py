"""Batch CLI emitting outcomes and evidence."""
import json
import sys
from beta_batch import execute
from beta_evidence import summarize
def main():
    results=execute(json.load(sys.stdin))
    print(json.dumps({"results":results,"evidence":summarize(results)}))
    return 0 if all(r["status"]=="completed" for r in results) else 2
if __name__=="__main__":
    sys.exit(main())

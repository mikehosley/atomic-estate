"""Run repository-owned fixture and return nonzero for any failure."""
import json
from pathlib import Path
from beta_batch import execute
from beta_evidence import summarize
def main():
    requests=json.loads((Path(__file__).parent/"fixtures/dogfood_batch.json").read_text())
    result=summarize(execute(requests))
    print(json.dumps(result))
    return 0 if result["total"] and result["counts"].get("completed")==result["total"] else 2
if __name__=="__main__":
    raise SystemExit(main())

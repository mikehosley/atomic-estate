"""Execute internal maintenance tasks under GitHub Actions identity."""
import json
import os
import subprocess
import sys

TASKS = {
    "acquisition-tests": ["-m","unittest","discover","-s","ops/acquisition","-p","test_*.py"],
    "studio-tests": ["-m","unittest","discover","-s","ops/studio","-p","test_beta*.py"],
    "studio-smoke": ["ops/studio/beta_smoke.py"],
}
def run():
    if os.environ.get("GITHUB_ACTIONS") != "true":
        raise RuntimeError("GitHub Actions environment required")
    results=[]
    for name,args in TASKS.items():
        try:
            p=subprocess.run([sys.executable,*args],timeout=60,check=False)
            results.append({"task":name,"exit_code":p.returncode})
        except subprocess.TimeoutExpired:
            results.append({"task":name,"exit_code":124})
    print(json.dumps({"run_id":os.environ.get("GITHUB_RUN_ID"),"commit":os.environ.get("GITHUB_SHA"),"results":results,"canonical_queue_mutated":False}))
    return int(any(r["exit_code"] for r in results))
if __name__=="__main__":
    raise SystemExit(run())

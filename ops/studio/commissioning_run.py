"""Read-only commissioning trials. Fixture success is not live authorization."""
import json
import subprocess
import sys
from pathlib import Path
from commissioning_order import ORDER

ROOT=Path(__file__).resolve().parents[2]
TRIALS={
 "engineering":["test_beta_canonical_adapter.py","test_workbench_probe.py"],
 "acquisition":["test_beta_runner.py"],
 "curriculum":["test_atomic_contract.py","test_learning_composition.py"],
 "audio":["test_beta_voice_packet.py","test_beta_voice_reassembly.py","test_recorder_bracket.py"],
 "quality":["test_gateway.py","test_workbench.py"],
 "onboarding":["test_beta_onboarding.py"],
 "executive":["test_beta_construction_monitor.py","test_beta_capacity_wiring.py"],
}

def run():
    results=[]
    for bench in ORDER:
        trials=[]
        for pattern in TRIALS.get(bench,[]):
            try:
                p=subprocess.run([sys.executable,"-m","unittest","discover","-s",
                    "ops/studio","-p",pattern],cwd=ROOT,capture_output=True,text=True,timeout=60)
                trials.append({"test":pattern,"exit_code":p.returncode,
                               "output":p.stdout+p.stderr})
            except subprocess.TimeoutExpired:
                trials.append({"test":pattern,"exit_code":124})
        results.append({"bench":bench,"trials":trials,
            "status":"partial_fixture_verified" if trials and all(t["exit_code"]==0 for t in trials)
            else "blocked","live_authorized":False,
            "blocker":"live execution not certified" if trials else "specialized executable trial not mounted"})
    return results

if __name__=="__main__":
    print(json.dumps(run(),indent=2))

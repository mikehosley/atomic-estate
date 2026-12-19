"""Evidence-based construction throughput; commits are not accepted blocks."""
from datetime import datetime

def summarize(records, start, end):
    seconds=(datetime.fromisoformat(end.replace("Z","+00:00"))-
             datetime.fromisoformat(start.replace("Z","+00:00"))).total_seconds()
    if seconds<=0:
        raise ValueError("positive observation window required")
    built=set()
    accepted=set()
    ci_seconds=0
    runs=set()
    for r in records:
        if not r.get("evidence_ref"):
            raise ValueError("evidence required")
        if r.get("kind")=="construction":
            built.add(r["block_id"])
        elif r.get("kind")=="acceptance":
            accepted.add(r["block_id"])
        elif r.get("kind")=="verification":
            if r["run_id"] in runs:
                raise ValueError("duplicate run")
            runs.add(r["run_id"])
            duration=r["runner_seconds"]
            if type(duration) not in (int,float) or not 0<=duration<float("inf"):
                raise ValueError("invalid duration")
            ci_seconds+=duration
        else:
            raise ValueError("unknown evidence kind")
    return {"window_seconds":seconds,"built_blocks":len(built),
            "accepted_blocks":len(accepted),"built_per_hour":len(built)*3600/seconds,
            "accepted_per_hour":len(accepted)*3600/seconds,
            "verification_runs":len(runs),"verification_runner_seconds":ci_seconds}

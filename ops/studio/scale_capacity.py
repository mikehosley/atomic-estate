"""Resource-bounded dispatch design informed by OpenCue and Conductor.
Original implementation; no upstream code imported.
"""
def capacity(workers, quota, ready, runtime):
    values=(workers,quota,ready,runtime)
    if any(type(v) is not int or v<0 for v in values):
        raise ValueError("capacity requires verified nonnegative integer limits")
    return min(values)

def select_ready(tasks, limits, active_ids=()):
    active=set(active_ids)
    eligible={}
    for task in tasks:
        if task.get("status")=="READY" and task.get("approval_required") is False:
            key=task["message_id"]
            if key not in active:
                eligible.setdefault(key,task)
    ordered=sorted(eligible.values(),key=lambda t:(t.get("priority","P9"),t.get("created_at",""),t["message_id"]))
    count=capacity(limits["workers"],limits["quota"],len(ordered),limits["runtime"])
    return ordered[:count]


def adjust(current, ceiling, samples, baseline_seconds):
    """Conservative additive increase, multiplicative decrease; no evidence, no increase."""
    if type(current) is not int or type(ceiling) is not int or not 0 <= current <= ceiling or baseline_seconds <= 0:
        raise ValueError("invalid capacity bounds")
    if not samples:
        return current
    ids=set()
    for s in samples:
        if not s.get("evidence_ref") or s["evidence_ref"] in ids or s.get("status") not in ("passed","failed","throttled") or not isinstance(s.get("seconds"),(int,float)) or not 0 < s["seconds"] < float("inf"):
            raise ValueError("invalid or duplicate evidence")
        ids.add(s["evidence_ref"])
    if any(s["status"]=="throttled" for s in samples) or sum(s["status"]=="failed" for s in samples)*10 >= len(samples) or sum(s["seconds"] for s in samples)/len(samples)>2*baseline_seconds:
        return max(1,current//2) if current else 0
    if len(samples)>=max(6,current*2) and all(s["status"]=="passed" for s in samples) and current:
        return min(ceiling,current+1)
    return current

def balance(tasks, limits, active_ids=()):
    """Reserve repair capacity without starving independent ordinary work."""
    eligible=select_ready(tasks,limits,active_ids)
    # Rank across the full eligible supply before applying the slot limit.
    full=dict(limits,workers=len(tasks),quota=len(tasks),runtime=len(tasks))
    supply=select_ready(tasks,full,active_ids)
    slots=len(eligible)
    repairs=[t for t in supply if t.get("source")=="github_actions.workflow_run"]
    ordinary=[t for t in supply if t.get("source")!="github_actions.workflow_run"]
    reserved=min(len(repairs),max(1,slots//2)) if slots else 0
    chosen=repairs[:reserved]+ordinary[:slots-reserved]
    chosen_ids={t["message_id"] for t in chosen}
    return chosen+[t for t in supply if t["message_id"] not in chosen_ids][:slots-len(chosen)]


def recovery_decision(status):
    """Redistribute capacity, never transfer an unconfirmed or active lease."""
    decisions = {
        "CLAIM_CONFLICT": ("REFRESH", True),
        "INTERRUPTED": ("CHECKPOINT", False),
        "CHECKPOINT_CONFIRMED": ("SELECT_NEXT", True),
        "CHECKPOINT_UNCERTAIN": ("RECONCILE", False),
        "VERIFICATION_PENDING": ("SELECT_INDEPENDENT", True),
        "VERIFICATION_FAILED": ("REPAIR", True),
        "LEASE_EXPIRED": ("RECONCILE", False),
        "COMPLETED": ("SELECT_NEXT", True),
    }
    if status not in decisions:
        raise ValueError("unknown capacity event")
    action, release = decisions[status]
    return {"action":action,"release_slot":release}


def feedback(events):
    """Compute observed friction metrics without counting duplicate events."""
    seen=set()
    counts={}
    elapsed={}
    for event in events:
        key=event["event_id"]
        if key in seen:
            raise ValueError("duplicate capacity evidence")
        seen.add(key)
        status=event["status"]
        recovery_decision(status)
        seconds=event.get("seconds",0)
        if type(seconds) not in (int,float) or not 0 <= seconds < float("inf"):
            raise ValueError("invalid elapsed time")
        counts[status]=counts.get(status,0)+1
        elapsed[status]=elapsed.get(status,0)+seconds
    return {"events":len(seen),"counts":counts,"elapsed_seconds":elapsed}

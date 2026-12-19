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

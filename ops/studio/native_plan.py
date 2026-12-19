"""Map canonical tasks to explicit local capabilities; never execute arbitrary commands."""
TOOLS={"studio.tests":"studio-tests","studio.smoke":"studio-smoke","acquisition.tests":"acquisition-tests"}
def plan(queue, bindings, now):
    if queue.get("queue_id")!="atomic-taxonomy-primary": raise ValueError("wrong queue")
    seen=set(); ready=[]
    for m in queue["messages"]:
        mid=m["message_id"]
        if mid in seen: raise ValueError("duplicate message")
        seen.add(mid)
        tool=bindings.get(mid)
        if tool in TOOLS and m.get("status")=="READY" and m.get("approval_required") is False and m.get("action_class")=="ORDINARY" and m.get("not_before","")<=now and m.get("task_ref",{}).get("repository")== "mikehosley/atomic-estate":
            ready.append({"message_id":mid,"command_id":TOOLS[tool]})
    return ready

def replenish(queue, bindings, now, completed=(), active=()):
    """Prepare two three-slot channels from eligible canonical assignments.

    Selection is read-only; the canonical lease engine must claim before execution.
    """
    excluded = set(completed) | set(active)
    ready = [p for p in plan(queue, bindings, now)
             if p["message_id"] not in excluded]
    return {"channels": {"a": ready[:3], "b": ready[3:6]},
            "reserve": ready[6:9],
            "deferred_count": max(0, len(ready)-9),
            "requires_canonical_claim": True}

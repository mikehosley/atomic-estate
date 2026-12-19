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

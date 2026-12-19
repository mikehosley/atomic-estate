"""Onboarding helper desk: read canonical queue, assign only synthetic work."""
from beta_expedite import execute_blocks

def assign(queue):
    if not isinstance(queue,list):
        raise ValueError("expected canonical queue projection")
    requests=[]
    for item in queue:
        if not isinstance(item,dict) or item.get("mode")!="synthetic" or item.get("status")!="READY":
            continue
        requests.append({k:v for k,v in item.items() if k!="status"})
    result=execute_blocks(requests)
    result["assignment_scope"]="synthetic_only"
    result["queue_mutated"]=False
    return result

def project_canonical(queue):
    """Read-only onboarding projection; never claim or complete live messages."""
    if not isinstance(queue,dict) or queue.get("queue_id")!="atomic-taxonomy-primary" or not isinstance(queue.get("messages"),list):
        raise ValueError("invalid canonical queue")
    ready=[]
    deferred=[]
    for item in queue["messages"]:
        if not isinstance(item,dict):
            raise ValueError("invalid message")
        mid=item.get("message_id")
        ref=item.get("task_ref")
        if not isinstance(mid,str) or not mid or not isinstance(ref,dict):
            raise ValueError("missing canonical identity")
        if item.get("status")!="READY" or item.get("approval_required") is not False or item.get("action_class")!="ORDINARY" or ref.get("repository")!="mikehosley/atomic-estate":
            deferred.append(mid)
            continue
        ready.append(dict(mode="synthetic",status="READY",canonical_task_id=mid,tool="studio.echo",payload={"task_ref":ref,"idempotency_key":item.get("idempotency_key"),"intent":"assignment_preview"}))
    return {"queue_revision":queue.get("revision"),"preview":assign(ready),"deferred_message_ids":deferred,"live_assignment":False}

def capacity_preview(queue, limits, active_ids=()):
    """Apply resource-bounded dispatch to canonical messages without claiming them."""
    from scale_capacity import select_ready
    if queue.get("queue_id")!="atomic-taxonomy-primary":
        raise ValueError("invalid canonical queue")
    eligible=[m for m in queue["messages"] if m.get("action_class")=="ORDINARY" and m.get("task_ref",{}).get("repository")=="mikehosley/atomic-estate"]
    selected=select_ready(eligible,limits,active_ids)
    return project_canonical(dict(queue,messages=selected))

def recovery_cycle(queue, incidents, limits, active_ids=()):
    """Execute independent synthetic work while recording recovery decisions."""
    from recovery_policy import next_action, independent_ready
    if queue.get("queue_id") != "atomic-taxonomy-primary":
        raise ValueError("invalid canonical queue")
    decisions = [{"message_id":i["message_id"],"action":next_action(i["status"],i.get("attempts",0),i.get("max_attempts",2))} for i in incidents]
    blocked = [i["message_id"] for i in incidents]
    ready = independent_ready(queue["messages"],blocked,active_ids)
    return {"recovery_decisions":decisions,"execution":capacity_preview(dict(queue,messages=ready),limits,active_ids),"live_assignment":False}

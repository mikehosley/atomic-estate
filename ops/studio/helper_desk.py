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

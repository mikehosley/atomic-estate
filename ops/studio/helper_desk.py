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

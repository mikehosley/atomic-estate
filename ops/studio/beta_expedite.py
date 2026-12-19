"""Execute ready synthetic requests in blocks of 15; defer dependencies."""
from beta_runner import run

def execute_blocks(requests, block_size=15):
    if not isinstance(requests,list) or len(requests)>150:
        raise ValueError("expected at most 150 requests")
    if block_size!=15:
        raise ValueError("block size must be 15")
    completed=set()
    pending=list(requests)
    blocks=[]
    while pending:
        ready=[r for r in pending if isinstance(r,dict) and isinstance(r.get("depends_on",[]),list) and all(isinstance(d,str) and d in completed for d in r.get("depends_on",[]))][:block_size]
        if not ready:
            break
        outcomes=[]
        for request in ready:
            pending.remove(request)
            result=run(request)
            outcomes.append(result)
            if result["status"]=="completed":
                completed.add(result["task_id"])
        blocks.append(outcomes)
    return {"blocks":blocks,"deferred":len(pending),"mode":"synthetic","operational_completion":False}

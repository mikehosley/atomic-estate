"""Select independent construction lanes without waiting on blocked lanes."""
def select(lanes, active=(), previous=None):
    active=set(active)
    eligible=[]
    seen=set()
    for lane in lanes:
        key=lane["id"]
        if key in seen: raise ValueError("duplicate lane")
        seen.add(key)
        if lane.get("status")!="READY" or key in active or lane.get("approval_required") is not False:
            continue
        if lane.get("unresolved_dependencies") or lane.get("capacity",0)<=0:
            continue
        eligible.append(lane)
    eligible.sort(key=lambda l:(l.get("priority","P9"),l["id"]==previous,l.get("last_served",0),l["id"]))
    return {"action":"SWITCH" if eligible else "CHECKPOINT","lane":eligible[0]["id"] if eligible else None}

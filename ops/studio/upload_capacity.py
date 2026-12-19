"""Plan private uploads using verified remaining capacity; no upload side effects."""
def plan(ready, *, api_remaining, upload_cost, channel_remaining, reserve=0):
    values=(api_remaining,upload_cost,channel_remaining,reserve)
    if any(type(v) is not int or v<0 for v in values) or upload_cost==0:
        raise ValueError("verified nonnegative quota and positive upload cost required")
    limit=min(max(0,api_remaining-reserve)//upload_cost,channel_remaining)
    eligible=[]
    seen=set()
    for item in ready:
        key=item["asset_id"]
        if not key or key in seen:
            raise ValueError("unique asset IDs required")
        seen.add(key)
        if item.get("approved_private_upload") is True and not item.get("youtube_id"):
            eligible.append(item)
    return {"selected":eligible[:limit],"deferred":eligible[limit:],
            "capacity":limit,"privacy":"private","public_release":False}

"""Capacity admission without hosted runner dependency or assumed quotas."""
def admit(*, queued, free_bytes, reserved_bytes, bytes_per_video, workers, upload_slots):
    values = (queued, free_bytes, reserved_bytes, bytes_per_video, workers, upload_slots)
    if any(type(v) is not int or v < 0 for v in values) or bytes_per_video == 0:
        raise ValueError("verified nonnegative integer capacity required")
    storage_slots = max(0, free_bytes-reserved_bytes)//bytes_per_video
    production = min(queued, storage_slots, workers)
    return {"production_slots": production, "storage_slots": storage_slots,
            "delivery_slots": upload_slots, "production_deferred": queued-production,
            "actions_required": False,
            "blocker": ("storage" if not storage_slots else "workers" if not workers else None) if queued else None}

"""Demand forecast from canonical lesson records; no assumed catalogue size."""
def forecast(lessons, completed_video_lesson_ids=()):
    ids = set()
    for lesson in lessons:
        identity = lesson["lesson_id"]
        if not isinstance(identity, str) or not identity.strip() or identity in ids:
            raise ValueError("unique canonical lesson identity required")
        ids.add(identity)
    completed = set(completed_video_lesson_ids)
    if not completed <= ids:
        raise ValueError("completed videos must reference known lessons")
    return {"lesson_count": len(ids), "primary_video_target": len(ids),
            "completed_primary_videos": len(completed),
            "outstanding_primary_videos": len(ids-completed),
            "outstanding_lesson_ids": sorted(ids-completed),
            "relative_cost_target": None,
            "cost_comparison_basis": "verified comparable fully loaded unit costs",
            "cost_advantage_verified": False,
            "release_authorized": False}

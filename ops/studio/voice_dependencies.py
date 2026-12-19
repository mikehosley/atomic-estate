"""Identify affected lessons from existing narration references."""
def affected_lessons(lessons, changed_keys):
    changed = set(changed_keys)
    seen = set()
    affected = []
    for lesson in lessons:
        identity = lesson["lesson_id"]
        keys = lesson["narration_keys"]
        if not isinstance(identity, str) or not identity.strip() or identity in seen:
            raise ValueError("unique lesson identity required")
        if not isinstance(keys, list) or any(not isinstance(k, str) or not k for k in keys):
            raise ValueError("explicit narration references required")
        seen.add(identity)
        if changed.intersection(keys):
            affected.append(identity)
    return sorted(affected)

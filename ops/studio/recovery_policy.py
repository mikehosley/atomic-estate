"""Deterministic recovery decisions; execution remains with canonical routing."""
RECOVERY = {
    "UNVERIFIED": "VERIFY",
    "FAILED": "REPAIR",
    "MISSING_COMPONENT": "ACQUIRE",
    "BLOCKED": "SELECT_INDEPENDENT",
    "COMPLETED": "SELECT_NEXT",
    "CAPACITY_EXHAUSTED": "CHECKPOINT",
}
def next_action(status, attempts=0, max_attempts=2):
    if status not in RECOVERY:
        raise ValueError("unknown recovery state")
    if status == "FAILED" and attempts >= max_attempts:
        return "ESCALATE_AND_SELECT_INDEPENDENT"
    return RECOVERY[status]

def independent_ready(messages, blocked_ids, active_ids):
    excluded = set(blocked_ids) | set(active_ids)
    return sorted((m for m in messages
        if m.get("status") == "READY"
        and m.get("approval_required") is False
        and m.get("action_class") == "ORDINARY"
        and m.get("message_id") not in excluded
        and not set(m.get("dependencies", [])) & excluded),
        key=lambda m:(m.get("priority","P9"),m.get("created_at",""),m["message_id"]))

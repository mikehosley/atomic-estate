"""Voice acceptance gates recovered from prior project requirements."""
def narration_gate(record):
    failures = []
    if record.get("engine") != "GPT-SoVITS-v2":
        failures.append("engine_requires_review")
    if record.get("owner_ear_approved") is not True:
        failures.append("owner_ear_gate")
    if record.get("container_r_approved") is not True:
        failures.append("american_r_gate")
    if record.get("pace_approved") is not True:
        failures.append("pace_gate")
    if record.get("purpose") not in ("narration", "video_narration"):
        failures.append("purpose_outside_grant")
    return {"target_wpm": 150, "failures": failures,
            "acceptance_ready": not failures, "release_authorized": False}

def assessment_gate(record):
    failures = []
    if record.get("identity_verified") is not True:
        failures.append("identity_unverified")
    if record.get("register") not in ("prepared", "unprepared"):
        failures.append("register_missing")
    if record.get("automated_pronunciation_grade") is not None:
        failures.append("unsupported_pronunciation_grade")
    if record.get("register") == "prepared" and record.get("command_judgment") is not None:
        failures.append("prepared_diction_only")
    if record.get("mode") != "assessed" and record.get("result") is not None:
        failures.append("practice_no_result")
    if record.get("result") is not None:
        if record.get("analyst") not in ("teacher", "teacher_corrected"):
            failures.append("teacher_review_required")
        if record["result"] not in ("on_track", "at_level", "deficient"):
            failures.append("invalid_result")
    return {"failures": failures, "structurally_valid": not failures,
            "certification_authorized": False}

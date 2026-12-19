#!/usr/bin/env python3
"""Dependency-free structural validator for the current AI worker handoff packet."""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

PACKET = Path(__file__).with_name("handoff.current.json")
REQUIRED = {
    "contract_id", "schema_version", "status", "task_id", "owner", "worker",
    "repository", "branch", "source_commit", "started_at", "updated_at",
    "stop_point", "completed", "remaining", "blockers", "next_action", "evidence", "intended_output",
}
def fail(message):
    print(f"FAIL: {message}")
    return 1
def valid_time(value):
    if not isinstance(value, str):
        return False
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return value.endswith("Z") or bool(re.search(r"[+-][0-9]{2}:[0-9]{2}$", value))
    except ValueError:
        return False
def main():
    try:
        data = json.loads(PACKET.read_text(encoding="utf-8"))
    except Exception as exc:
        return fail(f"cannot read valid JSON: {exc}")
    if not isinstance(data, dict):
        return fail("top-level packet must be an object")
    missing = REQUIRED - set(data)
    extra = set(data) - REQUIRED
    if missing:
        return fail(f"missing fields: {sorted(missing)}")
    if extra:
        return fail(f"unknown fields: {sorted(extra)}")
    fixed = {"contract_id": "AT-CONT-002", "schema_version": "1.0.0", "repository": "mikehosley/atomic-estate"}
    for key, expected in fixed.items():
        if data.get(key) != expected:
            return fail(f"{key} must equal {expected!r}")
    if data["status"] not in {"IN_PROGRESS", "BLOCKED", "PENDING", "DONE"}:
        return fail("invalid status")
    for key in ("task_id", "owner", "branch", "stop_point", "next_action", "intended_output"):
        if not isinstance(data[key], str) or not data[key].strip():
            return fail(f"{key} must be a non-empty string")
    if not re.fullmatch(r"[0-9a-f]{40}", str(data["source_commit"])):
        return fail("source_commit must be a full 40-character lowercase Git SHA")
    if not isinstance(data["worker"], dict) or set(data["worker"]) != {"provider", "session_label"}:
        return fail("worker must contain exactly provider and session_label")
    if data["worker"]["provider"] not in {"ChatGPT", "Gemini", "Claude", "Grok", "Muse", "Human", "Other"}:
        return fail("unsupported worker provider")
    if not isinstance(data["worker"]["session_label"], str) or not data["worker"]["session_label"].strip():
        return fail("worker.session_label must be non-empty")
    for key in ("started_at", "updated_at"):
        if not valid_time(data[key]):
            return fail(f"{key} must be an offset-aware ISO-8601 timestamp")
    for key in ("completed", "remaining", "blockers", "evidence"):
        if not isinstance(data[key], list) or any(not isinstance(x, str) or not x.strip() for x in data[key]):
            return fail(f"{key} must be an array of non-empty strings")
    if data["status"] == "DONE" and data["remaining"]:
        return fail("DONE packet cannot have remaining work")
    if data["status"] == "BLOCKED" and not data["blockers"]:
        return fail("BLOCKED packet must identify at least one blocker")
    print("PASS: AI worker handoff packet structure and status invariants are valid")
    return 0
if __name__ == "__main__":
    sys.exit(main())

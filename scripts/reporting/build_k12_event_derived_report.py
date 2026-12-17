#!/usr/bin/env python3
"""Build reproducible parent/admin operational projections from the validated ledger."""
from __future__ import annotations
import argparse
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_FIXTURE = ROOT / "product/masterclass/fixtures/k12-business-process-synthetic-ledger-v1.json"
PARENT_EVENT_TYPES = {
    "lesson_occurrence", "attendance", "student_attempt", "evidence_review",
    "intervention", "scaffold_record", "reentry_review",
}


def parse_as_of(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("as_of must include an explicit timezone offset")
    return parsed.astimezone(timezone.utc)


def build_report(data: dict[str, Any], as_of: str) -> dict[str, Any]:
    cutoff = parse_as_of(as_of)
    events = data.get("events", [])
    filtered = []
    for event in events:
        stamp = event.get("occurred_at")
        if not stamp:
            raise ValueError(f"event lacks occurred_at: {event.get('event_id')}")
        occurred = parse_as_of(stamp)
        if occurred <= cutoff:
            filtered.append(event)

    filtered_ids = [e["event_id"] for e in filtered]
    if len(filtered_ids) != len(set(filtered_ids)):
        raise ValueError("event IDs are not unique in the filtered snapshot")

    admin_events = filtered
    parent_events = [e for e in filtered if e.get("event_type") in PARENT_EVENT_TYPES]
    admin_ids = {e["event_id"] for e in admin_events}
    parent_ids = {e["event_id"] for e in parent_events}
    if not parent_ids.issubset(admin_ids) or admin_ids != set(filtered_ids):
        raise ValueError("parent/admin projections do not reconcile to filtered ledger IDs")

    by_type: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for event in filtered:
        by_type[event.get("event_type", "")].append(event)

    attempts = by_type["student_attempt"]
    evidence_reviews = by_type["evidence_review"]
    reviewed_refs = {
        e.get("evidence_ref") for e in evidence_reviews
        if e.get("review_status") == "REVIEWED"
        and e.get("criteria_status") == "LOADED"
        and e.get("judgement") in {"DEVELOPING", "DEMONSTRATED"}
    }
    attempted_refs = {
        e.get("evidence_ref") for e in attempts
        if e.get("attempt_status") == "ATTEMPTED" and e.get("evidence_ref")
    }
    reviewed = attempted_refs & reviewed_refs
    submitted_unreviewed = attempted_refs - reviewed

    delivery = Counter(e.get("delivery_status") for e in by_type["lesson_occurrence"])
    attendance = Counter(e.get("attendance_status") for e in by_type["attendance"])
    attempt_states = Counter(e.get("attempt_status") for e in attempts)

    # Attainment is deliberately withheld unless a non-synthetic, criteria-loaded,
    # reviewed evidence record exists. Aggregation rules remain a separate approval.
    eligible_attainment = [
        e for e in evidence_reviews
        if e.get("synthetic") is False
        and e.get("review_status") == "REVIEWED"
        and e.get("criteria_status") == "LOADED"
        and e.get("judgement") in {"DEVELOPING", "DEMONSTRATED"}
    ]
    attainment_judgement = None
    if eligible_attainment:
        # Do not invent an aggregation rule: return evidence for adjudication only.
        attainment_judgement = None

    parent_by_learner: dict[str, dict[str, Any]] = {}
    for learner in data.get("learners", []):
        learner_ref = learner["id"]
        learner_events = [e for e in parent_events if e.get("learner_ref") == learner_ref]
        learner_attempts = [e for e in learner_events if e.get("event_type") == "student_attempt"]
        learner_refs = {
            e.get("evidence_ref") for e in learner_attempts
            if e.get("attempt_status") == "ATTEMPTED" and e.get("evidence_ref")
        }
        learner_reviewed = learner_refs & reviewed_refs
        parent_by_learner[learner_ref] = {
            "event_ids": sorted(e["event_id"] for e in learner_events),
            "event_count": len(learner_events),
            "lesson_occurrences": sum(e.get("event_type") == "lesson_occurrence" for e in learner_events),
            "taught_confirmed": sum(
                e.get("event_type") == "lesson_occurrence" and e.get("delivery_status") == "DELIVERED"
                for e in learner_events
            ),
            "attendance": dict(Counter(
                e.get("attendance_status") for e in learner_events if e.get("event_type") == "attendance"
            )),
            "attempted": sum(e.get("attempt_status") == "ATTEMPTED" for e in learner_attempts),
            "not_yet_attempted": sum(e.get("attempt_status") == "NOT_YET_ATTEMPTED" for e in learner_attempts),
            "submitted_unreviewed": len(learner_refs - learner_reviewed),
            "reviewed": len(learner_reviewed),
            "missing_work_result": None,
            "negative_mastery_flag": None,
            "attainment_judgement": None,
            "release_status": "NOT_RELEASED",
        }

    parent_union = set().union(*(set(v["event_ids"]) for v in parent_by_learner.values())) if parent_by_learner else set()
    if parent_union != parent_ids:
        raise ValueError("parent learner partitions do not reconcile to parent projection IDs")

    is_synthetic = bool(events) and all(e.get("synthetic") is True for e in events)
    return {
        "dataset_id": data.get("dataset_id"),
        "synthetic": is_synthetic,
        "as_of": cutoff.isoformat().replace("+00:00", "Z"),
        "filtered_event_count": len(filtered),
        "filtered_event_ids": sorted(filtered_ids),
        "parent_projection_event_ids": sorted(parent_ids),
        "admin_projection_event_ids": sorted(admin_ids),
        "reconciliation": {
            "admin_equals_filtered_ledger": admin_ids == set(filtered_ids),
            "parent_is_subset_of_admin": parent_ids.issubset(admin_ids),
            "parent_learner_partitions_equal_parent_projection": parent_union == parent_ids,
        },
        "administrator": {
            "event_count": len(admin_events),
            "event_type_counts": dict(sorted(Counter(e.get("event_type") for e in admin_events).items())),
            "lesson_delivery": dict(sorted(delivery.items())),
            "attendance": dict(sorted(attendance.items())),
            "attempt_states": dict(sorted(attempt_states.items())),
            "submitted_unreviewed": len(submitted_unreviewed),
            "reviewed": len(reviewed),
            "attainment_judgement": attainment_judgement,
            "release_status": "NOT_RELEASED" if data.get("warning", "").upper().find("SYNTHETIC") >= 0 else "BLOCKED_PENDING_REVIEW",
        },
        "parent": {
            "learner_count": len(parent_by_learner),
            "learners": parent_by_learner,
            "event_count": len(parent_ids),
            "attainment_judgement": None,
            "release_status": "NOT_RELEASED",
        },
        "safeguards": {
            "missing_work_is_not_zero": True,
            "missing_work_is_not_negative_mastery": True,
            "attendance_is_not_participation": True,
            "submission_is_not_review": True,
            "synthetic_attainment_judgements": 0,
            "parent_reports_released": 0,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fixture", type=Path, default=DEFAULT_FIXTURE)
    parser.add_argument("--as-of", required=True, help="ISO-8601 timestamp with timezone, e.g. 2026-01-01T12:30:00Z")
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    data = json.loads(args.fixture.read_text(encoding="utf-8"))
    result = build_report(data, args.as_of)
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    print(rendered)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

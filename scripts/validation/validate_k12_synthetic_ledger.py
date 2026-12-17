#!/usr/bin/env python3
"""Validate the synthetic K–12 business-process event ledger.

This checks structural integrity and reporting safeguards only. It does not
certify curriculum alignment, lesson quality, teacher usability, or attainment.
"""
from __future__ import annotations
import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_FIXTURE = ROOT / "product/masterclass/fixtures/k12-business-process-synthetic-ledger-v1.json"
EXPECTED_GRADES = ["K"] + [f"G{i}" for i in range(1, 13)]


def validate_ledger(data: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    scope = data.get("scope", {})
    learners = data.get("learners", [])
    teachers = data.get("teachers", [])
    learner_grades = data.get("learner_grade_records", [])
    events = data.get("events", [])

    if "SYNTHETIC" not in data.get("warning", "").upper():
        errors.append("fixture warning must explicitly identify the data as synthetic")
    if data.get("dataset_id") != "ATOMIC-SYNTHETIC-K12-BIZ-001":
        errors.append("unexpected dataset_id")
    if len(learners) != 5 or scope.get("learners") != 5:
        errors.append("expected five synthetic learners")
    if len(teachers) != 5 or scope.get("teachers") != 5:
        errors.append("expected five synthetic teachers")
    if scope.get("grades") != 13 or len(EXPECTED_GRADES) != 13:
        errors.append("expected Kindergarten plus Grades 1–12")

    learner_ids = {x.get("id") for x in learners}
    teacher_ids = {x.get("id") for x in teachers}
    pairs = {(x.get("learner_ref"), x.get("grade")) for x in learner_grades}
    if len(learner_grades) != 65 or len(pairs) != 65:
        errors.append("learner-grade register must contain 65 unique records")
    if {g for _, g in pairs} != set(EXPECTED_GRADES):
        errors.append("learner-grade register does not cover K and G1–G12")
    for record in learner_grades:
        if record.get("learner_ref") not in learner_ids:
            errors.append(f"unknown learner in learner-grade record: {record.get('learner_ref')}")
        if record.get("teacher_ref") not in teacher_ids:
            errors.append(f"unknown teacher in learner-grade record: {record.get('teacher_ref')}")
        if record.get("synthetic") is not True or record.get("attainment_claims") != "NONE":
            errors.append("learner-grade records must remain synthetic and make no attainment claims")

    event_ids = [e.get("event_id") for e in events]
    if len(events) != scope.get("event_records"):
        errors.append("event count does not match declared scope")
    if len(event_ids) != len(set(event_ids)) or any(not x for x in event_ids):
        errors.append("event IDs must be present and unique")
    for event in events:
        if event.get("synthetic") is not True:
            errors.append(f"non-synthetic event found: {event.get('event_id')}")
        if event.get("learner_ref") not in learner_ids:
            errors.append(f"unknown learner in event: {event.get('event_id')}")
        if event.get("teacher_ref") not in teacher_ids:
            errors.append(f"unknown teacher in event: {event.get('event_id')}")
        if (event.get("learner_ref"), event.get("grade")) not in pairs:
            errors.append(f"event has no matching learner-grade record: {event.get('event_id')}")

    counts = Counter(e.get("event_type") for e in events)
    expected_counts = {
        "placement_recorded": 65,
        "baseline_review": 65,
        "lesson_occurrence": 195,
        "attendance": 195,
        "student_attempt": 195,
        "evidence_review": 130,
        "parent_report_cycle": 65,
        "grade_transition_handover": 60,
        "intervention": 13,
        "scaffold_record": 13,
        "reentry_review": 13,
    }
    for event_type, expected in expected_counts.items():
        if counts[event_type] != expected:
            errors.append(f"{event_type}: expected {expected}, found {counts[event_type]}")

    by_type: dict[str, list[dict[str, Any]]] = {}
    for event in events:
        by_type.setdefault(event.get("event_type", ""), []).append(event)
    occurrences = {e.get("occurrence_ref") for e in by_type.get("lesson_occurrence", [])}
    for event_type in ("attendance", "student_attempt"):
        refs = [e.get("occurrence_ref") for e in by_type.get(event_type, [])]
        if len(refs) != len(occurrences) or set(refs) != occurrences:
            errors.append(f"{event_type} records must match each lesson occurrence exactly once")

    delivery = Counter(e.get("delivery_status") for e in by_type.get("lesson_occurrence", []))
    attendance = Counter(e.get("attendance_status") for e in by_type.get("attendance", []))
    reviews = by_type.get("evidence_review", [])
    if any(e.get("judgement") != "NO_ATTAINMENT_JUDGEMENT" for e in reviews):
        errors.append("synthetic evidence review must not encode attainment judgements")
    if any(e.get("criteria_status") != "NOT_LOADED" for e in reviews):
        errors.append("no rubric criteria are loaded; reviews must remain unjudged")
    reports = by_type.get("parent_report_cycle", [])
    if any(e.get("release_status") != "NOT_RELEASED" for e in reports):
        errors.append("parent reports must remain unreleased in this synthetic fixture")
    if any(e.get("report_status") != "DRAFT_BLOCKED_PENDING_REVIEWED_EVIDENCE" for e in reports):
        errors.append("parent reports must remain blocked pending reviewed evidence")
    if scope.get("attainment_judgements") != 0:
        errors.append("scope must declare zero attainment judgements")

    summary = {
        "dataset_id": data.get("dataset_id"),
        "status": "PASS" if not errors else "FAIL",
        "synthetic": True,
        "learners": len(learners),
        "teachers": len(teachers),
        "grades": EXPECTED_GRADES,
        "learner_grade_records": len(learner_grades),
        "event_records": len(events),
        "event_type_counts": dict(sorted(counts.items())),
        "lesson_delivery": dict(delivery),
        "attendance": dict(attendance),
        "evidence_reviews": len(reviews),
        "attainment_judgements": 0,
        "parent_reports_released": 0,
        "errors": errors,
    }
    if errors:
        raise ValueError(json.dumps(summary, indent=2))
    return summary


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fixture", type=Path, default=DEFAULT_FIXTURE)
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    data = json.loads(args.fixture.read_text(encoding="utf-8"))
    summary = validate_ledger(data)
    rendered = json.dumps(summary, indent=2, ensure_ascii=False)
    print(rendered)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Synthetic K–12 Reporting Prototype — Derived from Event Ledger

**Dataset:** [Synthetic event ledger](fixtures/k12-business-process-synthetic-ledger-v1.json)  
**Warning:** All figures are synthetic test data, not real school results, curriculum coverage or attainment claims.

## 1. Reconciled operational totals

- Learners: 5; teachers: 5; grade contexts: 13.
- Learner-grade records: 65; event records: 1009.
- Attainment judgements: 0.

| Measure | Count |
|---|---:|
| Lesson occurrences | 195 |
| Delivered | 130 |
| Deferred | 65 |
| Attendance records | 195 |
| Present | 182 |
| Absent | 12 |
| Re-entry review flags | 1 |
| Task attempts | 195 |
| Attempted | 130 |
| Not yet attempted | 65 |
| Evidence reviews | 130 |
| Review required | 130 |
| Parent report cycles | 65 |
| Reports released | 0 |
| Grade transition handovers | 60 |

## 2. Learner operational summaries

- **SYN-LRN-001 (steady_progression_extension):** attendance {"PRESENT":39}; delivery {"DELIVERED":26,"DEFERRED":13}; attempts {"ATTEMPTED":26,"NOT_YET_ATTEMPTED":13}.
- **SYN-LRN-002 (foundational_gap_intervention):** attendance {"PRESENT":39}; delivery {"DELIVERED":26,"DEFERRED":13}; attempts {"ATTEMPTED":26,"NOT_YET_ATTEMPTED":13}.
- **SYN-LRN-003 (oral_strong_written_variable):** attendance {"PRESENT":39}; delivery {"DELIVERED":26,"DEFERRED":13}; attempts {"ATTEMPTED":26,"NOT_YET_ATTEMPTED":13}.
- **SYN-LRN-004 (multilingual_scaffold_to_independent):** attendance {"PRESENT":39}; delivery {"DELIVERED":26,"DEFERRED":13}; attempts {"ATTEMPTED":26,"NOT_YET_ATTEMPTED":13}.
- **SYN-LRN-005 (interrupted_attendance_reentry):** attendance {"PRESENT":26,"ABSENT":12,"REENTRY_REVIEW":1}; delivery {"DELIVERED":26,"DEFERRED":13}; attempts {"ATTEMPTED":26,"NOT_YET_ATTEMPTED":13}.

## 3. Parent report prototypes — Grade 12 simulation cut-off

These deliberately cautious examples demonstrate report logic when approved curriculum criteria and rubrics are unavailable. They are not releasable parent reports.

### SYN-LRN-001 — steady progression extension
- Learning judgement: **not issued**; verified Grade 12 criteria/rubrics are not loaded.
- Lesson occurrences: 2 delivered; 1 deferred.
- Task events: 2 attempted; 1 not yet attempted.
- Attendance: 3 records; 0 absent.
- Evidence reviews awaiting criteria/review: 2.
- Next action: verify curriculum source, task criteria and evidence before issuing attainment statements.

### SYN-LRN-002 — foundational gap intervention
- Learning judgement: **not issued**; verified Grade 12 criteria/rubrics are not loaded.
- Lesson occurrences: 2 delivered; 1 deferred.
- Task events: 2 attempted; 1 not yet attempted.
- Attendance: 3 records; 0 absent.
- Evidence reviews awaiting criteria/review: 2.
- Next action: verify curriculum source, task criteria and evidence before issuing attainment statements.

### SYN-LRN-003 — oral strong written variable
- Learning judgement: **not issued**; verified Grade 12 criteria/rubrics are not loaded.
- Lesson occurrences: 2 delivered; 1 deferred.
- Task events: 2 attempted; 1 not yet attempted.
- Attendance: 3 records; 0 absent.
- Evidence reviews awaiting criteria/review: 2.
- Next action: verify curriculum source, task criteria and evidence before issuing attainment statements.

### SYN-LRN-004 — multilingual scaffold to independent
- Learning judgement: **not issued**; verified Grade 12 criteria/rubrics are not loaded.
- Lesson occurrences: 2 delivered; 1 deferred.
- Task events: 2 attempted; 1 not yet attempted.
- Attendance: 3 records; 0 absent.
- Evidence reviews awaiting criteria/review: 2.
- Next action: verify curriculum source, task criteria and evidence before issuing attainment statements.

### SYN-LRN-005 — interrupted attendance reentry
- Learning judgement: **not issued**; verified Grade 12 criteria/rubrics are not loaded.
- Lesson occurrences: 2 delivered; 1 deferred.
- Task events: 2 attempted; 1 not yet attempted.
- Attendance: 3 records; 1 absent.
- Evidence reviews awaiting criteria/review: 2.
- Next action: verify curriculum source, task criteria and evidence before issuing attainment statements.

## 4. Administrative interpretation

- Operational totals can be counted independently for delivery, attendance, attempts, evidence review, reporting and transitions.
- Academic attainment is **unavailable** in this fixture because no verified criteria/rubrics are loaded. The correct result is not zero achievement, 100% mastery or an invented average.
- Parent report cycles remain draft-blocked; none are released.
- Grade transition handovers are simulated and pending source validation.
- Guardian permissions are not modelled as real identities; no real communication can be authorized.

## 5. What this fixture demonstrates

- Five synthetic learners represented across all thirteen grade contexts (65 learner-grade records).
- Five synthetic teacher assignments.
- 195 learner/lesson occurrence records, with separate delivery, attendance and attempt events.
- Separate evidence review, intervention, scaffold, re-entry, parent-report and transition events.
- Reproducible operational totals derived from the event ledger.
- Parent reporting that suppresses unsupported attainment claims.
- Admin reporting that exposes missing sources, criteria and reviews.

## 6. What it does not demonstrate

It does not establish curriculum coverage, learner mastery, intervention causation, real attendance patterns, deployed permissions, parent delivery, or teacher usability. It is a deterministic synthetic process fixture, not live school data.

**Acceptance rule:** every displayed number must be reproducible from the linked event ledger. Unsupported academic claims are withheld.


## 7. Event-derived snapshot implementation

The executable projection is `scripts/reporting/build_k12_event_derived_report.py`. It consumes the existing event ledger; it does not create a second event store.

Run:

```bash
python scripts/validation/validate_k12_synthetic_ledger.py
python scripts/reporting/build_k12_event_derived_report.py --as-of 2039-12-31T23:59:59Z
```

The report requires an ISO-8601 `as_of` value with an explicit timezone. Events without `occurred_at` fail closed. Events later than the cut-off are excluded before any projection is calculated.

The administrator projection carries every filtered event ID. Parent projections are grouped by opaque learner reference and carry only parent-relevant event IDs. The implementation asserts that:
- administrator event IDs equal the filtered ledger event IDs;
- parent event IDs are a subset of administrator event IDs; and
- the union of parent learner partitions equals the parent projection event IDs.

The synthetic fixture now includes deterministic `occurred_at` values solely to exercise cut-off behavior. These generated timestamps are test scaffolding, not historical school dates. The fixture's synthetic warning remains in force.

Evidence coverage is counted separately:
- delivered lesson occurrences;
- attendance states;
- attempted tasks with work-evidence references;
- not-yet-attempted tasks;
- submitted evidence still awaiting a qualifying review; and
- evidence with an explicit reviewed state and loaded criteria.

A review-required event is not treated as a completed review. Attainment remains null because this fixture has no loaded criteria or valid real-student judgement records. Parent and administrator release states remain locked. Missing work is represented as null, never 0% or a negative mastery flag.

CI runs both the ledger validator and event-derived reporting tests, including earlier-cut-off exclusion, exact event-ID reconciliation, missing-work safeguards, timezone enforcement and fail-closed behavior for missing timestamps.

**Limit:** This is a deterministic reporting prototype over synthetic data. It does not yet establish identity/guardian authorization, privacy controls in a deployed application, approved curriculum criteria, aggregation rules, or real parent delivery.

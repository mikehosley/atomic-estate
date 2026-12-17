# Synthetic K–12 Reporting Prototype — Derived from Event Ledger

**Dataset:** [K–12 synthetic event ledger](../fixtures/k12-business-process-synthetic-ledger-v1.json)  
**Warning:** All figures and learner scenarios below are synthetic test data. They are not real school results, curriculum coverage or attainment claims.

## 1. Data reconciliation

- Learners: 5
- Teachers: 5
- Grade contexts: 13
- Learner-grade records: 65
- Event records: 1009
- Attainment judgements: 0

### Event-derived operational totals

| Measure | Synthetic count |
|---|---:|
| Lesson occurrences planned | 195 |
| Delivered | 130 |
| Deferred | 65 |
| Attendance events | 195 |
| Present | 182 |
| Absent | 12 |
| Re-entry review flags | 1 |
| Student attempt events | 195 |
| Attempted | 130 |
| Not yet attempted | 65 |
| Evidence review records | 130 |
| Review required | 130 |
| Parent report cycles | 65 |
| Reports released | 0 |
| Grade transition handovers | 60 |

No attainment or mastery result is reported because no verified curriculum criteria/rubrics have been loaded into this fixture.

## 2. Synthetic learner operational summary

| Learner | Scenario | Attendance events | Lesson occurrences | Attempts | Evidence reviews awaiting criteria/review |
| SYN-LRN-001 | steady_progression_extension | PRESENT: 39 | DELIVERED: 26, DEFERRED: 13 | ATTEMPTED: 26, NOT_YET_ATTEMPTED: 13 | 26 |
| SYN-LRN-002 | foundational_gap_intervention | PRESENT: 39 | DELIVERED: 26, DEFERRED: 13 | ATTEMPTED: 26, NOT_YET_ATTEMPTED: 13 | 26 |
| SYN-LRN-003 | oral_strong_written_variable | PRESENT: 39 | DELIVERED: 26, DEFERRED: 13 | ATTEMPTED: 26, NOT_YET_ATTEMPTED: 13 | 26 |
| SYN-LRN-004 | multilingual_scaffold_to_independent | PRESENT: 39 | DELIVERED: 26, DEFERRED: 13 | ATTEMPTED: 26, NOT_YET_ATTEMPTED: 13 | 26 |
| SYN-LRN-005 | interrupted_attendance_reentry | PRESENT: 26, ABSENT: 12, REENTRY_REVIEW: 1 | DELIVERED: 26, DEFERRED: 13 | ATTEMPTED: 26, NOT_YET_ATTEMPTED: 13 | 26 |

## 3. Parent report prototype — Grade 12 simulation cut-off

These are deliberately cautious examples generated from the synthetic Grade 12 event path. They demonstrate what can be reported and what must be withheld when curriculum descriptors and scoring criteria are unavailable.

### SYN-LRN-001 — steady progression extension
- **Learning judgement:** Not issued. Verified Grade 12 criteria/rubrics are not loaded in this fixture.
- **Class activity record:** 2 delivered and 1 deferred synthetic lesson occurrences.
- **Participation evidence:** 2 attempted and 1 not-yet-attempted task events.
- **Attendance:** 3 synthetic attendance records; 0 marked absent.
- **Evidence limitation:** 2 evidence review records remain review-required because approved criteria are not loaded.
- **Next school action:** verify the grade's source, criteria and evidence; review before issuing any attainment statement.

### SYN-LRN-002 — foundational gap intervention
- **Learning judgement:** Not issued. Verified Grade 12 criteria/rubrics are not loaded in this fixture.
- **Class activity record:** 2 delivered and 1 deferred synthetic lesson occurrences.
- **Participation evidence:** 2 attempted and 1 not-yet-attempted task events.
- **Attendance:** 3 synthetic attendance records; 0 marked absent.
- **Evidence limitation:** 2 evidence review records remain review-required because approved criteria are not loaded.
- **Next school action:** verify the grade's source, criteria and evidence; review before issuing any attainment statement.

### SYN-LRN-003 — oral strong written variable
- **Learning judgement:** Not issued. Verified Grade 12 criteria/rubrics are not loaded in this fixture.
- **Class activity record:** 2 delivered and 1 deferred synthetic lesson occurrences.
- **Participation evidence:** 2 attempted and 1 not-yet-attempted task events.
- **Attendance:** 3 synthetic attendance records; 0 marked absent.
- **Evidence limitation:** 2 evidence review records remain review-required because approved criteria are not loaded.
- **Next school action:** verify the grade's source, criteria and evidence; review before issuing any attainment statement.

### SYN-LRN-004 — multilingual scaffold to independent
- **Learning judgement:** Not issued. Verified Grade 12 criteria/rubrics are not loaded in this fixture.
- **Class activity record:** 2 delivered and 1 deferred synthetic lesson occurrences.
- **Participation evidence:** 2 attempted and 1 not-yet-attempted task events.
- **Attendance:** 3 synthetic attendance records; 0 marked absent.
- **Evidence limitation:** 2 evidence review records remain review-required because approved criteria are not loaded.
- **Next school action:** verify the grade's source, criteria and evidence; review before issuing any attainment statement.

### SYN-LRN-005 — interrupted attendance reentry
- **Learning judgement:** Not issued. Verified Grade 12 criteria/rubrics are not loaded in this fixture.
- **Class activity record:** 2 delivered and 1 deferred synthetic lesson occurrences.
- **Participation evidence:** 2 attempted and 1 not-yet-attempted task events.
- **Attendance:** 3 synthetic attendance records; 1 marked absent.
- **Evidence limitation:** 2 evidence review records remain review-required because approved criteria are not loaded.
- **Next school action:** verify the grade's source, criteria and evidence; review before issuing any attainment statement.

These are not reports for release to real parents. They are test outputs showing that the report generator must suppress unsupported attainment claims and expose evidence limitations.

## 4. Administrative report prototype

### Operational view
- Planned lesson occurrences and delivery states can be counted from occurrence events.
- Attendance can be summarized from attendance events, independently of attainment.
- Task attempts and review backlog can be counted independently.
- Parent report cycles and release states can be monitored.
- Transition handovers can be tracked across the twelve grade boundaries.

### Academic view
The fixture contains zero attainment judgements. Therefore an academically honest admin report must show **attainment reporting unavailable / source criteria not loaded**, rather than zero achievement, 100% mastery, or a fabricated average.

### Data-quality exceptions
1. Curriculum/source status remains blocked or review-required for the grade records in this fixture.
2. Assessment criteria are not loaded; evidence reviews cannot generate attainment judgements.
3. Parent reports are draft-blocked and none are released.
4. Grade transitions are simulated but pending source validation.
5. The fixture has no real guardian permissions, so no real communication can be authorized.

## 5. What this fixture proves

- Five learner histories can be represented across all thirteen grade contexts.
- Teacher assignment can be traced by grade.
- Lesson occurrence, attendance, attempt, evidence review, intervention/scaffold/re-entry, report cycle and transition events can be stored separately.
- Operational totals can be derived from the event ledger.
- Parent-report logic can suppress unsupported learning claims.
- Admin reporting can expose missing curriculum, criteria and review work rather than hiding it.

## 6. What it does not prove

- That any grade's curriculum has been covered.
- That a learner has mastered a skill.
- That an intervention caused improvement.
- That the attendance pattern reflects a real school.
- That parent permissions, access controls or report delivery work in a deployed application.
- That the event schema is final or that teachers can capture events efficiently.

**Acceptance rule:** every displayed total above must be reproducible from the linked event ledger. Any report number that cannot be recomputed from its source events must be rejected.

# Atomic K–12 Business Process and Learning Progression Simulation

**Run ID:** ATOMIC-K12-BIZ-LEARNING-SIM-001  
**Scope:** Kindergarten through Grade 12, all thirteen year levels  
**Participants:** Five synthetic teacher records and five synthetic learner records  
**Purpose:** Validate the school operating process, learning-evidence lifecycle and reporting data requirements for parents, teachers, administrators and management.  
**Status:** Simulation design and data requirements; synthetic execution only. No real school data or real participants used.

## 1. Correct test objective

This is not primarily a screen-navigation or teacher-usability test. It is a combined **business-process test and longitudinal learning-progression test**.

The test must answer:

- Can the school operate the learner journey consistently from entry through Grade 12?
- Can every important operational event be recorded once and reused in the right reports?
- Can the system distinguish what was planned, taught, attended, attempted, assessed, demonstrated, supported and reported?
- Can learning evidence follow a learner across lessons, terms, teachers and grades without losing its source or context?
- Can a parent receive a truthful, understandable report without seeing internal administrative noise or unsupported mastery claims?
- Can an administrator see operational health, curriculum delivery and cohort-level learning patterns without exposing unnecessary individual learner data?
- Can management identify system-wide issues and resource needs from aggregated, auditable information?

The previous document, `k12-teacher-student-walkthrough-findings.md`, tested the written teacher/student workflow and its usability risks. It is not a substitute for this business-process and progression test. This document defines the intended test.

## 2. Test population and longitudinal design

Create five synthetic learner identities and five synthetic teacher identities. Each learner has a complete simulated pathway from Kindergarten through Grade 12: 13 grade-year records per learner, 65 learner-year records in total. The five teacher identities are assigned across the grade bands and rotate through grade transitions so the test exercises handover, continuity and differing teacher responsibilities.

No real student names, dates of birth, parent contacts, grades or work samples are to be used. Use clearly synthetic IDs such as `SYN-LRN-001` and `SYN-TCH-001`.

### Teacher test roles

| Synthetic ID | Teaching assignment for test | Process stress tested |
|---|---|---|
| SYN-TCH-001 | Kindergarten–Grade 2 | Early-years onboarding, foundational skill evidence, family communication and transition to formal primary stages |
| SYN-TCH-002 | Grades 3–5 | Multi-year progression, work sampling, intervention follow-up and primary reporting |
| SYN-TCH-003 | Grade 6 and Grade 7 | Primary/secondary transition, receiving-teacher handover and prerequisite visibility |
| SYN-TCH-004 | Grades 8–10 | Secondary course progression, assessment calendar, curriculum coverage and Grade 10 course boundaries |
| SYN-TCH-005 | Grades 11–12 | Integrated senior pathway, assessment evidence, attainment reporting and exit/transition records |

These are test assignments, not a proposed staffing structure. Real schools may allocate teachers differently. Include a teacher-change event in the learner history so handover is exercised even where a synthetic teacher owns consecutive grades.

### Learner test profiles

The profiles are test dimensions, not fixed ability labels. They must not become permanent learner classifications.

| Synthetic ID | Test trajectory | Reporting/data behavior to test |
|---|---|---|
| SYN-LRN-001 | Secure early foundations; steady progression; occasional extension | Positive progression, extension evidence and accurate recognition without inflated claims |
| SYN-LRN-002 | Uneven foundational literacy; targeted support; gradual improvement | Baseline, prerequisite gap, intervention, review cycle and parent communication |
| SYN-LRN-003 | Strong oral reasoning; variable written production | Distinguish oral and written evidence; avoid claiming a written outcome from oral evidence |
| SYN-LRN-004 | Multilingual development; strong conceptual understanding; language scaffolds | Separate language-development evidence from subject reasoning; show scaffolded and independent performance distinctly |
| SYN-LRN-005 | Irregular attendance and interrupted learning; re-entry and catch-up | Attendance impact, missing evidence, re-entry baseline, catch-up plan and careful interpretation of progress |

Do not assign numeric achievement scores or grade-level mastery claims to these synthetic trajectories unless a verified rubric and scoring rule have been loaded. The profiles define event paths to test, not fabricated curriculum results.

## 3. Business process to simulate

Run the full lifecycle in sequence. Every stage must produce structured events with timestamps, responsible role, learner/class references and links to the relevant source or evidence.

### A. Enquiry, admission and learner setup
- Enquiry/application received.
- Admission decision and enrolment confirmed.
- Learner identity created; duplicate check performed.
- Parent/guardian relationship and communication permissions recorded in the protected system.
- Grade/year placement, curriculum lane and class assignment established.
- Prior records and transfer evidence requested, received, reviewed or marked unavailable.
- Consent, safeguarding and data-sharing permissions checked.

**Test:** no learner can enter reporting with an ambiguous identity, unverified guardian relationship or missing curriculum placement. A missing prior record must remain a visible gap, not a fabricated baseline.

### B. Entry baseline and placement
- Entry baseline planned and administered where appropriate.
- Evidence source, task/rubric version, date and assessor recorded.
- Prior attainment reviewed separately from new baseline evidence.
- Prerequisite gaps and strengths documented with evidence.
- Placement decision and any review date recorded.
- Parent/guardian informed through an authorized channel where required.

**Test:** distinguish age/grade placement from demonstrated skill. A baseline is a starting observation, not a diagnosis or permanent label.

### C. Course and calendar setup
- Curriculum lane and grade-level framework/version assigned.
- Course, term, teaching days, timetable, holidays and assessment windows loaded.
- Lessons linked to canonical preamble/Atom/Packet identities.
- Calendar occurrences linked separately to lesson identity.
- Teacher, class and room/resource assignments recorded.
- Conflicts, cancellations and rescheduling captured as operational events.

**Test:** a rescheduled lesson does not create a new instructional identity. Planned curriculum coverage is not reported as delivered coverage.

### D. Daily lesson preparation and delivery
- Approved lesson preamble and resources checked.
- Daily handout/reading made available at walk-in.
- Minute zero: quiet reading or OCR-driven cold start selected for the day's material.
- Attendance recorded during opening as practical; no rigid minute-four compliance rule.
- Teacher preamble delivered when class is ready, with around minute five only an aspiration.
- Lesson delivered, partly delivered, deferred or cancelled recorded accurately.
- Actual materials and deviations documented.
- Student work/participation evidence captured separately from attendance.

**Test:** planned, prepared, opened, delivered and completed are distinct states. OCR capture does not validate content or establish learning.

### E. Assessment and evidence review
- Assessment/task assigned with exact task and rubric/version.
- Student attempt or non-attempt recorded.
- Evidence locator or protected work reference stored.
- Teacher review and feedback recorded.
- Criteria-level result recorded only where the rubric supports it.
- Evidence state selected with rationale.
- Reassessment, moderation or second review linked to the original event.
- Corrections supersede earlier records without deleting the audit trail.

**Test:** submission is not mastery; an unreviewed task is not an assessed result; absence of evidence is not evidence of inability.

### F. Intervention and support cycle
- Need identified from reviewed evidence, not inference alone.
- Specific skill/prerequisite and supporting evidence linked.
- Intervention selected from an approved resource or explicitly recorded as a teacher-designed adaptation.
- Owner, frequency, start date and review date assigned.
- Support sessions and learner response recorded.
- Review decision: continue, adapt, close or escalate.
- Parent/guardian communication recorded where appropriate.

**Test:** the system can show whether support was delivered and whether relevant evidence changed afterward. It must not claim causation merely because a score changed after an intervention.

### G. Parent reporting and communication
- Reporting period and evidence cut-off date defined.
- Only reviewed, releasable evidence included.
- Curriculum expectations explained in plain language.
- Demonstrated strengths, current development, gaps and next steps stated with context.
- Attendance and engagement reported separately from attainment.
- Interventions and school actions summarized without exposing confidential internal notes.
- Missing evidence and limitations disclosed.
- Report reviewed and authorized before release.
- Delivery, parent acknowledgement, questions and follow-up recorded.

**Test:** a parent can understand what the learner can currently do, what evidence supports the statement, what is still developing and what happens next. The report must not overstate certainty.

### H. Administration and management reporting
- Class lists, enrolment and withdrawals reconciled.
- Attendance totals and exceptions calculated from attendance events.
- Timetable and lesson delivery reconciled.
- Planned vs delivered curriculum coverage calculated from actual lesson status.
- Assessment completion and evidence review backlog reported.
- Intervention caseload, review timeliness and unresolved actions reported.
- Teacher allocation/workload and substitute coverage summarized.
- Cohort progression and transition readiness summarized only where evidence coverage permits.
- Data-quality exceptions and overdue approvals exposed.
- Aggregates checked for small-cohort privacy risks.

**Test:** all totals reconcile to underlying events; filters and cut-off dates are explicit; administrators can drill down only to records they are authorized to see.

### I. Grade transition, transfer and exit
- End-of-year evidence snapshot prepared.
- Unresolved gaps, active interventions and evidence limitations summarized.
- Receiving teacher/grade receives an authorized handover.
- New grade placement and calendar context created without changing historical lesson/evidence identity.
- Transition baseline or diagnostic tasks recorded where required.
- Transfer/withdrawal/exit status and record access/retention rules applied.
- Parent receives the appropriate transition/exit report.

**Test:** a receiving teacher can understand the learner's current evidence and next steps without treating last year's labels as permanent truth. Historical records remain attributable to the teacher, source, task and time.

## 4. Learning progression model to test

The progression model must connect curriculum expectations to canonical skills and actual evidence. The data path is:

**Framework descriptor → grade/stage expectation → canonical Atom/Packet → lesson preamble → scheduled lesson occurrence → student task → evidence → teacher review → progress judgement → next instructional action → report.**

Every link must be explicit or marked missing/unverified. Do not manufacture a link to make a report complete.

### Progression dimensions

Use the shared dimensions only when relevant to the verified curriculum and lesson:
- oral language and listening;
- reading and viewing;
- writing and representation;
- language knowledge and conventions;
- literary and multimodal understanding;
- research and information use;
- reasoning and use of evidence;
- independence and transfer.

A lesson need not assess every dimension. A learner's progress profile is assembled from the evidence actually collected over time, not from a requirement to tick every dimension each week.

### Evidence states

- NOT OBSERVED
- NOT YET ATTEMPTED
- ATTEMPTED
- DEVELOPING
- DEMONSTRATED
- REVIEW REQUIRED

States apply to a specific skill/task/context/time and are not permanent labels. Teacher observation, student self-assessment and scored assessment remain distinct evidence types.

### Progression decision rules
1. State the exact skill/descriptor and version.
2. State the task, criteria/rubric and version.
3. Link the evidence and reviewer.
4. Record the observed result and context, including scaffold level where relevant.
5. State the evidence judgement and rationale.
6. Record confidence/coverage limitations where the evidence is sparse or conflicting.
7. Record the next teaching or practice action.
8. Revisit with later evidence; do not erase earlier history.

No universal percentage mastery threshold is assumed. Any aggregation rule must be defined, curriculum-appropriate, validated and disclosed before use.

## 5. Data event model required for the test

Store source events as append-only or auditable records. Derived reports should be reproducible from those events and a stated reporting cut-off.

| Event family | Minimum data fields |
|---|---|
| Learner lifecycle | learner_ref, event_type, effective_date, actor, status, source_ref |
| Guardian/permission | learner_ref, guardian_ref, relationship, permission_scope, effective_from/to, verification_status |
| Placement | learner_ref, grade, curriculum_lane/version, class_ref, decision, reviewer, evidence_refs |
| Baseline | learner_ref, skill/descriptor_ref, task/rubric_version, date, assessor, evidence_ref, result/state, limitations |
| Course/calendar | course_ref, grade, term, calendar_version, lesson_ref, occurrence_ref, date/time, assigned_teacher, status |
| Lesson delivery | occurrence_ref, teacher_ref, prepared_status, delivery_status, actual_start/end where useful, materials_ref, deviation_reason |
| Attendance | learner_ref, occurrence_ref, attendance_status, recorded_by, correction/supersession_ref |
| Student attempt | learner_ref, task_ref/version, occurrence_ref, attempt_status, submitted_at, evidence_locator |
| Assessment/review | learner_ref, task/rubric_version, criteria_ref, reviewer, result, evidence_ref, feedback_ref, review_status |
| Progress judgement | learner_ref, Atom/Packet/descriptor_ref, evidence_refs, state, rationale, scaffold/context, reviewer, event_time |
| Intervention | learner_ref, identified_need_ref, evidence_refs, plan_ref, owner, start/review dates, delivery events, outcome/review decision |
| Communication | learner_ref, authorized_recipient_ref, report/communication_ref, channel, approval, sent_at, acknowledgement/follow-up |
| Teacher operations | teacher_ref, class/course, assignment period, scheduled load, actual delivery, absence/substitute cover, approved workload measure |
| Transition/exit | learner_ref, from_grade/to_grade, evidence_snapshot_ref, open_actions, receiving_owner, decision, date |
| Data quality | record_ref, issue_type, severity, detected_at, owner, resolution_status, resolution_ref |

Use pseudonymous learner references in analytics. Personally identifying information and guardian contacts belong in the secured operational store, not GitHub.

## 6. Parent report data product

The parent report should be a concise, period-specific interpretation of evidence, not a dump of school database fields.

### Required report sections
1. Learner, grade, reporting period and report issue date.
2. Curriculum/course context in parent-understandable language.
3. What the learner has studied during the period.
4. Demonstrated learning: skill/expectation, evidence context and what the learner can do.
5. Developing learning: what is emerging and what support remains useful.
6. Work not yet attempted, missing or not reviewed — distinguished carefully.
7. Attendance/participation summary, separately from attainment.
8. Teacher feedback and learner voice where collected.
9. Intervention/support provided and review status.
10. Specific next steps for learner, teacher and family.
11. Evidence coverage/limitations and any relevant assessment conditions.
12. Teacher and authorized reviewer sign-off.

### Parent-report guardrails
- Do not show internal Atom IDs, raw event codes or technical metadata.
- Do not expose private staff notes, safeguarding records or another learner's data.
- Do not describe a child as a fixed ability category.
- Do not turn missing evidence into a negative attainment judgement.
- Do not present an unreviewed submission as achievement.
- Do not compare learners or rank children unless a separately authorized, defensible policy requires it.
- Make claims traceable to approved evidence internally, even though the parent sees plain language.
- Explain what the school will do next, not merely what the child failed to do.

## 7. Administrative report suite

| Report | Core measures | Required cautions |
|---|---|---|
| Enrolment and cohort | active learners, entries, exits, grade/class distribution | reconcile effective dates and duplicate identities |
| Attendance | present/absent/late/authorized absence by learner, class, grade, period | not an attainment measure; define denominator and exclusions |
| Timetable and delivery | scheduled vs delivered/deferred/cancelled occurrences | do not equate scheduled with taught |
| Curriculum coverage | planned vs actually taught descriptors/lessons | coverage needs verified mapping and delivery evidence |
| Assessment operations | assigned, attempted, submitted, reviewed, overdue | separate attempts from results and review backlog |
| Learning progression | evidence states by skill/grade/cohort over time | expose evidence coverage; no unsupported mastery percentage |
| Intervention | active caseload, sessions delivered, reviews due, outcomes observed | association is not causation |
| Teacher operations | assigned classes, scheduled periods, delivered periods, absence/substitute cover | define workload policy; avoid simplistic productivity ranking |
| Parent reporting | reports due, approved, sent, acknowledged, follow-ups outstanding | restrict access and record reporting cut-off |
| Transition readiness | open prerequisite evidence, active support, handover completion | readiness decision needs explicit criteria and reviewer |
| Data quality | missing sources, unmapped descriptors, incomplete reviews, identity conflicts | show owner, age of issue and resolution status |
| Management overview | cohort trends, delivery risk, staffing/resource pressure, intervention demand | aggregate and suppress small groups where identification risk exists |

Every report must display: reporting period, as-of date, filter criteria, definitions, data completeness, owner and drill-down permissions.

## 8. Five-learner longitudinal scenario matrix

Each of the five synthetic learners receives 13 grade-year records (65 in total). For every learner-year, simulate:
- enrolment/placement and curriculum lane;
- baseline or carry-forward evidence review;
- course/calendar allocation;
- representative lesson occurrences and attendance events;
- student attempts and teacher reviews;
- progress judgements only where criteria and evidence exist;
- intervention or extension events where the scenario calls for them;
- parent report production;
- end-of-year snapshot and next-grade handover.

Do not fabricate 13 years of subject-specific attainment results. The purpose is to test the data lifecycle and reporting logic. Content-specific learning claims are only loaded when actual curriculum and lesson sources, tasks and rubrics are available.

### Scenario-specific event paths
- **SYN-LRN-001:** include evidence of secure prior learning, later extension and a case where the report must distinguish “more advanced task attempted” from “new skill demonstrated”.
- **SYN-LRN-002:** include an entry gap, intervention plan, sessions delivered, review and subsequent evidence. Test that the parent report describes the support and observed change without asserting causation.
- **SYN-LRN-003:** include oral evidence and written task evidence as separate records. Test that oral success does not automatically satisfy a written outcome.
- **SYN-LRN-004:** include scaffolded and independent attempts, language support and subject reasoning evidence. Test that scaffold level is visible to the teacher but parent wording remains respectful and clear.
- **SYN-LRN-005:** include absences, interrupted evidence, re-entry baseline, catch-up planning and a report that explicitly says when the school lacks enough evidence to judge a skill.

## 9. Business-process acceptance tests

The simulation passes a process only when the following can be demonstrated from event records and resulting reports.

| Test | Acceptance condition |
|---|---|
| BP01 Identity | No duplicate or ambiguous learner identity; guardian permissions verified before report release. |
| BP02 Entry | Placement and baseline are separate, source-linked records; missing prior records remain visible. |
| BP03 Curriculum | Each grade has a verified framework/version; unverified mappings are excluded from coverage claims. |
| BP04 Calendar | Lesson identity and schedule occurrence remain distinct through rescheduling and repetition. |
| BP05 Delivery | Planned, prepared, delivered, deferred and cancelled are separately countable. |
| BP06 Attendance | Corrections preserve history; attendance never populates attainment state. |
| BP07 Evidence | Every judgement links to task, criteria, evidence, reviewer and date. |
| BP08 Progression | Cross-grade skill history is traceable; unsupported mappings are flagged rather than inferred. |
| BP09 Intervention | Need, action, owner, delivery, review and outcome evidence form a complete chain. |
| BP10 Parent report | Every claim is supported by reviewed, releasable evidence; gaps and cut-off are disclosed. |
| BP11 Administration | Counts reconcile to event records and report definitions; filters and denominators are explicit. |
| BP12 Transition | Receiving teacher sees authorized evidence, active supports and open actions; prior records retain provenance. |
| BP13 Privacy | Parent, teacher, administrator and management roles see only authorized fields and cohorts. |
| BP14 Audit | Corrections, approvals and report releases are attributable and reconstructable. |
| BP15 Data quality | Missing source, mapping, rubric, review or permission creates a visible exception, not a silent default. |

## 10. Friction-point register for this business-process test

| ID | Severity | Likely friction to test | Data/report consequence |
|---|---|---|---|
| B01 | P0 | No agreed data dictionary and event ownership | Inconsistent records; reports cannot reconcile |
| B02 | P0 | Curriculum framework and skill mapping gaps by grade | False coverage/progression claims |
| B03 | P0 | No validated assessment criteria for some skills | Unsupported attainment labels |
| B04 | P0 | Missing or inconsistent source preambles | Lesson delivery and curriculum reporting unreliable |
| B05 | P1 | Multiple identities or grade/class changes not effective-dated | Broken longitudinal learner history |
| B06 | P1 | Attendance, delivery, attempt and achievement stored as one status | Parent/admin reports misrepresent reality |
| B07 | P1 | Evidence locators not retained or permissioned | Judgements cannot be audited |
| B08 | P1 | Parent/guardian authority and report release rules unclear | Privacy and safeguarding risk |
| B09 | P1 | Teacher changes lose active interventions and context | Repeated assessment; poor continuity |
| B10 | P1 | Intervention delivery not recorded separately from plan creation | False claims that support occurred |
| B11 | P1 | Report cut-off dates and late evidence rules unclear | Inconsistent parent reports |
| B12 | P1 | Rubric/task versions change without versioned history | Results not comparable or reproducible |
| B13 | P1 | Transfer/withdrawal and retention process undefined | Incomplete exit records or inappropriate access |
| B14 | P2 | Parent language too technical or deficit-focused | Low trust and poor actionability |
| B15 | P2 | Small cohort aggregation exposes individuals | Re-identification in admin/management reports |
| B16 | P2 | Teachers duplicate entry across lesson, assessment and report screens | Low adoption and data-quality errors |
| B17 | P2 | No workflow for conflicting evidence or moderation | Overconfident progress statements |
| B18 | P2 | Student voice/self-assessment conflated with teacher judgement | Evidence type becomes misleading |
| B19 | P2 | No overdue-action ownership or escalation | Interventions and reports stall |
| B20 | P2 | Reporting metrics lack denominator/definition | Comparisons become misleading |

Severity is provisional until the event simulation confirms frequency and impact.

## 11. Required test outputs

The run should produce:
1. 5 synthetic teacher records and role assignments.
2. 5 synthetic learner records.
3. 65 learner-grade lifecycle records.
4. A synthetic event ledger covering all business-process stages.
5. A curriculum/Atom/Packet mapping exception register.
6. A sample parent report for each learner at selected reporting cut-offs, with traceable evidence.
7. An administrative report pack with reconciled totals and explicit definitions.
8. A grade-transition handover record for each learner at each transition.
9. A data-quality and privacy exception register.
10. A measured friction list with severity, frequency, consequence, owner and proposed correction.
11. A field-level data dictionary and report lineage map.
12. A retest record showing which fixes resolve which reporting defects.

## 12. Execution discipline and limitations

- Start with Kindergarten and proceed sequentially through Grade 12.
- Use real curriculum and lesson source records where available; label every synthetic fixture.
- A source-blocked grade can test process mechanics but cannot certify curriculum progression or lesson outcomes.
- Do not invent scores, rubric results, curriculum alignment or mastery.
- All synthetic data must be visibly marked and excluded from real analytics.
- No real learner-identifiable data may enter GitHub.
- The report generator must derive its output from the event ledger; do not hand-author report numbers independently of source events.
- If the event ledger cannot reproduce a report, the report is not accepted.
- If a field is not captured, record it as a data-model gap rather than silently deriving it.

**Success criterion:** the same underlying, permissioned event history can produce an accurate parent report, an operational administrative report and a defensible longitudinal learning-progress view, each with the correct audience, level of detail, definitions and limitations.


## 13. First synthetic execution artifacts

The first deterministic synthetic fixture is committed at `product/masterclass/fixtures/k12-business-process-synthetic-ledger-v1.json`. It contains five synthetic learners, five synthetic teachers, 65 learner-grade records and 1,009 event records across Kindergarten–Grade 12. The fixture deliberately contains zero attainment judgements because verified curriculum criteria and rubrics have not been loaded.

A derived reporting prototype is committed at `product/masterclass/k12-synthetic-reporting-prototype.md`. It reconciles delivery, attendance, attempts, evidence review, parent report cycles and transitions from the event ledger. It also demonstrates parent-report suppression of unsupported attainment claims and an admin view that exposes missing source/criteria data.

These are synthetic process-test artifacts. They do not certify curriculum coverage, learning outcomes, deployed permissions or real-school performance.

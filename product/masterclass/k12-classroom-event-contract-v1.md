# K–12 Classroom Event Contract v1

**Status:** Operational contract for implementation and simulation  
**Scope:** Kindergarten through Grade 12  
**Identity invariant:** Lesson identity, scheduled occurrence, attendance, participation and learning evidence are separate records.

## 1. Opening sequence

### Minute zero

Minute zero begins with one of two material-dependent openings:

- **Quiet reading:** students begin with the approved handout or assigned reading already available.
- **OCR-driven cold start:** the teacher or substitute starts from the day's source page/material; OCR produces a draft working representation, which remains linked to the original source and visibly correctable.

The opening is selected for the actual handout and lesson. It is not a fixed universal activity. The student-facing task must be usable immediately and must not depend on the teacher delivering an unprepared lecture first.

OCR output is a derived candidate, not verified source truth. Uncertain extraction must be visible and correctable. Never silently replace the original source with OCR text.

### Teacher preamble

The teacher's spoken preamble follows the opening when the class is ready. A target of approximately five minutes from the start may be useful for operational planning, but it is not a hard compliance rule, a fixed duration, or permission to rush a child. Preserve the actual lesson preamble's stated timing and sequence. If a preamble says two minutes, do not turn it into five.

## 2. Attendance — an aspiration, not a hard opening rule

Attendance should be captured promptly and accurately as part of normal classroom operations. The precise moment may vary with the handout, arrival pattern, activity and classroom context.

- Do not interrupt a productive quiet-reading or cold-start opening merely to satisfy a rigid minute-zero attendance action.
- Attendance capture is an operational aspiration, not a gate to instruction or student access.
- Record late arrivals, departures and corrections when they occur, with timestamps or the school's approved equivalent.
- Distinguish present, absent, late, excused and unresolved states according to the school's authorized attendance vocabulary.
- An attendance mark is not evidence of participation, task completion, learning or mastery.
- Absence or missing evidence must not be converted into a negative attainment judgement.

## 3. Lesson identity and calendar occurrence

The stable lesson/preamble identity is independent of its scheduled delivery. Each scheduled instance records, as applicable:

- lesson reference and version;
- class/group and grade;
- scheduled date, period and allocated duration;
- teacher/substitute responsible;
- actual start/end and delivery state;
- handout/source version used;
- changes, deferrals or substitutions and their reason.

Rescheduling or repeating a lesson creates or updates an occurrence record; it does not create a new skill identity or silently rewrite the source lesson.

## 4. Learning evidence lifecycle

Record distinct events for:

1. task assigned or made available;
2. student attempt or non-attempt;
3. work sample, oral response or observation captured;
4. teacher review against stated criteria;
5. feedback given;
6. next instructional action or reassessment.

Use the evidence states already specified in the teacher-guide contract: NOT OBSERVED, NOT YET ATTEMPTED, ATTEMPTED, DEVELOPING, DEMONSTRATED and REVIEW REQUIRED. A judgement of DEMONSTRATED requires teacher-reviewed evidence against explicit criteria in the recorded context.

Never infer mastery from attendance, handout access, OCR completion, time on task, video views, submission alone or a synthetic event.

## 5. Reporting controls

Parent and administrator reporting must distinguish:

- scheduled versus delivered instruction;
- attendance versus participation;
- attempts versus reviewed evidence;
- developing evidence versus demonstrated performance;
- missing evidence versus evidence of difficulty;
- current support/intervention versus judged outcome.

A report remains draft/blocked where required evidence, criteria, review or source validation is absent. Do not calculate a mastery percentage without explicit criteria, sufficient evidence coverage and a defensible aggregation rule.

## 6. Privacy and child protection

Use opaque learner references in the instructional event store. Keep direct identifiers, contact details, safeguarding records and raw sensitive evidence in the authorized protected system. Do not place real student names, photographs, personal histories or sensitive records in synthetic fixtures, public GitHub examples or general-purpose AI prompts.

## 7. Acceptance checks

A conforming implementation must demonstrate that:

- either opening can begin at minute zero without blocking the other;
- attendance can be recorded flexibly without becoming a hard minute-zero gate;
- OCR output remains traceable to its source and correctable;
- teacher preamble timing follows the actual source;
- rescheduling preserves stable lesson identity;
- absence and incomplete evidence do not create negative attainment judgements;
- a report cannot imply mastery from attendance or activity alone; and
- every reported judgement can be traced to reviewed evidence and explicit criteria.

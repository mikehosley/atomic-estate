# Atomic K–12 Teacher Walkthrough Simulation — All Years

**Status:** Simulation protocol ready for execution; grade-specific content certification depends on source gates  
**Coverage:** Kindergarten and Grades 1–12  
**Purpose:** Test whether a classroom teacher or substitute can operate the teacher guide, student interface and living progress dashboard without knowing Atomic internals.

## 1. Simulation rules

- Run the same core walkthrough in every grade, using that grade's own source-backed lesson when available.
- Do not use invented lesson content to make a blocked grade appear ready.
- Where the real preamble or student material is missing, use a clearly labelled synthetic interface fixture only to test navigation and workflow. The result is **STRUCTURAL SIMULATION ONLY**.
- Record observed results, not optimistic assumptions.
- A failure is a product defect or source blocker, not a teacher failure.
- Use synthetic learner identities and evidence. Never place real student data in GitHub or simulation logs.
- Keep teacher-facing instructions, student-facing material and protected learner records separate.

## 2. Roles

- **Teacher/substitute:** operates the guide and teaches the simulated lesson.
- **Student actors:** follow student-facing instructions and produce synthetic responses.
- **Observer:** records usability, source fidelity, timing observations, defects and recovery.
- **System operator:** prepares the correct grade, lesson, calendar instance and synthetic dashboard data.

One person may play multiple roles during a dry run, but the teacher should not be coached through the interface during the cold-start test.

## 3. Preflight checklist

- [ ] Correct grade and curriculum lane selected.
- [ ] Exact lesson preamble and source version available, or grade explicitly marked source-blocked.
- [ ] Lesson, Atom and Packet links verified where applicable.
- [ ] Calendar occurrence loaded separately from lesson identity.
- [ ] Teacher view and student projection available.
- [ ] Daily handout/readings loaded for minute-zero quiet reading or OCR cold start.
- [ ] OCR uncertainty visible and original source retained.
- [ ] Success criteria and evidence types visible where the source states them.
- [ ] Synthetic learner records and work samples loaded.
- [ ] Privacy boundary checked; no identifiable learner data present.
- [ ] Known gaps and expected failure cases listed.

## 4. Core walkthrough — execute in every grade

### Scenario A — teacher cold start

1. Give the teacher only the class/grade and scheduled lesson entry.
2. Start the simulation clock when the teacher opens the interface.
3. Observe whether the teacher can identify the correct source, status, objective, materials and next action without assistance.
4. Record navigation errors, ambiguity and unsupported assumptions.
5. Do not score the teacher against a rigid minute target. Measure elapsed time as usability evidence only.

**Pass:** teacher identifies the assigned lesson and its source/status, and can explain what is known and what remains missing.

### Scenario B — minute-zero student entry

1. Make the day's approved reading/handout available at walk-in.
2. Students begin quiet reading or the OCR-driven cold start, whichever fits the material.
3. Teacher manages arrivals and attendance during the opening period as practical.
4. Teacher delivers the preamble when the class is ready, aiming around minute five but not treating it as a deadline.
5. Observer records actual sequence and any material mismatch.

**Pass:** students have a clear independent entry task; teacher discretion is preserved; no one is held to a rigid timestamp.

### Scenario C — lesson delivery

1. Teacher follows the actual preamble's intent and sequence.
2. Teacher identifies the model/explicit teaching move and student production.
3. Students receive only approved student-facing content.
4. Teacher adapts pacing without changing lesson identity or silently rewriting objectives.
5. Observer compares delivery to the source.

**Pass:** source intent is preserved; unsupported material is not invented; teacher-only information remains private.

### Scenario D — evidence and dashboard

Use synthetic learner cases:
- learner has not attempted the task;
- learner submitted work but it has not been reviewed;
- learner demonstrates part of the stated criteria;
- learner meets the stated criteria in the recorded context;
- evidence is ambiguous or conflicting;
- prerequisite gap is observed and needs a follow-up action.

Teacher records the appropriate evidence state, evidence locator, criteria/task version, feedback and next action.

**Pass:** states are correctly distinguished; dashboard indicators link to evidence; attendance or submission alone never becomes mastery.

### Scenario E — exception handling

Test at least these cases:
- source preamble missing or marked draft;
- OCR output uncertain or incomplete;
- handout does not match the scheduled lesson;
- student arrives after the opening task begins;
- lesson is deferred or rescheduled;
- student is absent;
- a required prerequisite is not demonstrated;
- a teacher corrects a previous progress record.

**Pass:** system exposes the issue, preserves the source and audit trail, and offers only supported next actions. Rescheduling does not create a new lesson identity. Corrections supersede rather than silently erase prior evidence.

## 5. Grade-specific simulation matrix

Run the core scenarios A–E for every row. Add the listed grade-specific focus, but only assert content that the relevant verified source supports.

| Grade | Additional walkthrough focus | Content-validity status |
|---|---|---|
| Kindergarten | Entry-level routines and actual Kindergarten framework; confirm the correct source before testing lesson claims. | BLOCKED until source located; structural simulation only |
| Grade 1 | Cambridge Stage 1; verify any ELAP candidate script against Cambridge 0058 before use. | BLOCKED pending source retrieval/crosswalk |
| Grade 2 | Stage 2 progression and lesson-to-Atom evidence. | Source search required |
| Grade 3 | Stage 3 progression and lesson-to-Atom evidence. | Source search required |
| Grade 4 | Stage 4 progression and lesson-to-Atom evidence. | Source search required |
| Grade 5 | Stage 5 progression and lesson-to-Atom evidence. | Source search required |
| Grade 6 | Stage 6 coverage and primary-to-secondary transition handoff. | Source search required |
| Grade 7 | Verified secondary framework, entry assumptions and transition from Grade 6. | Source search required |
| Grade 8 | Secondary progression and evidence of increasing independence where specified. | Source search required |
| Grade 9 | Secondary progression and evidence relevant to Grade 10 readiness. | Source search required |
| Grade 10 | Separate Year 10 course, eight-unit structure, correct handout contract and 1.5-hour examination constraint. | Course export exists; lesson preambles not yet located |
| Grade 11 | Integrated senior pathway, Units 1–2 and continuity of skill evidence into Grade 12. | Source review required |
| Grade 12 | Integrated senior pathway, Units 3–4; M12 Block 2 and M13 Block 4 source checks. | Candidate preamble packets located; lesson guides pending |

## 6. Defect log schema

For every observed defect, record:
- simulation run ID (synthetic);
- grade and curriculum lane;
- scenario and step;
- expected behavior;
- observed behavior;
- source reference/version;
- defect class: SOURCE, CURRICULUM, INSTRUCTION, INTERFACE, STUDENT VIEW, EVIDENCE, CALENDAR, PRIVACY or RECOVERY;
- severity and reproducibility;
- whether the defect blocks teaching, content validity or only polish;
- proposed correction;
- owner/reviewer;
- retest result and date.

Do not convert a source gap into an interface defect or an interface defect into a curriculum claim.

## 7. Grade pass decision

Each grade receives one of these outcomes:

- **NOT RUN:** no walkthrough executed.
- **STRUCTURAL PASS:** interface and workflow pass using synthetic fixtures; source/content validity not certified.
- **CONTENT REVIEW REQUIRED:** sources exist but curriculum, rights, mapping or lesson fidelity checks remain.
- **WALKTHROUGH PASS:** real source-backed lesson passes teacher, student-view, evidence and exception scenarios.
- **BLOCKED:** a required source, permission, curriculum decision or critical interface dependency is missing.
- **RETEST REQUIRED:** a previously observed blocking defect has been corrected but not retested.

A K–12 programme-level claim requires a recorded result for every grade. Do not extrapolate one grade's pass to another.

## 8. Completion report template

For each grade report:
1. source and version actually used;
2. lesson/preamble identifier;
3. curriculum lane and crosswalk status;
4. scenarios executed and evidence;
5. defects found and severity;
6. source fidelity result;
7. student-view/privacy result;
8. dashboard/evidence result;
9. unresolved blockers;
10. outcome and reviewer.

The overall K–12 report must list all thirteen grade outcomes. No blank grade may be silently treated as passed.


## 9. Completed synthetic walkthrough findings

The first desk-based five-teacher / five-student K–12 simulation is recorded in `product/masterclass/k12-teacher-student-walkthrough-findings.md`.

It covers five teacher archetypes and five student archetypes across Kindergarten and Grades 1–12, with 65 teacher-profile/grade passes, 65 student-profile/grade passes and thirteen grade-level handoff reviews. It is explicitly a synthetic, document-based simulation: no real people or live interface were tested, and no grade was certified as content-valid. The findings file contains the grade-by-grade outcomes, twenty friction points and prioritized correction order.

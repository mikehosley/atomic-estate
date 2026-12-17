# K–12 Teacher and Student Walkthrough — Simulation Findings and Friction Register

**Run ID:** ATOMIC-K12-WALKTHROUGH-SIM-001  
**Date:** 17 December 2026  
**Branch:** `product/atomic-masterclass-draft-v1`  
**Coverage:** Kindergarten and Grades 1–12  
**Method:** Desk-based, document-and-workflow simulation against the current Atomic K–12 contour, teacher-guide register, Masterclass draft and walkthrough protocol.  
**Status:** STRUCTURAL REVIEW COMPLETED — NOT A LIVE HUMAN USABILITY TEST; NO GRADE CONTENT CERTIFIED.

## 1. Executive result

Ten synthetic user profiles were walked through the K–12 workflow: five teacher profiles and five student profiles. Each profile was considered against all thirteen grade contexts, giving 65 teacher-profile/grade passes and 65 student-profile/grade passes. A teacher-to-student handoff was examined at each grade.

This is a useful specification-level exercise. It is not evidence that a deployed interface works, that actual teachers can use it unaided, or that any grade's curriculum and lessons are complete.

**Overall finding:** the common instructional architecture is coherent enough to proceed to prototype and source-backed testing, but the system is not yet ready for a live K–12 teacher walkthrough. The largest friction is not cosmetic. It is the distance between a well-described workflow and a fully populated, executable grade-by-grade teaching environment.

### Outcome by dimension

| Dimension | Simulation finding |
|---|---|
| Common lesson structure | Consistent and reusable across grades, subject to age-appropriate presentation |
| Teacher cold start | Conceptually clear; actual navigation and source availability untested |
| Minute-zero opening | Clear: quiet reading or OCR-driven cold start, selected for the day's material |
| Student handoff | Correct separation is specified; real student screens and reading levels are not implemented/verified |
| Curriculum progression | Framework boundaries are stated; several grade lanes and transitions remain unresolved |
| Evidence/dashboard | Sound distinctions between activity and mastery; detailed operational workflow and permissions still need testing |
| Calendar | Separation from lesson identity is clear; schedule data and conflict behavior need implementation tests |
| Source integrity | Strong no-invention rule; source gaps prevent content-valid walkthroughs for most grades |
| Substitute readiness | Acceptance criteria exist; cannot yet be passed against a live product |

## 2. Synthetic walkthrough participants

These are test archetypes, not claims about actual individuals. Student profiles are adapted to the developmental context of each grade; the same archetype is not assumed to have the same age or attainment from Kindergarten to Grade 12.

### Teacher profiles

| ID | Profile | What the simulation tested |
|---|---|---|
| T1 | Kindergarten / early-literacy teacher | Can the guide support a developmentally appropriate opening, short instructions, oral language, early literacy and teacher-led transitions without importing primary-stage assumptions? |
| T2 | Cambridge primary classroom teacher | Can the teacher move through stage-specific objectives, explicit modelling, guided practice, independent work and progression without navigating internal Atom/Packet terminology? |
| T3 | Multilingual/EALD and intervention specialist | Can the teacher preserve intellectual demand while adding language scaffolds, diagnose a specific prerequisite gap and route only to verified support? |
| T4 | Secondary English teacher | Can the teacher see the grade's actual framework, text, assessment conditions, evidence criteria and progression without confusing Grade 10 with the senior course? |
| T5 | Relief/substitute teacher unfamiliar with Atomic | Can the teacher open the assigned lesson, identify what to do and what students should produce, handle missing materials and avoid inventing content? |

### Student profiles

| ID | Profile | What the simulation tested |
|---|---|---|
| S1 | Beginning reader / developing foundational literacy | Is the first action understandable, accessible and achievable without excessive teacher explanation? |
| S2 | Multilingual learner building academic English | Are instructions, vocabulary and language supports visible without reducing the intellectual purpose of the task? |
| S3 | Fluent reader with weak written organization | Can the student understand the task, plan and produce a structured response, and see useful next steps? |
| S4 | Strong oral reasoning, less secure written expression | Can the interface preserve complex thinking while supporting the written expression required by the task? |
| S5 | Independent, high-attaining learner | Is the task sufficiently clear and purposeful, with extension only where the source supports it and no artificial busywork? |

## 3. Walkthrough performed

For each of the thirteen grade contexts, the five teacher profiles were tested against the teacher workflow and the five student profiles against the student workflow. A representative handoff was checked at every grade.

The repeated path was:

1. Locate grade, curriculum lane, class and scheduled lesson.
2. Establish whether the actual preamble/source is available and approved.
3. Open the teacher guide and identify purpose, materials, sequence and known gaps.
4. Start minute zero with quiet reading or OCR-driven cold start, as appropriate to the day's approved material.
5. Deliver the source-led preamble when the class is ready; approximate timing is not treated as a compliance target.
6. Move from teacher modelling to student-facing instructions and production.
7. Collect evidence and distinguish not attempted, attempted, developing, demonstrated and review required.
8. Record feedback and next action without confusing attendance, submission or participation with mastery.
9. Handle a missing source, uncertain OCR, late arrival, absent student, schedule change or prerequisite gap.
10. Close the lesson and preserve the record for the next teacher or lesson occurrence.

### Important method limitation

The repository currently contains architecture and written protocols, not a complete deployed teacher/student application. Therefore the simulation tested whether the specified workflow is understandable and internally consistent on paper. It did not test click paths, screen-reader behavior, device responsiveness, latency, actual OCR accuracy, permissions enforcement, classroom noise, real student comprehension or teacher adoption.

No actual student data was used.

## 4. Grade-by-grade friction findings

| Grade | Walkthrough result | Principal friction / blocker |
|---|---|---|
| Kindergarten | STRUCTURAL ONLY — BLOCKED | Correct Kindergarten curriculum and actual preambles are missing. Stage 1 cannot be used as a substitute. Early-years interface requirements need explicit age-appropriate validation. |
| Grade 1 | STRUCTURAL ONLY — BLOCKED | Twelve ELAP candidate scripts are reported in an inaccessible local file. Their relationship to Cambridge Primary English 0058 Stage 1 is unproven. |
| Grade 2 | STRUCTURAL ONLY — SOURCE SEARCH REQUIRED | No grade-specific preamble corpus located. Stage 2 objectives and lesson sequence cannot be tested for content fidelity. |
| Grade 3 | STRUCTURAL ONLY — SOURCE SEARCH REQUIRED | No grade-specific preamble corpus located. Progression from Stage 2 is not evidenced at lesson level. |
| Grade 4 | STRUCTURAL ONLY — SOURCE SEARCH REQUIRED | No grade-specific preamble corpus located. Reading/writing balance and task expectations cannot be checked against actual lessons. |
| Grade 5 | STRUCTURAL ONLY — SOURCE SEARCH REQUIRED | No grade-specific preamble corpus located. Increasing independence and evidence demands cannot be verified. |
| Grade 6 | STRUCTURAL ONLY — SOURCE SEARCH REQUIRED | No grade-specific preamble corpus located. The primary-to-secondary transition has no verified two-sided handoff. |
| Grade 7 | STRUCTURAL ONLY — SOURCE SEARCH REQUIRED | Secondary framework and grade-specific preambles are not established in the register. The Grade 6 transition cannot be certified. |
| Grade 8 | STRUCTURAL ONLY — SOURCE SEARCH REQUIRED | No grade-specific preamble corpus located. Secondary progression and increasing independence remain unverified. |
| Grade 9 | STRUCTURAL ONLY — SOURCE SEARCH REQUIRED | No grade-specific preamble corpus located. Grade 10 readiness cannot be inferred from a generic contour. |
| Grade 10 | STRUCTURAL ONLY — SOURCE REVIEW REQUIRED | A consolidated course export contains teacher instructions but no lesson preamble blocks. Eight-unit course structure and 1.5-hour exam constraint are recorded; individual lesson walkthroughs remain unsupported. |
| Grade 11 | STRUCTURAL ONLY — SOURCE REVIEW REQUIRED | Senior materials exist, but the independent grade-level source set and lesson-by-lesson provenance/curriculum review are incomplete. Integrated senior continuity must be visible without erasing grade/semester context. |
| Grade 12 | STRUCTURAL ONLY — SOURCE LOCATED, GUIDE BUILD PENDING | M12 Block 2 and M13 Block 4 preamble packets are candidate sources. Individual guide entries, rights checks, curriculum mapping and source-to-guide verification remain to be completed. |

**No grade achieved WALKTHROUGH PASS.** This is the correct result for a specification-only exercise with source gaps and no live interface.

## 5. Consolidated friction-point list

Severity: **P0** = blocks honest K–12 readiness; **P1** = blocks a reliable grade walkthrough or creates material classroom risk; **P2** = significant usability risk; **P3** = polish/optimization.

| ID | Severity | Friction point | Why it matters | Required resolution / acceptance test |
|---|---|---|---|---|
| F01 | P0 | Missing grade-level source corpus | Teachers cannot deliver a faithful lesson from a contour alone. | Retrieve and register the actual preambles/books for each grade; preserve source/version/locator and rights. |
| F02 | P0 | Kindergarten framework/source ambiguity | Stage 1 is not Kindergarten; an incorrect framework would invalidate the product's entry point. | Obtain the correct Cambridge-aligned Kindergarten source and preambles; verify before authoring. |
| F03 | P0 | Grade 1 ELAP-to-Cambridge crosswalk absent | Candidate scripts may be useful but cannot be represented as Cambridge Stage 1 coverage without evidence. | Retrieve original PREAMBLES.md and manifest; map each candidate to Cambridge 0058 objectives and canonical Atom evidence; reject unsupported matches. |
| F04 | P0 | Secondary lane for Grades 7–9 not fully evidenced | A K–12 progression cannot make defensible claims across an unspecified curriculum boundary. | Identify exact framework/version and grade-level scope for each year; verify transition from Grade 6. |
| F05 | P1 | Written protocol is ahead of the actual product interface | The teacher cold-start test cannot be completed by clicking through a real product. | Build a thin vertical prototype: class/grade → calendar lesson → teacher guide → student projection → evidence capture → next action. |
| F06 | P1 | Lesson contract may overload the teacher view | Eighteen fields are useful for traceability but could overwhelm a teacher at the point of instruction. | Use progressive disclosure: show purpose, today's materials, sequence, student task and evidence first; put provenance, mappings and technical metadata in expandable detail. |
| F07 | P1 | Student-facing interface is specified but not age-validated | A single visual/instructional presentation will not work equally well for Kindergarten and Grade 12. | Define age-banded presentation rules and test comprehension with actual students in each band; retain the same underlying lesson contract. |
| F08 | P1 | Minute-zero material readiness is assumed | Quiet reading or OCR cold start fails if the handout is missing, inaccessible, too difficult or mismatched to the scheduled lesson. | Add a pre-class material-ready check, visible fallback and mismatch warning. Never generate replacement content silently. |
| F09 | P1 | OCR confidence and correction workflow are underspecified | OCR errors can alter instructions, text or student work and contaminate evidence. | Preserve original image/page, show uncertain spans, allow teacher correction, retain extraction version and never equate OCR output with validated content. |
| F10 | P1 | Success criteria may be absent from source | The dashboard cannot responsibly label work DEVELOPING or DEMONSTRATED without criteria. | If criteria are absent, show evidence as unjudged/REVIEW REQUIRED; do not invent a rubric or calculate mastery. |
| F11 | P1 | Student evidence permissions and correction workflow need executable tests | A living dashboard contains sensitive learner records and must not leak or silently overwrite them. | Test role-based access, audit history, correction/supersession, retention and authorized parent/student views in a protected environment. |
| F12 | P1 | Calendar exception behavior is not yet proven | Rescheduling, repeated lessons and missed classes can cause duplicate identities or misleading progress. | Test lesson identity separately from calendar occurrence; record delivered, deferred, repeated and cancelled states without changing the canonical lesson ID. |
| F13 | P1 | Substitute fallback when source is missing needs a firm stop | A substitute may feel pressured to improvise from an incomplete guide. | Prominent BLOCKED state, exact missing item, approved fallback only, and escalation contact/process. |
| F14 | P2 | Differentiation risks becoming generic | The same scaffold may not address a beginning reader, multilingual learner or strong oral reasoner. | Tie each scaffold to an observed task demand and learner evidence; distinguish teacher adaptation from source-derived instruction. |
| F15 | P2 | Student task navigation and submission route need simplification | Too many screens, internal labels or unclear hand-in steps interrupt learning. | Student sees one clear next action, one approved resource and one submission route at a time. |
| F16 | P2 | Teacher progress summary may hide evidence quality | A dashboard can make incomplete evidence look like a definitive mastery score. | Every indicator drills into the underlying work/observation, criteria, date and reviewer; expose evidence coverage and uncertainty. |
| F17 | P2 | K–6 to secondary vocabulary and interface transition | Students and teachers may encounter abrupt changes in terms, autonomy and workflow at Grade 7. | Keep core interaction patterns stable; introduce only the terminology and complexity supported by the receiving curriculum. |
| F18 | P2 | Grade 10 / senior course boundaries could blur in navigation | Grade 10 is a separate course; Grades 11–12 are the integrated senior EALD ATAR sequence. | Separate course selectors and assessment rules while allowing verified shared skill references. |
| F19 | P2 | Teacher timing cues could be misread as performance targets | A flexible minute-zero opening must not become a compliance metric. | Keep approximate minute-four attendance and minute-five preamble as non-scored guidance; log actual events only where useful. |
| F20 | P3 | Simulation defect log needs a compact in-product capture | Manual reporting will lose context and make retesting inconsistent. | Add a teacher/observer friction capture with grade, lesson, step, expected/observed behavior, severity and evidence reference. |

## 6. Teacher-profile findings

- **T1 — Early-literacy teacher:** The source-first rule is sound, but Kindergarten is blocked. A generic K–12 teacher template must not be mistaken for a developmentally appropriate early-years guide. The student interface needs shorter instructions, strong visual hierarchy and adult-led transition support, all validated against actual source and users.
- **T2 — Cambridge primary teacher:** The common lesson sequence is usable in principle. The main friction is absent grade-specific preambles and the risk of confusing a Skills Bank inventory with a complete lesson plan. Cambridge stage/objective crosswalks must be visible but should not dominate the live teaching screen.
- **T3 — EALD/intervention specialist:** The distinction between intellectual demand and language scaffolding is important. The friction is that the system needs evidence-linked scaffold choices, not broad labels such as “low ability” or generic simplification. A missing verified drill must be shown as missing.
- **T4 — Secondary English teacher:** Course and assessment boundaries are stated, but the teacher needs immediate visibility of the actual text, lesson, task conditions and approved criteria. Grade 10 and integrated Grades 11–12 must not be blended in the selector or assessment logic.
- **T5 — Substitute teacher:** The cold-start promise is not yet demonstrated. A substitute needs a single “teach this now” view, source status, materials, student task, evidence to collect and a safe stop/escalation path. Internal metadata must stay out of the way.

## 7. Student-profile findings

- **S1 — Beginning reader:** Quiet reading cannot be the only available form of access. The daily entry must use a source-supported accessible alternative when reading is not yet independently possible; do not invent a new activity or assume OCR makes text accessible.
- **S2 — Multilingual learner:** Instructions and vocabulary support should be close to the task. The system must preserve the intended cognitive work and avoid treating language development as lack of reasoning.
- **S3 — Fluent reader / weak organization:** The student needs a visible sequence for planning and producing a response. Any model or organizer must be source-approved or clearly marked as an authorized teacher adaptation.
- **S4 — Strong oral reasoning / weaker writing:** The evidence model should allow oral performance where the lesson's criteria permit it, but must not silently substitute oral evidence for a writing outcome.
- **S5 — Independent learner:** Extension should deepen the stated learning purpose, not add volume. If the source contains no extension, the system should not fabricate one and present it as approved content.

## 8. Cross-grade handoff failures to guard against

1. **Preamble to guide:** extraction must preserve order and wording; implementation notes must be distinguishable.
2. **Guide to student screen:** teacher-only notes, answer keys and private records must never leak.
3. **Calendar to lesson:** date/time changes must not create new lesson or Atom identities.
4. **Student work to dashboard:** a submission is an attempt, not demonstrated mastery.
5. **Dashboard to next lesson:** progression must use verified prerequisite evidence and source-supported routes.
6. **OCR to instruction:** uncertain extraction must be corrected or held for review before it becomes authoritative.
7. **One grade to another:** no grade inherits another grade's content-validity pass.
8. **Teacher to substitute:** unresolved source gaps must be visible; the substitute must not be invited to fill them with invented content.

## 9. Recommended correction order

### First — remove blockers to honest content testing
1. Resolve Kindergarten framework and source.
2. Retrieve and crosswalk Grade 1 candidate preambles.
3. Identify and retrieve Grades 2–9 grade-specific sources and secondary framework.
4. Retrieve Grade 10 lesson preambles from the canonical course materials.
5. Process Grade 11 and Grade 12 candidate packets when their turn in the K→12 sequence arrives, preserving provenance and rights checks.

### Second — build the smallest executable teacher/student slice
6. Implement one complete lesson path with separate teacher and student views.
7. Implement calendar occurrence separate from lesson identity.
8. Implement minute-zero material readiness and OCR review.
9. Implement evidence capture and drill-down to protected source evidence.
10. Implement explicit BLOCKED and REVIEW REQUIRED behavior.

### Third — repeat the walkthrough with real users
11. Recruit actual teachers representing early years, primary, EALD/intervention, secondary and substitute practice.
12. Recruit age-appropriate students across grade bands, with consent and safeguarding controls.
13. Observe without coaching; record completion, errors, requests for help, comprehension and recovery.
14. Retest every corrected friction point and retain the grade-by-grade outcome.

## 10. Readiness decision

**Ready for:** source retrieval, architecture refinement, low-fidelity prototype work and further synthetic structural tests.

**Not ready for:** claiming a successful teacher usability test, claiming a K–12 content-complete product, or certifying any grade as walkthrough-passed.

The next meaningful milestone is not another broad architecture document. It is one source-backed, executable vertical slice with a real teacher view, a student view and a protected evidence workflow. Then run the same test against each grade in sequence.

## 11. Run accounting

- Teacher archetypes: 5
- Student archetypes: 5
- Grade contexts: 13 (Kindergarten + Grades 1–12)
- Teacher-profile/grade passes: 65
- Student-profile/grade passes: 65
- Grade-level teacher/student handoff reviews: 13
- Real human participants: 0
- Live deployed interface tested: No
- Real learner records used: 0
- Grades certified as content-valid: 0
- Consolidated friction points logged: 20

**Interpretation:** this is a completed desk-based simulation report, not a completed human-subject usability study.


## Scope clarification — superseded as the primary requested test

This document is a desk-based usability/workflow simulation only. It is not the requested business-process and longitudinal learning-progression test. The primary test specification is now `product/masterclass/k12-business-process-learning-progression-test.md`, which defines five synthetic teachers, five synthetic learners, 65 learner-grade records, school lifecycle events, parent reporting, administrative reporting and data-quality acceptance tests. Do not treat the earlier 20 usability friction points as the business-process friction register.

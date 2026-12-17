# Atomic Masterclass Draft v1 — Book-Led Instruction and Dual Interfaces

**Status:** Working architectural and instructional draft; source integration incomplete  
**Date:** 17 December 2026  
**Repository:** `mikehosley/atomic-estate`  
**Branch:** `product/atomic-masterclass-draft-v1`

## 1. Governing decision

This masterclass is built from the existing AFIS academic course content, the existing Grade 10 and integrated Grades 11–12 books, and the matured Atomic Skills Bank. It is not a generic curriculum template and it must not replace the books with newly generated curriculum content.

The books and verified course materials are the instructional source. The Atomic Estate provides atomic decomposition, identity, progression, traceability, assembly, validation and delivery interfaces.

**Content authority order**
1. Current canonical AFIS book/manuscript and its approved lesson bodies.
2. Existing course plans, published preambles, assessment/task packages, student handouts and teacher-guide material that are verified against the canonical book.
3. Matured Skills Bank and existing canonical Atoms/Packets for prerequisite, remediation, reinforcement and extension.
4. Exact curriculum framework descriptors and scope-of-work requirements as crosswalk/assessment constraints.
5. New drafting only to expose a genuine, evidenced gap; label it as a proposal and do not silently insert it into a book.

Where the current canonical source is not accessible or its state is uncertain, retain the gap. Do not substitute a blueprint, prior AI draft, external textbook, or generic lesson.

## 2. Course architecture

### 2.1 Foundation layer: K–9

Use the existing Atomic Estate K–9 source layer and matured Skills Bank as the foundation and remediation substrate. This is not a new parallel K–9 course authored for this draft.

The interface must be able to:
- diagnose a prerequisite skill using evidence from student work;
- route to an existing, verified skill drill or handout;
- distinguish remediation, reinforcement and forward progression;
- return the student to the relevant book lesson when the prerequisite is secure.

Do not infer that a skill is operational merely because a drill is specified or stored. Preserve the estate's status vocabulary: specified, drafted, integrated, routed, operational, tested and verified.

### 2.2 Grade 10: crossover year, separate course

Grade 10 remains its own Year 10 English course under the Western Australian Curriculum as adopted/adapted by SCSA. It is not the EALD ATAR course and must not inherit senior themes, studied texts, task weightings or assessment formats.

The existing Grade 10 book/course is organized around the eight-unit year:
- Semester 1: Units 1–4.
- Semester 2: Units 5–8.

The held Grade 10 course export identifies the SCSA Year 10 sample outline and the complete “Adopting voices” exemplar as framework sources, while distinguishing them from AFIS's own book and teaching decisions. The course export also preserves lesson plans, taught/planned status and explicit gaps. Use those distinctions rather than treating every outline slot as a finished lesson.

Grade 10 is the articulation point into the senior pathway. It must prepare students for the next level of academic reading, interpretation, evidence use, argument, writing and independent assessment while remaining faithful to its own Year 10 curriculum and book.

**Assessment constraint:** Grade 10 examination timeframe is 1.5 hours, as specified in the SCSA/WATESOL scope of work supplied for this project. Treat this as a fixed external requirement. Do not infer exam content, marks, weighting or question structure from duration alone.

Semester 2 production boundary recorded in the source ledger: Unit 5 is reported delivered/verified/placed; Units 6–8 were assigned to another production lane. This draft must not duplicate or overwrite that commissioned work. Reconcile against the current canonical book before proposing any changes.

### 2.3 Grades 11–12: one integrated senior course

Grades 11 and 12 form one continuous EALD ATAR course, not two independent courses or two separate skills inventories.

The existing four-unit sequence is:
- Unit 1 — Ways of Life (Grade 11, Semester 1)
- Unit 2 — Making Choices (Grade 11, Semester 2)
- Unit 3 — Cultural Community (Grade 12, Semester 1)
- Unit 4 — Language & Empowerment (Grade 12, Semester 2)

The unit sequence is a continuous progression. Preserve the grade and semester as provenance and delivery context, but evaluate skill coverage, prerequisites, development and mastery across the whole four-unit senior course.

The held senior manuscript includes a course-wide teaching model, outline-first writing, explicit modelling, evidence-led analysis, differentiated language scaffolding, and supplemental student resources. These are existing course assets to reconcile with the canonical senior books, not permission to replace missing book content with this draft.

**Assessment constraint:** Grades 11–12 examination timeframe is 3 hours, as specified in the SCSA/WATESOL scope of work supplied for this project. Treat this as a fixed external requirement for the integrated senior course. The exact task format and assessment criteria must come from the approved task/exam sources, not be inferred from the duration.

## 3. Atomic instructional model

Keep the current canonical Atom ID as the sole identity for each reusable knowledge/skill unit. Keep the existing Packet contract. A book lesson, curriculum descriptor, student task, assessment item, handout, teacher note or content asset is not a new Atom identity.

Each book lesson is decomposed only as far as the instructional source supports. Candidate atomic components include:
- learning intent / objective;
- knowledge or skill being taught;
- prerequisite Atom(s);
- source text, media or content asset;
- explicit teaching/model;
- guided noticing or analysis;
- worked construction;
- independent student performance;
- success criteria / assessment evidence;
- remediation, reinforcement and extension route;
- progression relationship to later lessons or units.

These are instructional roles in the assembly. They do not authorize a second identity or duplicate metadata envelope.

### 3.1 Evidence and mapping rules

For each book lesson and its atomic components:
- retain the exact book, unit, lesson, page/section and version locator;
- reference existing Atom IDs only where the same instructional performance is supported by evidence;
- distinguish exact instructional alignment, prerequisite support, related context and no defensible match;
- permit multiple Atom relationships where the lesson genuinely integrates multiple skills;
- keep curriculum code crosswalks separate from Atom identity;
- record source and rights/provenance;
- preserve uncertainty and unresolved mappings visibly.

A missing anchor is a metadata/mapping defect until instructional content is examined. It is not automatically a missing skill. Conversely, a similar title or shared vocabulary is not proof of an instructional match.

### 3.2 Progression and crossover test

The curriculum audit must answer:
1. What does the Grade 10 book explicitly teach and assess?
2. Which existing foundation skills does it rely on?
3. Which capabilities are consolidated by the end of Grade 10?
4. Which capabilities recur and deepen across the integrated senior Units 1–4?
5. What changes in independence, complexity, transfer and assessment conditions are explicitly required by the books and approved scope?
6. Which apparent gaps are true instructional gaps, duplicated coverage, alternate content implementations, sequencing differences or merely unresolved metadata?

Do not manufacture a proficiency ladder or a linear sequence where the book evidence does not establish one.

## 4. Teacher-facing interface

The teacher interface is a plain-language adapter over the canonical substrate. Teachers should not need to understand Atom IDs, Packet schemas, registry syntax or internal coupler fields.

### 4.1 Teacher entry points

**A. Open the existing book**
- Select Grade 10 or the integrated senior course.
- Select semester/unit/lesson.
- See the actual approved lesson, its objective, materials, sequence and assessment connections.
- See source/version status and whether the lesson is ready for delivery.

**B. Start from classroom material**
- Supply a page, image, text, worksheet or existing resource.
- OCR extracts text while preserving the original source.
- Teacher can correct uncertain extraction.
- System identifies possible links to the existing book and Skills Bank.
- Any proposed link remains provisional until evidence is reviewed.
- Assemble a lesson package using the same canonical substrate.

**C. Start from a learning need**
- Teacher describes the observed student need in ordinary language.
- System searches existing Atoms, book lessons and verified drills.
- It recommends the closest supported lesson or intervention and explains the evidence.
- If no supported match exists, it says so rather than inventing a lesson.

### 4.2 Teacher lesson view

The teacher sees:
- lesson purpose and intended student outcome;
- the exact book lesson and source material;
- a practical opening/preamble;
- timed lesson sequence, with timing adjustable by the teacher;
- explicit modelling and prompts;
- student handout/workbook pages;
- differentiation and prerequisite supports;
- likely misconceptions and observable evidence;
- assessment/task alignment and success criteria;
- homework/pre-work, if the book specifies it;
- source attribution and rights notes;
- status: ready, review required, or blocked, with a plain-language reason.

Teacher-only notes must remain separate from student-facing material. The teacher can substitute texts, examples or activities only with a clear statement of whether the learning intent, prerequisite demand or assessment validity changes.

### 4.3 Substitute-teacher cold-start test

An unfamiliar substitute teacher must be able to:
1. Open the assigned book lesson.
2. Understand the objective and the class-ready opening.
3. Use the supplied handout and lesson sequence.
4. identify what to model, what students do and what evidence to collect.
5. See what is missing without inventing content.
6. Deliver the lesson without knowing the internal architecture or requiring onboarding.

OCR-first intake is an alternate emergency route where the planned material is a source page or handout. A usable initial package target of approximately five minutes is a performance target to measure, not a guaranteed service level.

## 5. Student-facing interface

The student interface exposes the actual book lesson and student-ready materials, not the repository or teacher guide.

A student lesson should present, in the order supported by the book:
1. a clear title and purpose;
2. a hook or opening prompt where specified;
3. the source text/media or exact reading locator;
4. vocabulary and language support required for the task;
5. short, explicit instructions;
6. examples or worked models that are approved for student use;
7. guided practice;
8. independent production or response;
9. success criteria and self-check;
10. exit response / submission instruction;
11. attribution where external material is used.

The existing Grade 10 eight-zone handout contract (H, A, B, C, D1, E, D2, F) must be preserved where it governs that book's handouts. Do not generalize it to senior materials unless the senior book's own specification requires it.

The student must not see internal file paths, Atom IDs, Packet metadata, teacher-only notes, answer keys that are not authorized for release, private assessment records or other students' evidence.

### 5.1 Student progression and support

When student work indicates a prerequisite gap:
- identify the observed issue, not a broad label about the student;
- route only to an existing, verified Skills Bank drill or book support;
- give the student a clear next action;
- return the student to the original learning objective;
- do not lower intellectual demand merely because language production needs scaffolding.

Oral reasoning and written accuracy may diverge. Preserve the complexity of the idea while supporting vocabulary, sentence construction, evidence use and organization.

## 6. Assessment and evidence

Assessment design is taken from the existing books and approved SCSA/WATESOL scope. The masterclass must not invent task weightings, marks, formats or rubric criteria.

The platform must distinguish:
- formative practice;
- diagnostic evidence;
- summative assessment;
- teacher observation;
- student self-assessment;
- voice/coaching evidence, if separately authorized.

A lesson delivered, handout opened or video viewed is not proof of mastery. A mastery claim requires an assessment attempt or other defined performance evidence linked to the relevant Atom(s), task/rubric version and context.

Assessment timing requirements:
- Grade 10: 1.5-hour examination timeframe.
- Integrated Grades 11–12: 3-hour examination timeframe.

These are scope requirements, not a basis for assuming a doubled content volume or difficulty.

## 7. Book-to-interface assembly contract

Every published lesson package is assembled from the canonical book and its approved related assets.

| Output | Source of truth | Teacher view | Student view |
|---|---|---|---|
| Lesson intent | Existing book lesson / verified objective | Full teaching intent | Student-friendly purpose |
| Source content | Book and cited source asset | Context, rights, teaching notes | Approved reading/viewing content |
| Instruction | Book lesson body | Modelling, prompts, timing | Clear steps and examples |
| Practice | Book/workbook/approved handout | Differentiation and observation | Guided and independent tasks |
| Skills support | Matured Skills Bank and existing Atoms | Diagnosis and routing rationale | Targeted drill/support |
| Assessment | Approved task/exam/rubric | Criteria, evidence collection | Instructions and criteria allowed for release |
| Provenance | Repository/source record | Full traceability | Concise attribution |

Student and teacher outputs are two projections of the same approved lesson assembly. They must not drift into separate or contradictory instructional content.

## 8. Production and validation gates

A lesson is not “ready” because text has been generated. Validate:
- book/source version and exact lesson locator;
- completeness against the canonical lesson;
- Atom identity and Packet integrity;
- curriculum crosswalk evidence and status;
- prerequisite/progression consistency;
- teacher/student output consistency;
- student-facing privacy and release boundaries;
- source attribution and rights;
- approved assessment format and scope;
- accessibility and language clarity;
- review and publication approval.

Use the repository's established assurance states. Never report a component as integrated, operational, tested or verified without the corresponding evidence.

## 9. Known source corpus and evidence boundaries

The following project sources are available in the current working Library/repository context and are suitable for source-led reconciliation:

- **Grade 10 full-course export:** “Grade 10 everything for Gemini v2 (markdown).md” — a large consolidated course export containing the full-year course framework, SCSA Year 10 sample outline, “Adopting voices” exemplar, lesson plans, assessment notes and explicit GAP/DONE/PLANNED distinctions. It is a working backup/synthesis, not itself an AFIS-issued syllabus.
- **Grade 10 Semester 2 review:** “AFIS_Grade10_Units5-8_Review_Log_v0.3_2026-11-26.md” — records the later source re-cut, production ownership and open conflicts. It explicitly prohibits rebuilding Units 5–8 in parallel under the then-current lane map.
- **Grade 10 Units 5–8 blueprint pack:** comparison-only and non-canonical; use only as a record of proposals and known constraints, not as the authority for lesson titles, order or assessment.
- **Integrated Grades 11–12 manuscript:** “AFIS_Grades_11-12_Gap_Fill_Manuscript_v0.1.md” — a working gap-fill manuscript with four-unit progression, teaching model, assessment notes, writing routine and student supplementals. It is not the complete canonical senior book and contains items marked unverified.
- **Skills Bank audit:** “AFIS_02_Skills_Bank_Audit_Initial_Findings.md” — partial audit of skill definitions, drills, lesson routing and unresolved decisions. It does not certify end-to-end operational status.
- **Atomic Estate repository:** canonical Atom/Packet model, source registries, occurrence inventories, curriculum crosswalk infrastructure and teacher-adoption/production architecture.

**Critical access limitation:** the five principal Google Docs identified for the corpus are Grade 10 Semester 1, Grade 10 Semester 2, Grades 11–12 Semester 1, Grades 11–12 Semester 2, and the Skills Bank. Direct access to those live Google Docs has not been established in this pass. The accessible Library exports and repository records are evidence, but they must not be represented as a complete read of all five canonical documents. The live book content must be read and reconciled before the atomic lesson inventory can be called complete.

## 10. Next evidence-led build sequence

1. Resolve and read the current canonical versions of the five principal book/course documents.
2. Establish a lesson-level manifest: book, course, semester, unit, lesson, exact source locator, current production state and content hash/version where available.
3. Reconcile every lesson body with its student handout/workbook and teacher-guide/preamble counterpart.
4. Decompose lesson content into instructional atoms while reusing existing canonical Atom IDs.
5. Crosswalk the full Grade 10 book separately from the integrated Grades 11–12 book; use K–9 Skills Bank content for evidenced prerequisites/remediation.
6. Run the Grade 10 crossover audit against the complete senior progression.
7. Build the teacher and student projections from the same validated lesson assembly.
8. Report genuine instructional gaps separately from missing metadata, missing source files, incomplete production and unverified mappings.
9. Publish only after independent readback and validation.

## 11. Non-negotiable guardrails

- The books are the content; the estate is the structure and delivery system.
- No generic curriculum filler.
- No invented lesson, text, quotation, assessment or rubric.
- No duplicate Atom identity or parallel Skill Node model.
- Grade 10 remains separate from the integrated Grades 11–12 EALD ATAR course.
- Grades 11–12 are one senior progression.
- Grade 10 and senior exam durations remain the prescribed 1.5-hour and 3-hour requirements.
- Preserve existing ownership and production-lane boundaries.
- Keep teacher-only and student-facing content separate.
- Do not claim full integration while the canonical Google Docs have not been read and reconciled.

---

**Draft conclusion:** The masterclass is a book-led instructional product over the existing Atomic Estate. Its quality will be measured by faithful delivery of the existing academic content, reliable atomic traceability, usable teacher and student interfaces, and honest evidence of what is complete and what remains unresolved.


## 10. Supplemental source layer

The repository's `supplemental/` layer is the active source pool for every useful project component that is not itself an approved lesson but can contribute to making lessons. This includes blueprints, teaching methods, preambles, handout and workbook patterns, Skills Bank support, assessment guidance, curriculum crosswalks, OCR/source extracts, research, examples, quality reviews, usability findings, production notes and collaborator handoffs.

A component does not need to be a finished lesson to be retained or used. If it has instructional or production value but needs repair, preserve it in Supplemental, label its status and defect, and use only the parts supported by evidence. Do not discard useful material merely because it is incomplete.

The placement boundary is:
- approved lesson content remains in its canonical course/book location;
- non-lesson lesson-building material is filed in Supplemental;
- canonical Atoms and Packets keep their existing identities and contracts;
- Supplemental components reference existing Atom IDs only when the instructional evidence supports the relationship;
- third-party material retains source, attribution, rights and access boundaries.

Lesson assembly may draw from the approved course book, existing Atoms/Packets and relevant Supplemental components. It must record material contributions, preserve teacher/student release boundaries, and distinguish approved content from draft, research, proposal and unverified source material. Supplemental presence alone does not authorize publication or student distribution.

See [Supplemental Layer README](../../supplemental/README.md) for the placement contract and intake families. The README defines the layer; it does not claim that all source families have already been ingested, mapped, tested or verified.

## 12. Product-scope correction and governing K–6 rule (17 December 2026)

This section supersedes any conflicting product-scope language elsewhere in this draft.

**Atomic K–12 is an independent product. It is not an AFIS product, school deliverable, or school-specific curriculum.** AFIS-labelled exports or manuscripts mentioned in earlier working notes are unreviewed source candidates only. Their labels, school-specific constraints, branding, assessment rules and administrative assumptions do not govern Atomic K–12. Reuse only material that is independently verified as relevant, rights-cleared, and consistent with the Atomic product.

**Cambridge Primary English 0058 is the governing curriculum framework for the entire K–6 primary sequence.** Do not route K–6 production through SCSA as its governing curriculum. SCSA/WACE material belongs to its separately defined secondary crosswalk or source context and must not silently override Cambridge K–6.

The existing Cambridge K–6 Atomic Skills Bank is the foundation and structural framework. Its canonical Atoms, Packets, mappings and verified source records are to be reused. The production task is to assemble grade-level student books, teacher guides and the Masterclass on top of that foundation—not to recreate the foundation or introduce duplicate identities.

For every grade, distinguish:
- existing verified foundation assets;
- grade-level sequence and instructional assembly still to be built;
- student-facing book content;
- teacher-facing guide and delivery instructions;
- interface projections;
- actual validation evidence and remaining defects.

A coverage map or completed Atom bank is not, by itself, a completed student book or teacher guide. Conversely, the existence of those production tasks is not grounds to reopen or rebuild the verified skill foundation.

**Build order:** work one grade at a time, beginning with the earliest grade, and commit each grade's source-backed production record to this branch. Advance only when the current grade's evidence and defects are recorded. Do not merge to the default branch without explicit authorization.

## 13. Teacher guides first — K–12 preamble-led production (17 December 2026)

This section supersedes the earlier book-first production sequence in Sections 10 and 12.

**Teacher guides are the first K–12 deliverable.** Build them grade by grade from Kindergarten through Grade 12, using the existing lesson preambles as the source. Student books follow; do not make completion of a student book a prerequisite for teacher-guide production.

The preamble is the instructional source. Extract and arrange what it actually states: learner-facing purpose, instructional move, teacher opening sequence, modelling, prerequisite/retrieval, named standards/objectives, named skills, texts and rights, student production, and any gate or explicit gap. Preserve source wording where the extraction contract requires it. Do not invent missing teaching steps, timing, texts, objectives, examples, assessments or production evidence.

The guide should be teacher-usable without exposing internal Atomic IDs or repository machinery. Keep a traceable teacher-side record and a separate student-facing projection. Link existing Atoms/Packets only when supported by source evidence; never create duplicate identities.

**Build order is strict:** Kindergarten, Grade 1, Grade 2, Grade 3, Grade 4, Grade 5, Grade 6, Grade 7, Grade 8, Grade 9, Grade 10, Grade 11, Grade 12. Complete and verify each grade's available preamble-derived guide entries before advancing. If the grade's preambles are unavailable or not eligible for the independent Atomic product, mark the grade BLOCKED and report the exact missing source. Do not jump to a later grade for convenience.

See [Atomic K–12 Teacher Guides](../teacher-guides/README.md) for the grade register and source evidence. The register is a status ledger, not a claim that all thirteen guides are complete.


## 14. Living teacher guide, calendar and learner-progress record

The teacher guide is a **living classroom workspace and student-progress dashboard**, not simply a static set of lesson plans. It combines three distinct layers without collapsing their identities:

- **Preamble / instructional layer:** the lesson's stable instructional anchor. It supplies the intent, objectives where stated, teaching sequence, resources, prerequisite gates and expected student production.
- **Calendar / scheduling layer:** the scheduled occurrence of that lesson for a particular class or group. It supplies the date, period, start time, allocated duration, term/week and assessment-window context. Rescheduling changes the occurrence, never the lesson's instructional identity.
- **Progress / evidence layer:** dated records of what each student attempted and demonstrated, linked to the lesson and existing canonical Atom/Packet references where supported.

The teacher dashboard should provide both a class overview and an individual learner view. It should show planned/delivered/deferred lessons, attempts, evidence status, strengths, misconceptions, prerequisite gaps, feedback, interventions, reassessment and the next teaching action. Every summary must be traceable to the underlying evidence.

### 14.1 Evidence states

Use explicit states rather than an ungrounded percentage or a simplistic completed/not-completed flag:

- **NOT OBSERVED** — no evidence collected.
- **NOT YET ATTEMPTED** — student has not attempted the relevant task.
- **ATTEMPTED** — work/performance exists but has not been judged.
- **DEVELOPING** — partial or inconsistent performance against stated criteria.
- **DEMONSTRATED** — teacher-reviewed performance meets the stated criteria in the recorded context.
- **REVIEW REQUIRED** — evidence is ambiguous, conflicting, incomplete or awaiting review.

Attendance, lesson delivery, handout access, video views and task submission alone do not establish mastery. If the source does not define an observable outcome or success criterion, the dashboard reports an evidence-design gap rather than inventing a score. Multiple evidence events can accumulate over time; intervention and reassessment add evidence without rewriting the original lesson.

### 14.2 Progress-event contract

Reuse existing lesson, Atom and Packet identities. Do not create a second skill identity or duplicate metadata model. A progress event may record:
- protected learner reference, class/group and teacher context;
- stable lesson reference and calendar occurrence;
- relevant existing Atom/Packet reference(s), only where evidence supports the link;
- evidence type and protected evidence locator;
- task/rubric/success-criteria version;
- observed result, evidence state and teacher feedback;
- next action, intervention or reassessment;
- event timestamp, reviewer and review status;
- correction/supersession reference if amended.

Keep teacher observation, student self-assessment and scored assessment distinguishable. Maintain an auditable history; do not silently overwrite earlier evidence or judgments.

### 14.3 Privacy boundary

The GitHub product repository contains schemas, interface specifications, synthetic fixtures and non-identifying examples only. It must never contain identifiable student records, grades, private work samples or sensitive learner notes. Actual progress data belongs in a secured operational data store with role-based access, retention and correction controls, and applicable consent/safeguarding processes. Teachers see only authorized classes; students see only their own released work and feedback. Parent/guardian access, if applicable, is separately authorized.

### 14.4 Teacher workflow

For each scheduled class, the teacher opens the lesson guide, sees the preamble-derived plan and calendar context, records what was actually taught, then attaches or records evidence against the relevant learning intent/skill. The dashboard updates only from recorded evidence and clearly identifies missing, stale or unreviewed evidence. It recommends next actions as decision support; it does not autonomously diagnose students or assign unsupported grades.

The product contract is therefore: **preamble defines the lesson; calendar schedules the lesson; classroom evidence updates the learner record.** These layers can be joined in the teacher interface but remain separately traceable and independently correctable.



## 15. Standard class opening: OCR task, attendance and preamble

The standard opening sequence for each class is:

- **T+0 minutes:** students begin the prepared, source-backed OCR assessment/task as they enter.
- **T+4 minutes:** the teacher records attendance while students continue the task.
- **T+5 minutes:** the teacher delivers the lesson preamble. This five-minute settling allowance accounts for stragglers without delaying the instructional anchor unnecessarily.
- **Then:** proceed through the preamble-derived lesson sequence and record the actual delivery.

The OCR task is a prepared opening activity and intake route; OCR extraction does not validate answers or prove learning. Use only assessment material appropriate to the class and supported by the approved course/lesson sources. Do not invent diagnostic questions, scoring rules or success criteria to fill a source gap.

The five-minute offset is relative to the calendar's scheduled class start. It does not mean the preamble itself lasts five minutes. If a preamble or binding school rule requires a different opening, surface the conflict for teacher review rather than silently overriding either source.

The teacher dashboard records separate events for class start, OCR task issue/attempt, attendance (including late arrivals), preamble delivery and lesson commencement. Attendance remains administrative participation data, not evidence of mastery; completion of the OCR task is an attempt, not proof of mastery. Late arrivals should be recorded accurately and given access to the preamble/instructions they missed.



## 16. Flexible daily opening — handout-led, not a hard timetable rule

This section supersedes any earlier wording that reads as a mandatory T+0/T+4/T+5 protocol.

A daily handout is provided at walk-in/arrival time. Students begin it as they arrive. Handout content and workload vary from day to day, so the teacher manages the opening responsively.

The aspiration is to take attendance during the opening work period (often around minute four) and deliver the preamble around minute five, allowing the class to settle and accounting for stragglers. These are approximate planning cues only—not hard deadlines, mandatory sequence gates, teacher performance measures or student compliance rules.

The teacher adjusts timing to the handout, arrivals, class needs and lesson requirements. Do not hold a ready class just to meet a timestamp. Do not label a session deficient because attendance or the preamble happened earlier or later. Record actual attendance and actual lesson timing where useful; do not calculate a punctuality score from the four-/five-minute aspiration.

The daily handout is the walk-in task; OCR is a method for capturing/processing its content when useful. The preamble remains the instructional anchor and is delivered when the teacher judges the class is ready. Calendar time provides context, not a rigid script for the first five minutes.


## 17. Minute-zero cold start: quiet reading or OCR-driven

At minute zero, the class begins with **quiet reading or an OCR-driven cold start**. The day's reading/handout is available at walk-in time so students can start independently as they arrive.

The teacher selects the appropriate mode for that day's material; both are not required. The cold start should be low-friction and require minimal initial explanation. It uses approved source material and may use OCR to capture or process the material; OCR does not validate answers or establish mastery.

Attendance is taken during this opening work period when practical. The teacher aims to deliver the preamble around minute five, with timing adjusted to arrivals, handout demands and classroom conditions. These are flexible operating cues, not hard rules or performance targets.


## 18. K–12 contour and teacher walkthrough

The common Kindergarten–Grade 12 contour, lesson contract, progression dimensions, transition gates and grade-by-grade source controls are specified in `product/teacher-guides/atomic-k12-contours.md`.

The teacher walkthrough simulation protocol is specified in `product/masterclass/teacher-walkthrough-simulation.md`. It must be run for every grade. A structural simulation using synthetic fixtures is not a content-validity pass. Grade-level outcomes remain separate; no grade inherits another grade's pass.

The minute-zero opening is common across the sequence: quiet reading or an OCR-driven cold start, selected for the day's material. Attendance and the preamble follow flexibly; approximate timing is not a compliance target.


## 19. Business process and longitudinal learning progression test

The primary test for generating parent-reporting and administrative-reporting data is specified in `product/masterclass/k12-business-process-learning-progression-test.md`. It supersedes the earlier navigation-focused simulation as the main test objective. It defines five synthetic teachers, five synthetic learners followed through all thirteen grades, the full school lifecycle, event/data requirements, parent and administrative report products, acceptance tests and a business-process friction register.

# K–12 Masterclass Sweep 1 — Scope, Baseline and Audit Protocol

**Opened:** 17 December 2026  
**Repository baseline:** `main` at `d619d00954de5addf8edc0610900aad26902ebf9`  
**Status:** ACTIVE — baseline established; full pedagogical audit not yet complete  
**Purpose:** Inspect and strengthen the existing K–12 English-learning estate using only Atomic Estate's own knowledge base and matured Skills Bank. This is a quality sweep, not a greenfield build.

## 1. Governing instruction

Audit Kindergarten through Grade/Year 12 as one continuous learning progression. Do not limit the sweep to any one existing band or collection. The only admissible evidence and instructional content are those already held in Atomic Estate's own knowledge base and matured Skills Bank.

Preserve the existing Atom and Packet architecture, canonical identities, source material, crosswalks, registries and schemas. Reuse existing assets. Do not create a parallel skill identity, duplicate metadata model, or new architecture merely to make the audit easier.

A curriculum code being represented is not, by itself, proof that a learner can master the underlying skill. Structural coverage, instructional sufficiency, developmental progression, assessment evidence and teacher usability must be evaluated separately.

## 2. Scope

The sweep covers:

- Kindergarten / Foundation, including the transition into Year 1.
- Years 1–6: early literacy through upper-primary literacy and language.
- Years 7–9: lower-secondary transition and increasing disciplinary, analytical and compositional demands.
- Years 10–12: senior English, advanced composition, interpretation, rhetoric, examination and post-school readiness.
- Existing K–12 knowledge-base and Skills Bank assets, including mature Atoms, Packets, blocks, containers, sequences, lesson/course assemblies, supplemental material, assessments and teacher-guide assets where present.
- Framework mappings and source references only where they are already represented inside the estate. These are internal records to inspect, not invitations to fetch or import outside material.

**Corpus boundary:** No web research, external curriculum downloads, external standards comparison, new third-party source acquisition or externally generated instructional content during this sweep. Do not fill a perceived gap from outside the estate. If the internal corpus does not contain enough evidence, mark the item VERIFY and identify the exact internal record or evidence needed.

## 3. Audit dimensions

Every grade band and strand is examined against the same dimensions:

1. **Coverage:** Required knowledge and performance outcomes are represented, with exact framework references where applicable.
2. **Prerequisite integrity:** Each skill has the necessary prior learning; dependencies are explicit and correctly ordered.
3. **Vertical progression:** Complexity, independence, transfer and cognitive demand rise coherently across adjacent grades.
4. **Instructional sufficiency:** Content teaches the skill, models it, gives guided practice, anticipates errors and supports independent transfer.
5. **Language foundations:** Oral language, phonological awareness, phonics, decoding, fluency, vocabulary, morphology, syntax, spelling and handwriting/written transcription are appropriately sequenced.
6. **Reading and literature:** Comprehension, fluency, text structures, inference, evidence, interpretation, genre, literary response and critical reading develop progressively.
7. **Writing and composition:** Sentence construction, paragraphing, cohesion, purpose, audience, genre, drafting, revision, editing, argument, research and source use develop progressively.
8. **Speaking and listening:** Interaction, listening comprehension, discussion, presentation, oral language and rhetorical control are taught and assessed.
9. **Assessment and mastery:** Outcomes are observable; assessment distinguishes exposure, practice, completion and demonstrated mastery; diagnostics support remediation.
10. **Teacher usability:** A teacher can understand the lesson intent, teach it, identify misconceptions, differentiate and judge whether students have learned.
11. **Inclusion and transfer:** Examples, scaffolds and pathways support multilingual learners and varied starting points without lowering the intended standard; skills transfer to authentic contexts.
12. **Internal integrity:** Atom references, packets, source provenance, curriculum mappings, sequence references and supplemental materials are consistent and resolve correctly.

## 4. Finding classifications

Each finding must be assigned exactly one primary status:

- **CONFIRMED DEFICIENCY** — evidence demonstrates a missing, incorrect or materially inadequate learning component.
- **THIN / UNDERDEVELOPED** — an asset exists but lacks the depth, modeling, practice, feedback or assessment needed for its stated purpose.
- **INCONSISTENT** — conflicting versions, grade expectations, mappings, tags or teacher/student materials exist.
- **VERIFY** — evidence is insufficient or a source/framework edition is unavailable; do not infer.
- **SATISFACTORY** — the evidence reviewed meets the sweep standard.

Each finding records: grade(s), strand/skill, relevant existing IDs and paths, evidence, learner/teacher consequence, severity, proposed minimal repair, validation method and disposition. No finding is created solely because a desired new artifact does not exist.

## 5. Evidence rules

- Inspect the repository's current canonical records and their linked source/lesson/container assets before proposing changes.
- Use only the estate's own knowledge base and matured Skills Bank as evidence and content. Existing internalized framework maps may be read as part of the corpus; do not consult external framework sources or web resources to supplement them.
- Recompute structural counts from actual files; do not copy declared totals without verification.
- Keep **framework coverage**, **Atom presence**, **lesson instruction**, **assessment evidence**, and **teacher-guide support** as distinct evidence layers.
- Do not equate nearest-objective references, supplemental carriage, partial mapping or out-of-span records with direct coverage.
- Do not treat a code-to-Atom match as semantic proof that the instruction is sufficient.
- Preserve existing IDs. Repairs should be additive or versioned and should not silently replace source records.
- If source/framework evidence is unavailable, classify VERIFY and name the exact missing evidence.
- Do not ingest or reproduce copyrighted source expression in the course of this sweep.

## 6. Repository baseline already visible (not yet a full sweep)

The following are starting observations from current `main`, not final judgments about pedagogical quality:

### Existing substantial assets

- Repository tree contains 7,612 paths at the baseline commit.
- `canonical/atoms/` contains 642 paths; `canonical/scsa_g10_12/` contains 5,354 paths; `canonical/scsa_y1_9/` contains 516 paths.
- Source-native Atom families exist for Year 1 through Year 9, with additional senior and examination collections.
- Cambridge Primary English 0058 has a 581-objective framework base and a rebuilt coverage map. The map declares 458 covered-verified and 123 carried-supplemental; these classes must remain distinct.
- The WA load-bearing spine contains 273 codes across Years 1–10. The spine README declares 31/30/29/29/26/25/26/25/25/27 codes by year.
- Senior Grade 10–12 lesson occurrences and extensive canonical lesson records are present.
- Existing schemas cover lesson occurrences, assessment events, objective outcome observations, voice coaching, delivery assets, localization and other integration surfaces.

### Known or declared audit targets requiring fresh verification

1. **Kindergarten / Foundation alignment:** README declares 42 Stage-K records covering 43 WA Kindergarten focus points; the spine README separately says Cambridge stage K has no K-year Atom content and WA pre-primary/WA0 is absent. Determine the exact framework and stage distinctions; do not collapse Kindergarten, Cambridge Stage K and WA0 into one label.
2. **Years 1–9 instructional progression:** A WA progression document groups codes into family ladders but explicitly does not claim step-2b confirmation against scope-and-sequence text. Verify the actual learning progression, not only the ladder structure.
3. **Years 7–10 crosswalk:** The existing A11/T-S1 crosswalk reports 103 out-of-span rows awaiting a verified Lower Secondary base. Verify current source availability and status; do not treat these as mapped coverage.
4. **Years 11–12 mapping:** README states that senior framework lists exist but mapping senior stock to those lists remains a named gap. Reconcile this with the current canonical senior lesson and Atom estate.
5. **Senior occurrence anchors:** The latest production-readiness record declares 4,771 senior occurrences, of which 340 resolve to SCSA code anchors and 4,431 remain NOT-YET-SUPPORTED. This is a traceability hold, not proof that the underlying lessons are absent.
6. **Year 10 containers and senior course assets:** Repository records have differing descriptions of the state and count of Year 10 containers. Reconcile manifests, actual files and production-readiness statements before classifying.
7. **Assessment and teacher guides:** Schemas and course/lesson records do not alone prove that grade-level assessments, marking criteria, remediation paths and teacher-facing delivery guidance are complete. Inspect actual artifacts.
8. **Source and identity exceptions:** Existing production-readiness record identifies two Year 10 same-ID conflicts and 30 missing IELTS provenance references. Preserve these as integrity exceptions; resolve only through governed evidence.

## 7. Execution sequence

The audit proceeds from the earliest foundations upward, then checks backward and forward across grade transitions:

- **Pass A — Kindergarten–Year 2:** oral language, phonological awareness, phonics, decoding, fluency, handwriting/transcription, vocabulary, sentence foundations, early comprehension and composition.
- **Pass B — Years 3–4:** automaticity, morphology, spelling, sentence control, paragraph construction, comprehension, text knowledge and independent writing.
- **Pass C — Years 5–6:** complex syntax, vocabulary depth, reading stamina, evidence-based response, genre control, research and transition readiness.
- **Pass D — Years 7–9:** disciplinary reading/writing, analytical and interpretive work, argument, rhetoric, synthesis, source evaluation and secondary-school progression.
- **Pass E — Years 10–12:** advanced composition, literary/non-literary analysis, critical reading, examination performance, research integrity, oral communication and post-school transfer.
- **Pass F — Vertical seam audit:** test every adjacent-grade transition K→1 through 11→12; identify missing prerequisites, repetition without progression, abrupt demand jumps and unassessed skills.
- **Pass G — Teacher/assessment audit:** test representative complete learning sequences from student objective through lesson, practice, assessment, feedback, remediation and teacher guide.

Each pass produces an evidence-backed ledger. Repairs are prioritized by learner impact and dependency: foundational failures first, then progression breaks, then thin instructional assets, then editorial consistency. Re-run affected validations after each repair batch.

## 8. Acceptance standard

The sweep is complete only when:

- Every grade K–12 has been examined across all applicable strands and audit dimensions.
- Every known framework objective/code is classified using explicit evidence and honest coverage semantics.
- Every grade transition has been checked for prerequisite and progression integrity using only internal corpus evidence.
- All material findings have a severity, owner/action, repair or accepted rationale, and validation result.
- Representative lessons can be followed end-to-end by a teacher and assessed against observable mastery.
- Structural validators pass and no known integrity exception is silently hidden.
- Remaining VERIFY items and accepted limitations are listed openly.

A successful structural CI run is necessary but is not a pedagogical masterclass certification.

## 9. First operational deliverable

Build a K–12 audit ledger from the actual repository populations, using existing IDs and source paths. Begin with the earliest internally represented band and proceed in order. The ledger must distinguish existing verified assets from declared-but-unverified claims and genuine deficiencies. Do not mass-edit instructional content before the evidence pass is complete. No missing grade, strand or skill may be populated from outside the knowledge base during this sweep.

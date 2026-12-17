# Cambridge + SCSA English Masterclass — Atomic Estate V2

Status: architecture specification; objective-level curriculum imports and crosswalks remain pending authoritative source ingestion and human verification.

## 1. Purpose

Build one English Masterclass that can deliver a coherent, rigorous programme against two independently maintained standards systems:

1. Cambridge International English (the exact qualification/syllabus profile must be selected).
2. School Curriculum and Standards Authority (SCSA), Western Australia (the year-level or senior-secondary course profile must be selected).

The two frameworks are **combined for course design, instruction and reporting, but never merged into one synthetic standards list**. Every standard remains individually identifiable, quoted or paraphrased only as permitted, versioned, and traceable to its source. The Masterclass exposes a dual-framework view and two separately auditable coverage ledgers.

## 2. Profile selection — do not guess

The current teaching context is secondary Grades 10–12. Cambridge Primary English 0058 is therefore not the default profile for this Masterclass. It may be used only as a separately declared foundational bridge where the learner's demonstrated literacy requires it.

Cambridge profile candidates to be explicitly selected:
- Cambridge IGCSE First Language English 0500.
- Cambridge IGCSE English as a Second Language 0510 (confirm the exact examination route and syllabus version before import).
- Cambridge International AS & A Level English Language 9093.

These are distinct qualifications, not interchangeable strands. Do not combine their assessment objectives or claim a student is meeting all three merely because a shared skill appears in each.

SCSA profile candidates:
- Year 10: Western Australian Curriculum: English, mandated P–10 curriculum version applicable to the cohort.
- Year 11–12: select the actual course separately: English ATAR, English General, English Foundation, English as an Additional Language or Dialect (EAL/D), Literature, or another applicable course. Do not merge course-specific outcomes into a fictional universal SCSA Year 11–12 English syllabus.

The Masterclass configuration must record the chosen Cambridge syllabus code/version and the chosen SCSA year/course/version. If not selected, the profile stays `UNCONFIGURED`; ingestion may catalogue source material but must not publish a claimed combined alignment.

## 3. Atomic Estate entities

- **Substrate:** immutable original syllabus, curriculum document, assessment specification, support document or teaching resource.
- **Anchor:** page/section/table/paragraph locator into a specific substrate snapshot, with source and text hashes.
- **Standard:** one separately itemized Cambridge or SCSA objective, content description, achievement standard, assessment objective, criterion or grade descriptor. Stored as `std_...` and validated by `curriculum_standard.schema.json`.
- **Atom:** one reusable instructional knowledge/skill/practice/assessment component. It is not duplicated to satisfy two frameworks.
- **Edge:** typed, directed relationship linking atom to standard and linking standards across frameworks where justified.
- **Masterclass profile:** a versioned configuration selecting the exact Cambridge and SCSA profiles, cohort, course level, and reporting rules.
- **Coverage record:** a versioned, reviewable claim about how an atom addresses a particular standard.

## 4. Standards itemization — separate ledgers

### Cambridge ledger

For the selected Cambridge syllabus, import each official item as its own standard record, preserving the official hierarchy and identifiers. At minimum, capture the applicable categories from that syllabus:
- qualification, syllabus code, examination series/version and component;
- assessment objectives and their exact identifiers;
- subject content / knowledge requirements;
- skills and learning outcomes, where the syllabus specifies them;
- assessment components, task types and weighting where relevant;
- mark-scheme criteria, bands or descriptors where licensed and appropriate;
- command words and assessment terminology where officially defined.

Do not assume that every Cambridge syllabus uses the same categories or code pattern. The source document determines the hierarchy. Keep the original code and parent-child relationship; never invent codes to fill gaps.

### SCSA ledger

For the selected SCSA profile, import every applicable item individually, retaining its official type and hierarchy:
- year-level description;
- strand and sub-strand;
- content description / curriculum content;
- achievement standard and its aspects;
- senior-secondary unit and course outcomes/content;
- assessment type, task requirements and assessment criteria;
- grade descriptions / performance descriptors;
- course-specific glossary or command terminology where it is part of the authoritative source.

Year 10 P–10 content and Year 11–12 course syllabuses are different curriculum structures. Preserve this difference rather than forcing them into one common hierarchy. For Years 11–12, ATAR, General, Foundation, EAL/D and Literature remain separate SCSA profiles.

### Cross-framework combined view

The Masterclass dashboard may group related standards into shared teaching domains (for example: reading comprehension, language analysis, writing craft, oral communication, text response, grammar, vocabulary, spelling/word structure and research/media literacy). These are **presentation groupings only**. The original standard records and official codes remain intact.

Each domain displays:
1. every Cambridge standard, one row per standard;
2. every SCSA standard, one row per standard;
3. linked candidate instructional atoms;
4. evidence anchors and source edition;
5. mapping strength and rationale;
6. reviewer and review date;
7. gaps, conflicts and non-equivalent requirements.

No collapsed “Cambridge/SCSA standard” record is permitted. A crosswalk is a relationship between two individually preserved records, not a replacement for them.

## 5. Typed mapping and coverage

Add or use typed edges for:
- `addresses_standard`: atom → standard;
- `maps_to`: Cambridge standard ↔ SCSA standard, only when a defensible correspondence exists;
- `prerequisite_for`: instructional dependency;
- `assessed_by`: standard → assessment component/evidence, where the entity model supports it.

A mapping record must state:
- mapping status: `machine_candidate`, `teacher_reviewed`, `verified`, `partial`, `not_equivalent`, or `unmapped`;
- coverage: `full`, `substantial`, `partial`, or `contextual`;
- rationale and evidence anchors;
- source versions on both sides;
- reviewer, decision ID and timestamp.

Machine similarity is a discovery aid, never proof of equivalence. A standard may map to several atoms; an atom may address multiple standards. One framework may demand more depth, a different genre, a specific assessment mode or a distinct level of independence. Preserve those differences in the coverage record.

## 6. Masterclass instructional architecture

The teacher remains the lesson architect. The Masterclass assembles candidate instructional components; it does not auto-prescribe a fixed lesson sequence.

For each unit or lesson, the teacher can inspect:
- Cambridge objectives in scope;
- SCSA objectives in scope;
- the combined domain and explicit differences;
- selected atoms, examples, models, practice and assessment evidence;
- foundational prerequisites and learner-specific gaps;
- the evidence/provenance behind each selected component.

The unit/lesson manifest records the exact standard IDs and versions addressed. Reporting is generated separately for Cambridge and SCSA, with a combined overview that does not conceal missing coverage.

## 7. Foundational literacy and phonics bridge

The secondary Masterclass must not presume every learner has secure decoding, spelling, phonological awareness or sentence-level control. Foundational instruction is available as a diagnostic, opt-in pathway and as targeted intervention—not as an age-inappropriate replacement for secondary curriculum.

Phonics and literacy atoms can include phoneme awareness, grapheme knowledge, phoneme–grapheme correspondences, syllable patterns, blending, segmenting, decoding, encoding, spelling generalisations, morphology, vocabulary, fluency, pronunciation and sentence construction. Preserve language variety, IPA where applicable, examples, exceptions, minimal pairs, learner error patterns and source anchors.

Foundational atoms may support a secondary standard indirectly. Do not falsely claim that a phonics drill itself satisfies a senior analytical-writing or text-interpretation standard. Record prerequisite/support relationships separately from direct standards coverage.

## 8. OCR-first source ingestion

For scanned or image-based curriculum sources:
1. preserve and hash the original source;
2. render page images as derived artifacts;
3. detect native text and compare it with OCR;
4. OCR with engine/version/language/configuration recorded;
5. retain layout regions, reading order, tables, footnotes, captions and diagram labels;
6. store confidence and alternative readings;
7. anchor every extracted standard to the source page and region;
8. route uncertain codes, tables, handwriting, mathematical/phonetic symbols and low-confidence text to human review;
9. verify every imported standard against the source before setting status to `verified`.

OCR output is derived evidence, never a replacement for the source. A single OCR confidence threshold is insufficient; calibrate by language, document class and region type.

## 9. Acceptance gates

The Masterclass is not ready for publication until all gates pass:
1. **Profile integrity:** exact Cambridge and SCSA syllabus/course versions are declared.
2. **Itemization:** all in-scope official standards are individually represented, with no invented or collapsed codes.
3. **Provenance:** every standard resolves to source substrate and anchor; source and extracted-text hashes validate.
4. **Crosswalk integrity:** every cross-framework mapping has a rationale, evidence and human review state; non-equivalence is representable.
5. **Coverage:** both framework ledgers report covered, partial, unmapped and out-of-scope standards separately.
6. **Instructional reconstruction:** a teacher can reconstruct the unit from selected atoms and manifests.
7. **OCR quality:** sampled transcription, reading order, table structure and code accuracy meet documented thresholds.
8. **Distribution:** one atom can appear in multiple framework views without duplication.

## 10. Source and rights policy

Import from official Cambridge International and SCSA publications only after recording source edition, URL, access date and rights status. Public availability does not automatically grant republication rights. Preserve official wording only to the extent permitted; where full text cannot be stored, retain permitted metadata, codes, concise summaries, and source references. Unadjudicated materials remain in Purgatory.

## 11. First implementation sequence

1. Add the curriculum-standard schema and validator coverage.
2. Add explicit Cambridge and SCSA Masterclass profile records.
3. Acquire and rights-adjudicate the exact official syllabus sources selected by the user.
4. OCR/parse those sources and produce separate Cambridge and SCSA standard ledgers.
5. Validate every item and anchor.
6. Build the teacher-reviewed crosswalk and coverage matrix.
7. Test one real Grade 10 unit and one senior course unit before scaling.

No objective-level Cambridge/SCSA standards have been fabricated in this specification. The actual itemized standards register begins only after exact profiles and source editions are confirmed.

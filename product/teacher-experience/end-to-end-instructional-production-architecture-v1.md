# End-to-End Instructional Production Architecture v1

**Status:** Proposed integration contract  
**Date:** 17 December 2026  
**Applies to:** Atomic Estate 2.0 substrate, lesson assembly, OCR-first intake and future teacher-facing product  
**Related decisions:** ADR-AE2-001; Teacher Adoption Experience Product Charter v1; K–12 Masterclass Sweep 1

## 1. Purpose

Tie the instructional substrate and the teacher's working experience into one production system without collapsing their responsibilities.

The teacher-facing product is the accessible front door. The existing Atom and Packet estate is the instructional engine. OCR/source intake is one way into that engine; curriculum-led lesson creation is another. Both routes must converge on the same canonical instructional structures and quality controls.

This is an integration contract and sequencing guide. It does not authorize a dashboard build, a new identity model, or a pause in current substrate engineering.

## 2. System invariant

**One canonical instructional substrate; multiple ways to enter it; multiple interchangeable ways to teach through it; one coherent teacher experience.**

The system must preserve these distinctions:

- Source material is not a skill identity.
- OCR extraction is not verified source truth.
- An Atom is not a lesson occurrence.
- A Packet is not a second Atom identity.
- A curriculum descriptor is not an Atom ID.
- A content asset is not a learning objective.
- A generated lesson is not proof of student mastery.
- A teacher adaptation is not canonical until it passes the applicable review and governance rules.

Retain the existing Atomic Skills Bank Atom ID as the sole canonical identity for reusable knowledge/skill units. Retain the existing Packet contract. Do not introduce a parallel Skill Node, skill ID, or duplicate metadata envelope.

## 3. End-to-end architecture

### Layer A — Teacher entry and intent

Provide two primary entry routes:

1. **Material-first:** teacher supplies a page, image, document, textbook extract, worksheet or existing lesson.
2. **Intent-first:** teacher describes or selects the learning goal in ordinary instructional language.

A substitute teacher should be able to start with material already available. Do not force a curriculum-form wizard or knowledge of Atomic Estate terminology before delivering value.

### Layer B — Source intake and OCR

For material-first intake:

1. Capture the source and retain its original form.
2. Record source identity, edition/context where available, page or locator, rights/provenance and source hash where technically available.
3. Extract text with OCR.
4. Preserve the extracted text as a derived representation linked to the original source.
5. Surface uncertain, incomplete or low-confidence extraction for correction.
6. Keep the original and corrected extraction distinguishable.

OCR output is a candidate representation, not an authority. It must never silently overwrite the source or become an approved instructional fact without appropriate review.

The current operating workflow establishes a practical first-value target: source intake, OCR and generation should produce a usable initial package of handouts and a teacher opening/preamble in approximately five minutes. Treat five minutes as a measured performance target, not a guaranteed service level. Measure extraction correction burden and instructional distortion as well as elapsed time.

### Layer C — Canonical instructional resolution

Both entry routes resolve through the existing substrate:

- existing Atom IDs identify reusable knowledge and skill units;
- existing Packet records govern source verification, dependencies, sequence, priority and review where applicable;
- curriculum crosswalks connect Atom IDs to exact framework/version/grade descriptors with evidence and status;
- prerequisite and progression relationships are resolved through existing canonical relationships and registries;
- source/substrate records preserve provenance and coverage.

Lesson occurrences and pedagogical assemblies reference one or more existing Atom IDs. They do not become new skill identities merely because a lesson, grade, content choice or delivery context is different.

Where evidence is insufficient, the system records an explicit unresolved or provisional state. It does not infer a mapping from a title, lesson number or superficial wording match.

### Layer D — Content and pedagogical assembly

Assemble a usable teaching package from the stable instructional intent and selected content implementations.

A package may include:

- teacher-facing opening/preamble;
- lesson sequence and timing;
- teacher guidance and modeling;
- student handouts and source extracts;
- activities, examples and local/cultural contexts;
- practice and differentiation;
- assessment prompts, success criteria and rubric references;
- homework or pre-work where appropriate;
- source and curriculum traceability.

The preamble is a practical teaching opening, not an internal metadata dump. Handouts are student-ready artifacts, not merely intermediate files.

### Layer E — Teacher agency and delivery

Content interchangeability is a feature. The teacher may choose or substitute suitable texts, examples, cases, activities, contexts and media.

The platform must preserve the learning intent and disclose when a substitution changes prerequisite demand, reading level, assessment validity, cultural context or another material instructional condition. It must not falsely label materially different implementations as equivalent.

The teacher sees meaningful choices and plain-language explanations. Internal Atom IDs, Packet schemas, registry syntax and coupler structures remain behind the interface during ordinary use.

The product should be self-explanatory enough for an unfamiliar teacher to start, review, adapt, save and retrieve a lesson without human onboarding. This is a launch acceptance requirement, not a reason to build the interface before the substrate is ready.

### Layer F — Review, validation and publication

Before a package is treated as ready for delivery, validate the applicable dimensions:

- source provenance and rights status;
- OCR confidence/correction state;
- Atom and Packet identity/reference integrity;
- curriculum mapping status and evidence;
- prerequisite and progression compatibility;
- lesson/handout/preamble coherence;
- assessment alignment with intended learning;
- substitution impact and disclosure;
- lifecycle, review and publication state.

Generated outputs remain proposals until deterministic validation and required human review have passed. Published material follows the existing correction/supersession and provenance rules; it is not silently mutated.

### Layer G — Evidence and governed improvement

Capture useful feedback and evidence as separately governed records:

- teacher edits and substitutions;
- teacher review decisions;
- lesson use and delivery context;
- assessment attempts and outcomes;
- observed extraction defects;
- content quality and reuse signals.

A lesson delivered, a video viewed or an engagement signal is not evidence of mastery by itself. Performance evidence must reference the relevant Atom(s), task/rubric version and pedagogical context.

Successful adaptations may be reviewed and promoted for reuse. They do not automatically become canonical merely because a teacher or model generated them.

## 4. Two routes, one convergence point

| Route | Intake | Shared engine | Teacher-visible result |
|---|---|---|---|
| Material-first / substitute | Source capture → OCR → correction | Atom/Packet resolution → mapping/progression → assembly → validation | Preamble + handouts + usable lesson package |
| Intent-first | Learning goal + class context | Atom/Packet resolution → mapping/progression → assembly → validation | Recommended lesson + selectable content + usable package |

The routes may have different intake steps, but they must not create separate lesson identities, skill models, validation systems or content repositories.

## 5. Senior mapping is a substrate dependency, not a separate product

The Grades 11–12 mapping deficit is a concrete example of why the layers must connect.

The current audit reports 4,396 senior lesson occurrences without anchor IDs. The occurrence statements and lesson addresses survive, but the missing declared source catalogues and absent senior WA spine evidence prevent automatic claims of complete mapping.

The repair sequence is therefore:

1. Inventory the actual mature Skills Bank Atoms and their evidence.
2. Inspect surviving senior occurrence statements and all available source references.
3. Map only where the instructional evidence supports the relationship.
4. Preserve many-to-many relationships where supported by the existing model.
5. Distinguish verified, provisional, unmapped and unsupported cases.
6. Resolve curriculum-code anchors against the correct curriculum spine and Atom anchors against the Atom registry.
7. Keep content assets and variants independent from the stable learning intent.
8. Report coverage and unresolved cases honestly.

Do not invent senior standards, reconstruct missing catalogues from titles, force one parent Atom per lesson, or treat swappable content as a mapping defect. The K–12 sweep and senior mapping repair strengthen the same canonical resolution layer used by OCR-generated and manually created lessons.

## 6. Teacher experience is an adapter over the substrate

The future dashboard is not a second instructional engine. It is a teacher-oriented adapter over the same canonical services, records and validation rules.

It should expose only the decisions the teacher needs:

- where to start;
- what the system understood from supplied material;
- what students are expected to learn;
- which lesson/content choices are available;
- what the teacher should review;
- what is ready to use;
- what needs attention;
- how to save, reopen, adapt and reuse the package.

The system should progressively disclose complexity only when it helps a teacher make a decision. It should not make internal architecture a prerequisite for lesson creation.

## 7. Cross-layer acceptance tests

A complete vertical slice is not required in the current substrate phase. These tests define what the architecture must eventually support.

### Material-first / substitute-teacher test

An unfamiliar substitute teacher supplies a source page. The system extracts and exposes the text for correction, assembles a suitable opening/preamble and student handout, explains any uncertainties, and presents a usable lesson package. The teacher can review, adapt, save and reopen it without coaching.

Measure:
- time to first usable package, with approximately five minutes as the target;
- OCR correction burden and material extraction errors;
- source traceability;
- handout and preamble usability;
- teacher completion without assistance.

### Intent-first teacher test

An unfamiliar teacher states a learning goal, selects class context and receives an aligned lesson with understandable content choices. The teacher can change an implementation while preserving or explicitly reviewing instructional intent.

### Instructional integrity test

For both routes, independently verify:
- stable Atom identity and correct Packet references;
- exact and evidenced curriculum mappings where claimed;
- visible unresolved mappings where evidence is absent;
- prerequisite/progression compatibility;
- assessment alignment;
- source and rights traceability;
- safe substitution behavior;
- no unreviewed AI output promoted to canonical status.

### Cold-substrate test

A teacher-facing client must be able to consume the substrate through documented interfaces without prior knowledge of repository layout, file naming, internal identifiers or the history of how the lesson was constructed. Internal references remain available for audit, but the teacher's workflow does not depend on them.

## 8. Engineering order

The work should proceed in this order, without turning the sequence into a blocker chain:

1. **Repair and stabilize the substrate:** canonical Atom/Packet integrity, registries, typed anchors, provenance, validation and senior mapping.
2. **Standardize assembly contracts:** lesson occurrence → Atom/curriculum references → content implementations → preamble/handouts/assessment outputs.
3. **Make the substrate consumable:** define stable, documented read/write boundaries and teacher-language projections over existing canonical records. Do not create a second identity model.
4. **Preserve the OCR-first route:** ensure source capture, OCR derivation, correction, generation and output provenance can pass through the same assembly and validation path.
5. **Plan the teacher interaction model:** map the first-use flows and decisions while substrate work continues; defer dashboard implementation until the substrate contracts are ready.
6. **Build and test a narrow vertical slice:** include source → OCR → generated package → teacher review/adaptation → save → reopen.
7. **Expand based on observed teacher behavior and validated instructional outcomes.**

## 9. Explicit non-goals and guardrails

This contract does not authorize:

- replacing the Atom/Packet model;
- adding a parallel Skill Node or skill identity;
- forcing all lesson occurrences to have a single parent Atom;
- reducing content interchangeability;
- treating OCR output as verified source truth;
- treating AI generation as validation;
- fabricating missing senior curriculum mappings;
- starting a broad dashboard build before substrate readiness;
- delaying substrate repair for interface design;
- promoting teacher edits or performance signals to canonical knowledge without governance.

## 10. Governing statement

**Atomic Estate must feel simple to enter and powerful to teach with because the complexity is carried by a coherent, evidence-backed substrate. Teachers may enter through source material or learning intent, use interchangeable content, receive ready-to-use preambles and handouts, and adapt lessons without learning the internal architecture. Both routes converge on the same canonical Atom/Packet system, curriculum relationships, provenance and validation.**

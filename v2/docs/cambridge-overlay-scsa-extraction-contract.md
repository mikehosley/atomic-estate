# Cambridge Overlay and SCSA Extraction Contract

**Status:** implementation contract / first-pass decision record  
**Branch:** `v2/cambridge-overlay-scsa-extraction`  
**Authority model:** Cambridge International and SCSA remain independent authorities.  
**Change policy:** additive; existing canonical records and source substrates are not rewritten.

## 1. Purpose

This contract operationalises the Cambridge overlay and the extraction of relevant instructional and standards evidence into the SCSA-facing Masterclass. It resolves a gap in the earlier `cambridge-scsa-masterclass.md`: the earlier document correctly required exact profiles but left the already-established Cambridge Primary English 0058 inventory and the SCSA Grades 10–12 canonical estate disconnected from an executable overlay rule.

The overlay is not a merger of curricula. It is a controlled relationship layer over separately preserved authority records.

## 2. Authority and profile configuration

### 2.1 Cambridge profile

Declare Cambridge Primary English 0058 as a **foundational/progression overlay profile**, not as the default secondary qualification for Grades 10–12.

The latest public README and rebuilt objective map report:
- 627 Cambridge K–6 instructional atom records in 13 families (README, 16 December 2026);
- 581 official Cambridge 0058 objectives (Stage 1–6 counts: 90, 99, 102, 106, 92 and 92);
- 458 objectives with covered-verified status;
- 123 objectives with carried-supplemental status;
- 0 objectives reported as covered-partial and 0 reported as not covered in the rebuilt map.

The earlier 358 / 96 / 18 / 109 position is a superseded 15 December snapshot. The A3 verification pass covered the original 180-atom baseline; it is not the total current bank population.

**Reconciliation finding:** the rebuilt coverage-map metadata describes 587 canonical records standing after its Round Two integration, while the current README reports 627 K–6 records. The 40-record difference is unresolved in the inspected artifacts. The objective map accounts for all 581 objective codes, but its record denominator must be reconciled against the 627-record README before the coverage result is accepted as a complete current-bank audit. Do not silently choose one denominator.

The 458 and 123 classes are distinct: supplemental carriage is not primary verified coverage. The 581 objective universe is not the same denominator as the atom population. Every future report must identify its source snapshot, date, profile version, denominator and verification method.

Cambridge IGCSE 0500, 0510 and AS/A Level 9093 remain separate optional profiles. They must not be silently inferred from Primary 0058 or mixed into its ledger.

### 2.2 SCSA profiles

The inspected public estate exposes distinct SCSA layers:
- a 273-code Years 1–12 spine (the A11 crosswalk rows are Years 1–10; the latest README reports the spine at 273/273 verified);
- 714 senior SCSA items across seven Years 11–12 courses, held as separate course lists;
- a 326-record atom catalogue and 254/256 container-register population in the 15 December enrichment register (counts and definitions must be kept distinct);
- the earlier SCSA enrichment register states that `canonical/scsa_g10_12/` was a freeze-marker-only location and that G10–12 placement was still a deliberate, separately governed operation. Recheck the live tree before asserting that placement has since occurred.

The 273-code spine is not the 714-item senior-course list. Each Years 11–12 course remains a separate profile (ATAR, General, Foundation, EAL/D, Literature, or other actual course). Do not create a universal senior English profile or infer that a verified spine means the senior lists have been mapped to the senior instructional stock; the latest README identifies that mapping as a GAP.

### 2.3 Profile state

Each run must carry an explicit profile manifest with:
- authority and framework ID;
- exact profile/syllabus/course code;
- source edition/version and effective date where available;
- source substrate IDs and SHA-256 hashes;
- import snapshot ID;
- rights disposition;
- extraction and parser versions;
- profile state: `UNCONFIGURED`, `INGESTED_UNVERIFIED`, `VERIFIED`, or `SUPERSEDED`.

A profile that is not configured or whose rights disposition is unresolved may be inventoried, but cannot be used to publish an alignment claim.

### 2.4 Directional governance transition

The existing canonical configuration `canonical/schemas/master-schema-controller-config.json` records a 15 December 2026 owner ruling in which SCSA is described as the proof/quarry estate and its lessons are applied to Cambridge. The current 17 December 2026 work instruction explicitly requests Cambridge overlay logic and extraction to SCSA.

For this workstream, the current instruction is treated as a newer, scoped directional decision: Cambridge 0058 evidence and instructional records may be extracted, classified and proposed for SCSA-facing alignment. This does not silently rewrite the 15 December configuration or imply that every Cambridge record maps to SCSA. The earlier ruling remains preserved as historical governance evidence; any estate-wide change to the master authority configuration requires a separately versioned decision.

Oxford remains an independent standards/objective authority in the Masterclass and is not folded into either Cambridge or SCSA.

## 3. Overlay semantics

The overlay has three distinct relationship classes:

1. **Direct standards correspondence** — a defensible relationship between separately identified Cambridge and SCSA standards. This requires item-level evidence and human adjudication.
2. **Foundational prerequisite/support** — Cambridge foundational knowledge or skill supports access to an SCSA outcome but does not itself satisfy that outcome.
3. **Progression/crossover checkpoint** — a deliberate comparison point used to inspect expected progression (including the Grade 6 and Grade 10 checkpoints already identified in the programme design). A checkpoint is not a new authority standard and must not be presented as one.

The system must never infer equivalence from shared keywords, family labels, grade numbers, or a common teaching domain.

### 3.1 Directedness

Relationships are directional and typed. The graph must preserve which framework is the source and which is the target for each claim. A mapping in one direction does not imply a reverse mapping.

Where the programme explicitly asks for a SCSA-origin crossover into a Cambridge checkpoint, record that direction as its own relationship. Where a Cambridge foundational item is used to support an SCSA secondary objective, record it as prerequisite/support, not as satisfaction. Do not generate reciprocal edges automatically.

### 3.2 Mapping state and strength

Every proposed relationship must carry:
- `relationship_kind`: `direct_correspondence`, `foundational_support`, `progression_checkpoint`, `contrast`, or `not_equivalent`;
- `mapping_status`: `machine_candidate`, `teacher_reviewed`, `verified`, `partial`, `unmapped`, or `disputed`;
- `coverage_strength`: `full`, `substantial`, `partial`, or `contextual` (not applicable to `not_equivalent`);
- rationale describing the actual shared and non-shared demands;
- source and target standard IDs and versions;
- source anchors on both sides;
- reviewer, decision ID and review timestamp for any human-adjudicated state.

Machine similarity may nominate candidates only. It cannot set `verified`, and it cannot establish equivalence.

## 4. Extraction architecture

### Stage A — immutable source acquisition

1. Acquire the official source document or authorised source export.
2. Record canonical URL or repository/library reference, access date, edition/version, jurisdiction, authority, rights evidence and source hash.
3. Preserve the original bytes as an immutable substrate snapshot.
4. Never overwrite a source when a later edition arrives; create a new substrate and explicitly supersede the prior profile/version.

### Stage B — OCR and structural extraction

Use native text extraction where reliable, but always preserve page and structural coordinates. For scans or image-first documents:
1. render source pages to derived page images;
2. retain original page images and their hashes;
3. run OCR with engine, engine version, language pack, configuration and timestamp recorded;
4. retain word/line/block coordinates, reading order, table structure, footnotes, headers, captions and diagram labels;
5. record confidence at token/region level and alternate readings where available;
6. compare native extraction and OCR where both exist;
7. route uncertain objective codes, tables, multi-column layouts, phonetic symbols and low-confidence regions to review.

A PDF text extractor is not an OCR substitute. A page-level text dump without region/reading-order metadata is insufficient for a standards import.

### Stage C — objective segmentation

Extract each official item as an independent candidate standard:
- preserve exact external code and parent/child hierarchy;
- preserve official item type (objective, content description, achievement standard, assessment criterion, descriptor, etc.);
- retain source edition and exact anchor(s);
- preserve permitted source wording; where rights do not permit full text, store code, permitted metadata, concise summary and source reference;
- never invent missing codes or reconstruct omitted text as if official.

A candidate becomes `verified` only after a human check against the source substrate and anchor. OCR confidence alone cannot verify it.

### Stage D — canonical identity and deduplication

- Assign a stable Atomic Estate `standard_id` to each separately identified standard record.
- Retain the authority's external code unchanged.
- Deduplicate only when authority, profile, version and external code establish identity.
- Similar wording across different versions remains separate unless an explicit version-identity decision is recorded.
- Never deduplicate Cambridge and SCSA standards into one record.
- Keep native canonical atom IDs and native SCSA IDs intact; use explicit crosswalk records rather than renumbering either estate.

### Stage E — SCSA extraction and overlay

For each SCSA source, independently extract and verify:
- Year 10 strand/sub-strand and content descriptions;
- achievement-standard aspects;
- senior-secondary course, unit, outcomes/content;
- assessment types, task requirements and criteria;
- grade/performance descriptors and course-specific terminology.

Preserve the distinction between Year 10 P–10 curriculum and Years 11–12 course syllabuses.

Then build a candidate overlay matrix. Each row must be one relationship between two independent records, or one support relationship between an instructional/foundational record and an SCSA standard. The row must include evidence anchors, mapping rationale, differences, and adjudication state.

No Cambridge-to-SCSA or SCSA-to-Cambridge relationship is publishable as verified until both endpoint standards are independently verified and a reviewer has adjudicated the relationship.

## 5. Foundational literacy and phonics handling

Foundational phonics, decoding, encoding, spelling, morphology, vocabulary, fluency, pronunciation and sentence-construction material is a separate instructional layer.

For each foundational item:
- retain its own source, identity, content and evidence;
- tag the specific literacy mechanism (e.g. phoneme awareness, grapheme correspondence, blending, segmenting, decoding, encoding, morphology, orthographic pattern, fluency);
- record prerequisite/support relationships to secondary atoms or standards;
- distinguish direct teaching target from prerequisite support;
- preserve language variety, IPA, examples, exceptions and minimal-pair context where present.

A phonics atom may be essential to a learner's ability to access an SCSA task. It does not thereby satisfy the SCSA task's analytical, interpretive, compositional or assessment standard. Learner diagnosis and intervention placement remain separate from authority coverage.

## 6. Coverage accounting

Publish separate denominators and ledgers:
- Cambridge 0058 inventory and status;
- SCSA Year 10 inventory and status;
- each configured SCSA Year 11–12 course inventory and status;
- direct cross-framework correspondences;
- foundational-support relationships;
- progression/crossover checkpoints;
- unmapped, disputed and not-equivalent items.

Never add the Cambridge and SCSA objective counts together and call the result total curriculum coverage. Never count a support relationship as direct satisfaction. Report both item counts and relationship counts.

The 581 / 358 / 96 / 18 / 109 Cambridge figures remain a baseline snapshot until a current registry audit reproduces or revises them with record-level evidence. Any changed count must be explained by additions, removals, supersession, deduplication decisions or status adjudication—not by relabelling categories.

## 7. Required data outputs

The extraction run must produce immutable, versioned outputs:

1. `profile-manifest.json` — configured authorities, profiles, editions, rights states and tool versions.
2. `substrates.json` — source identities, hashes and immutable snapshot locations.
3. `anchors.json` — page/region/table/paragraph locators with source and extracted-text hashes.
4. `standards-cambridge-0058.jsonl` — one Cambridge standard candidate per record.
5. `standards-scsa-<profile>.jsonl` — one SCSA standard candidate per record/profile.
6. `overlay-candidates.jsonl` — typed, directed candidate relationships.
7. `adjudication-ledger.jsonl` — append-only human decisions and rationale.
8. `coverage-report.json` — separate authority denominators and relationship totals.
9. `unmatched-review.json` — every unresolved source block/objective, retained with reason.
10. `build-manifest.json` — input hashes, code commit, parser/OCR versions, output hashes and run status.

JSONL is the interchange format for large registries; human-readable Markdown summaries are generated views, not competing sources of truth.

## 8. Validation gates

A run is accepted only if:
- every inventoried source has a rights state;
- every source block is processed, held, excluded or explicitly unmatched;
- every verified standard resolves to an immutable substrate and valid anchor;
- every external code is traceable to the source;
- native IDs are unique within their declared identity scope;
- Cambridge and SCSA records remain separate;
- every overlay edge resolves both endpoints and uses an allowed relationship type;
- direction is explicit and no reciprocal edge is inferred;
- support edges are excluded from direct-coverage numerators;
- all machine candidates remain unverified until human review;
- OCR uncertainty and unresolved tables/codes are visible in the report;
- repeated runs over identical inputs/configuration produce deterministic semantic outputs;
- source data remains unchanged.

A failed gate blocks publication of the affected profile or relationship set, not the entire estate. Valid unaffected work remains accretive and separately releasable.

## 9. First execution sequence and current execution record

Completed on the active branch:
1. Inspected the Cambridge A3 objective-verification report, the 581-objective framework base/map, the 13-family register, and representative canonical atoms.
2. Inspected the SCSA 273-row A11 crosswalk and its source metadata.
3. Created a read-only directional projection from the existing A11 evidence into Cambridge-to-SCSA candidate pairs.
4. Added the projection script, output register, relationship schema, validator registration and regression tests.

**Projection result (17 December 2026):**
- 273 source SCSA spine rows inspected;
- 376 Cambridge-objective → SCSA-code candidate pairs generated (376 unique pairs);
- 209 pairs originate in A11 rows marked fully carried;
- 167 pairs originate in A11 rows marked partial;
- 14 nearest-objective references retained as orientation only, never coverage;
- 117 SCSA rows remain without a Cambridge 0058 coverage candidate: 14 no-fit within the primary span and 103 out-of-span Years 7–10.

The generated file is `v2/crosswalks/cambridge-to-scsa-candidate-projection-2026-12-17.json`. Its candidates are explicitly `candidate_requires_directional_review`; the original A11 crosswalk remains untouched. The projection does not reverse-verify or auto-promote any relationship. The official objective and SCSA sentence text is not duplicated in the projection; each pair points to its original A11 row index and Git blob SHA.

Still required:
1. Reconcile the 627 README atom count against the 587 records described by the rebuilt coverage-map metadata.
2. Reconcile and locate the current SCSA source/index files and verify the 273 spine records against their native source anchors.
3. Confirm the current placement state of `canonical/scsa_g10_12/`; do not assume it contains the 714 senior course items.
4. Confirm the Grade 6 and Grade 10 crossover artefacts and their direction before generating replacements.
5. Build a separate course-aware extraction path for the 714 senior SCSA items; Cambridge Primary 0058 must not be stretched beyond Stage 6.
6. Human-review candidate pairs, especially the 167 partial relationships and any stage-offset cases.
7. Add a deterministic rerun test against the exact source blob and compare generated output hashes.
8. Run the repository test suite and contract validator. No CI workflow run is currently recorded for this branch.

Do not scale to senior courses or publish verified reverse-direction mappings until these gates pass.

## 10. Explicit non-goals

- No rewrite, renumbering or bulk migration of the existing canonical Cambridge or SCSA estates.
- No synthetic combined Cambridge/SCSA standard.
- No assumption that Cambridge Primary 0058 is a secondary examination qualification.
- No assumption that all SCSA senior English courses are interchangeable.
- No automatic equivalence from keyword similarity.
- No automatic reciprocal mapping.
- No promotion of OCR output or machine candidates to verified status.
- No use of learner-identifiable data in public repositories.
- No publication of rights-restricted source text.

## 11. Engineering note

The existing substrate processor is a useful extraction foundation, but its lexical objective matcher is candidate generation only. The current format adapters must be assessed for page/region fidelity and OCR coverage before being treated as sufficient for scanned curriculum sources. The earlier Masterclass specification remains governing for separate authority ledgers, profile integrity, rights adjudication and teacher ownership of lesson assembly. This contract adds the operational overlay/extraction rules; it does not waive those controls.

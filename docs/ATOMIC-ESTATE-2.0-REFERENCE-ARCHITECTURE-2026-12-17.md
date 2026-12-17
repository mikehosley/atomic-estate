# Atomic Estate 2.0 — Reference Architecture and Integration Contract

**Issued:** 17 December 2026  
**Status:** Architecture baseline — implementation in progress  
**Authority:** Subordinate to `architecture/ATOMIC_ESTATE_2.0_CANONICAL_ARCHITECTURE.md`. Where any statement here conflicts with that canonical architecture or an explicit owner ruling, the canonical architecture and owner ruling prevail. Existing Atom IDs are the sole canonical knowledge identities.

## 1. Purpose

Atomic Estate 2.0 is a multi-domain learning system. Canonical knowledge must be reusable across curriculum frameworks, teaching programmes, delivery channels, voice coaching, MCP agents and distribution products without confusing their data or authority.

The architecture must support English (including foundational Grades 1–6 and senior EAL/D / SCSA/WACE), Mathematics across Kindergarten–Grade 12, multiple curriculum frameworks and versions, reusable atoms and skills, blocks and lesson occurrences, separate delivery and attainment, separate voice coaching and objective-outcome measurement, controlled AI-agent access, source provenance and rights, and durable exception handling.

## 2. Architectural decision: preserve the existing atom estate

The repository already has a canonical atom identity (ATOM-FAMILY-NNNNNN), atom records, couplers, family taxonomies, curriculum mappings, ASB-PACKET-1 verification headers, containers, crosswalks and senior lesson-occurrence records.

Governance and integration schemas are additive. They do not replace or duplicate the existing canonical Atom schema.

**Decision:** existing canonical Atom records remain the sole source-of-truth knowledge units and the sole canonical knowledge identities. Governance, curriculum mappings, delivery assets, assessments, and integration records reference existing Atom IDs directly. No `skill_id`, Skill Node identity, or parallel knowledge registry is permitted. A governance envelope must not duplicate or rewrite an Atom's knowledge payload.

Lesson occurrences remain separate, addressable instances that cite an existing canonical Atom ID and their lesson, course, semester and source address. A senior occurrence such as 1.1:STD:01 is not promoted to a new canonical atom merely because it appears in a lesson.

## 3. Layers and ownership

| Layer | Canonical responsibility | Owns | Must not own |
|---|---|---|---|
| L0 — Source and rights | Authority, edition, locator, rights decision, source hash | Source manifests and provenance evidence | Student data; lesson delivery state |
| L1 — Knowledge | Atomic teachable truths and skills | Atom/skill content, definitions, examples, misconceptions, prerequisites | Curriculum equivalence; delivery state |
| L2 — Curriculum | Framework-specific standards and mappings | Framework/version registry, exact descriptors, mapping evidence and verdicts | Rewriting knowledge to fit a standard |
| L3 — Composition | Blocks, compounds, composites, sequences, containers and lessons | Construction manifests, order, couplers, lesson occurrences | Attainment or delivery claims |
| L4 — Delivery | What was presented, where and when | Delivery package, channel, attempt, acknowledgement and retransmission events | Mastery claims |
| L5 — Assessment and attainment | What a learner demonstrated against criteria | Assessment event, rubric version, atom/block evidence, attainment state | Raw identity, voiceprint or learner prose in public repository |
| L6 — Coaching modalities | Optional voice, pronunciation, fluency and other modality-specific feedback | Permissioned profile/rubric references, modality event and derived measures | Canonical skill truth or curriculum mapping |
| L7 — Outcomes and evaluation | Objective programme outcomes and impact | Aggregated outcome definitions, cohort/time windows, comparison design and analysis | Voice-quality proxies treated as educational outcomes |
| L8 — Agent and integration | Controlled access and transformation | MCP tools, agent permissions, adapters, validation and audit logs | Ownership of canonical truth or direct writes by external agents |
| L9 — Distribution and commercial access | Packaging, licensing, publication and entitlement | Product/package IDs, access tier, license and release state | Curriculum identity or learning mastery |

Layers are logically separated even where implementations initially share a repository or service.

## 4. Canonical entity model

These entities have distinct identities and lifecycles:

1. Source — edition or authoritative source object, with stable source reference and rights state.
2. Atom — smallest teachable knowledge unit in the existing ASB model.
3. Governance and integration records — cross-cutting control records that reference canonical Atom IDs and evidence-bearing records; they do not create a second knowledge identity.
4. Framework Standard — exact descriptor from a named framework and version.
5. Mapping Assertion — evidence-backed relation between a knowledge record/skill and a framework standard.
6. Block — constructed teachable unit with a construction manifest.
7. Lesson Occurrence — situated use of a block/atom/standard in a course, lesson and sequence.
8. Delivery Event — evidence that a package was presented or acknowledged.
9. Assessment Event — versioned assessment result against explicit criteria.
10. Coaching Event — optional modality-specific analysis under separately permissioned controls.
11. Outcome Observation — objective outcome measure with its own definition, time window and evidence.
12. Distribution Package — release or product assembly with licensing and entitlement.

Do not use display titles, curriculum codes, lesson numbers or array positions as universal primary keys. Use stable IDs and explicit foreign-key references.

## 5. Curriculum mapping contract

A mapping is a separate, versioned assertion. Every mapping must carry:
- framework identifier and exact framework version;
- subject and grade/stage;
- exact standard/objective code;
- exact descriptor as published by that framework;
- mapping relation: covers, partially_covers, supports, prerequisite_for or not_mapped;
- verification state: verified, provisional, rejected or unmapped;
- evidence reference and verification date;
- reviewer or verification instrument;
- gap elements where coverage is partial.

The framework registry is authoritative for framework names, versions, code formats and descriptor sources. No framework code or descriptor may be inferred from numbering, sequence, similarity or another framework's code.

**Non-equivalence rule:** a crosswalk is a set of evidenced mapping assertions, not an assertion that two frameworks are interchangeable. Partial and supplemental relations remain visibly partial or supplemental.

The existing A11 SCSA-to-Cambridge crosswalk is an example of a framework bridge. It remains distinct from the underlying WA spine and Cambridge objective inventory.

## 6. Knowledge contract and domain extensibility

The canonical knowledge layer must not assume that every subject is lexical English. The common envelope is subject-neutral; domain payloads are typed extensions.

Examples:
- English: phonology, morphology, syntax, semantics, discourse, composition, literary interpretation.
- Mathematics: number, algebra, measurement, geometry, statistics/probability, mathematical reasoning.

A domain extension may define its own content fields and validation rules. It may not redefine global identity, provenance, mapping, lifecycle or security semantics.

The current lexical atom schema remains valid for the records it governs. A future mathematical atom schema must be separately versioned and must not force Mathematics records into STANDARD_POS or English-only coupler assumptions.

## 7. Voice, delivery, attainment and outcomes are independent axes

These axes must never be collapsed into one score or status.

### Delivery
ASB-DELIVERY-1 states (DELIVERED, ACKNOWLEDGED, RETRANSMIT_QUEUED) record receipt and retransmission. Acknowledgement is not mastery.

### Attainment
The attainment axis (NOT_YET_MET, IN_PRACTICE, AT_LEVEL, with REOPENED on fireback) records demonstrated learning against an atom or block. It is not delivery.

### Voice coaching
Voice coaching is optional and permissioned. It may produce measures such as intelligibility, phoneme production, pacing or prosody only where the relevant rubric defines them. Voice measures are not a substitute for writing, reading or subject-mastery assessment. Voiceprints, raw recordings and identity-bearing material remain outside the public repository.

### Objective outcomes
Outcome evaluation has its own question, measure, baseline, target, cohort, observation window, comparator and evidence quality. It must not infer impact from voice-track changes or engagement metrics alone.

An outcome claim must distinguish correlation, contribution and causal evidence. A missing baseline or comparison is recorded as a limitation, not filled with an estimate.

## 8. Security and privacy boundaries

- Public repository: canonical knowledge, schemas, public framework references, non-sensitive validation fixtures, provenance and audit records.
- Private learner system: learner identity tokens, living files, delivery ledgers, attainment, assessment evidence and coaching events.
- Restricted source library: source bodies and licensed/restricted content according to rights.
- Vendor/agent boundary: agents receive only minimum scoped input; all returns are untrusted until schema, provenance, rights, privacy and evidence checks pass.
- No raw student work, voice recordings, voiceprints, names, contact details or identifiable student records in the public repository.
- Opaque references are not automatically safe: their resolution and access policy must be enforced in the private service.

## 9. Agent and MCP contract

Agents are workers, not authorities. They may read scoped canonical records and return candidate extraction, mapping, validation or research results with exact source paths, locators, hashes and evidence. They may identify gaps and negative results.

Agents may not write directly to canonical branches or protected registries, promote provisional mappings without evidence/review, invent missing descriptors/locators/IDs/checksums, resolve broken pointers by pattern, or place learner data in the public repository.

The desk/controller is the single write authority. All returned material passes deterministic validation and human/evidence gates before placement.

The mcp access_mode value of read_only is descriptive metadata only. Actual authorization must be enforced by repository permissions, service credentials, scoped tools and audit logs.

## 10. Exception and quarantine handling

Unclassified, conflicting, incomplete, restricted or unsupported material is retained in a durable exception register with exception ID, source and exact locator, affected record or pointer, exception class, evidence checked, reason it cannot yet be placed, owner/next action, status and review date.

Disposition states: OPEN, RESEARCH_REQUIRED, RIGHTS_HOLD, CONFLICT, QUARANTINED, RESOLVED, SUPERSEDED. Exception status is not a content category. No material is silently discarded or forced into a convenient family.

## 11. Validation and lifecycle gates

A record cannot be published merely because it passes JSON Schema.

Minimum gates:
1. Structural schema validation.
2. Stable-ID uniqueness and foreign-key existence.
3. Canonical content hash verification.
4. Source and rights resolution.
5. Curriculum mapping evidence validation.
6. Coupler and graph integrity.
7. Privacy and restricted-content screening.
8. Domain-specific semantic checks.
9. Review and publication authorization.
10. Post-publication immutability and supersession controls.

A readOnly schema annotation does not enforce immutability. The CI gate protects already-published files on comparison refs; GitHub rulesets and required review settings remain separate administrative controls.

## 12. Current implementation baseline — 17 December 2026

| Component | Evidence in repository | State |
|---|---|---|
| Cambridge K–6 English atoms | 627 records reported in README; canonical atom schema and family files present | REAL |
| Cambridge 0058 objective verification | A3 verification report and rebuilt coverage map referenced in repository | REAL |
| WA/SCSA Year 1–12 spine | 273-code skeleton, with Years 1–10 verified per README | REAL |
| Senior Grade 10 occurrence layer | 375 occurrence records in G10 chunk index | REAL |
| ASB-PACKET-1 | Standing packet specification and packet headers on canonical atom records | REAL |
| ASB-DELIVERY-1 | Delivery-state schema/specification present; learner ledger implementation is private-system work | SCHEMA REAL / PRIVATE IMPLEMENTATION NOT VERIFIED HERE |
| A11 SCSA–Cambridge crosswalk | Structured crosswalk and human audit document present | REAL |
| Governance identity model | Atom-ID-only references; no parallel Skill Node identity | REQUIRED ALIGNMENT |
| Governance ↔ Atom references | Direct references to existing Atom IDs; no parallel bridge identity | REQUIRED ALIGNMENT |
| Normalized framework registry | Framework facts exist in controller/config and crosswalk artifacts; no unified registry contract yet | GAP |
| K–12 Mathematics canonical content | No Mathematics canonical subtree or Math fixtures identified in this repository tree inspection | GAP / NOT YET VERIFIED |
| Voice coaching private event contract | Controller describes voice; no complete isolated event/permission contract verified here | GAP |
| Objective outcome measurement contract | Separate architecture required; no complete implementation verified here | GAP |
| Agent permissions beyond metadata | Read-only metadata exists; enforcement is external | GAP |
| GitHub rulesets / required reviews | Not configured or verified by this implementation pass | GAP |

Counts above are repository-reported or tree-inspected facts, not claims that every underlying source or runtime service was independently re-audited in this pass.

## 13. Build sequence

### Phase A — integration foundation
Freeze entity boundaries and identifier rules; publish machine-readable governance contracts that reference existing Atom IDs directly; add cross-reference and foreign-key validation; keep all existing canonical records unchanged.

### Phase B — reference conversions
Validate one existing Cambridge K–6 Atom reference and one genuine SCSA/WACE Year 10 lesson occurrence while preserving their existing identities. Validate one exact mapping assertion against held SCSA source evidence. Do not invent a mathematical sample; establish the Math domain extension only after an actual source/framework record is available.

### Phase C — subject and framework expansion
Build the Mathematics domain extension and K–12 framework registry. Test mixed-framework nodes, partial mappings, unmapped records and crosswalk exceptions. Add framework-specific validation suites.

### Phase D — private runtime separation
Define separate delivery, attainment, voice and objective-outcome event contracts. Enforce private data boundaries, access controls, retention and audit. Add independent measurement and evaluation pipelines.

### Phase E — controlled scale
Scale only after representative fixtures and source-backed records pass all gates. Report coverage, integrity, retrieval accuracy, exception backlog and outcome evidence separately.

## 14. Non-negotiable operating rules

- Preserve source records; adapters are additive.
- Keep knowledge, standards, lesson occurrences, delivery, attainment, voice and outcomes separate.
- Use exact evidence and stable identifiers.
- Keep unknowns visible.
- Never treat schema validity as semantic truth.
- Never treat agent output as accepted evidence until independently checked.
- Never use learner sensitive data to improve the public knowledge layer.
- Keep every exception, correction and supersession traceable.

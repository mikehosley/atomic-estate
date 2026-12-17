# Atomic Estate 2.0 — Canonical Architecture Contract

**Status:** Active architecture baseline  
**Decision authority:** ADR-AE2-001  
**Date:** 2026-12-17

## 1. Non-negotiable identity rule

The existing Atomic Skills Bank Atom ID is the only canonical identity for a reusable knowledge/skill unit. The existing Packet contract (ASB-PACKET-1) governs verification, dependency, sequence, priority and review metadata where that packet contract applies.

No parallel `skill_id`, node identity, duplicate title-key, or shadow metadata envelope is permitted. A title, standard code, lesson number, source headword, event ID, or delivery asset ID is not an atom identity.

## 2. Architectural layers

| Layer | Canonical responsibility | Identity rule |
|---|---|---|
| Substrate / source | Original source, edition, rights, source hash, page/entry locator and complete coverage ledger | Source reference; never substitutes for Atom ID |
| Atom | Smallest reusable, independently meaningful knowledge/skill unit; definition/statement, evidence, classification and relationships | Existing Atom ID only |
| Packet | Transfer and governance envelope: source verification, substance hash, prerequisite basis, sequence, priority, review-by | Packet format/version; references Atom ID |
| Curriculum crosswalk | Framework/version, exact standard descriptor, grade/stage, mapping status, evidence and reviewer | Crosswalk record references Atom ID; no new skill identity |
| Pedagogical assembly | Course, unit, lesson, teacher guide, student handout, pre-work and assessment design | Assembly IDs reference one or more Atom IDs |
| Performance evidence | Assessment attempt, rubric result, mastery/diagnostic outcome, timestamp and context | Event ID references Atom ID(s); never changes Atom identity |
| Voice/coaching | Consent/rights-controlled voice session, rubric/profile references and coaching result | Separate event/profile references; no embedded biometric content in Atom |
| Delivery adapters | MCP/agent access, YouTube/video, SaaS, pricing/access tier, localization | Asset/adapter IDs reference Atom/Packet IDs; no duplicate knowledge record |

## 3. Atom and Packet responsibilities

### Atom
The Atom is the durable knowledge object. It owns the stable identity and the reusable substance. It may carry or reference:
- canonical statement/definition and relevant characteristics;
- classification and domain/family;
- source/substrate citations and evidence;
- front-coupler prerequisite relationships;
- back-coupler transformation and downstream routing;
- locale-independent knowledge content, with locale-specific renderings kept separate;
- diagnostic and validation state appropriate to the current canonical contract.

### Packet
The existing ASB-PACKET-1 packet header is the governance/transfer envelope, not a second knowledge identity. Its documented responsibilities include:
- substrate reference, substance SHA-256 and verification date;
- prerequisite atom IDs and necessity declaration;
- sequence family, ordinal and optional stage;
- priority class;
- review-by date.

Packet fields must reference existing Atom IDs. A packet cannot silently create, rename or fork an atom.

**Implementation caution:** the current JSON schema describes the packet header and its fields, but its top-level required list does not currently require `packet_header`. The schema description says the header is carried by every canonical atom record. This discrepancy is an explicit audit item; do not infer universal enforcement from descriptive text. Resolve by inspecting the canonical record population and integrity tooling before changing schema requirements.

## 4. Curriculum mapping and cross-framework equivalence

Curriculum mapping is a relationship from an existing Atom ID to an exact descriptor in a named framework and version. Each mapping must retain:
- framework and version;
- subject and grade/stage;
- exact standard code and verbatim descriptor;
- mapping type/status (verified, provisional, unmapped or a controlled equivalent);
- evidence reference and verification provenance.

A mapping is not a new skill, and matching labels do not prove equivalence. SCSA/WACE and Australian Curriculum descriptors must not be interchanged or inferred. Unmapped and ambiguous items remain visible in a controlled exception register.

## 5. Performance and voice are evidence, not knowledge identity

Objective learning outcomes and voice/coaching outcomes are distinct measurement tracks.

- Objective outcomes use assessment events, task/rubric versions, attempts, scores, diagnostic codes, mastery thresholds and dates.
- Voice/coaching uses separate consent and rights controls, session references, rubric/profile versions, feature-level feedback and coaching outcomes.
- Neither track overwrites the Atom. Both reference the Atom(s) and relevant pedagogical assembly.
- Never place raw recordings, voiceprints, biometric features, student-identifying data or consent artifacts inside canonical Atom records.
- Do not treat a lesson delivered, video viewed, or engagement signal as evidence of mastery without a defined assessment link.

## 6. Agent and delivery governance

MCP agents and other AI systems are clients of the estate, not owners of its canonical identity.

- Read/write permissions are explicit and least-privilege.
- All writes are attributable and reviewable.
- Agent outputs remain proposals until they pass deterministic validation and required human review.
- Delivery assets (video, YouTube metadata, SaaS package, localized overlay) carry their own asset/version IDs and point back to Atom IDs.
- Commercial tiers and access controls belong to distribution policy, not to the knowledge definition.
- Locale overlays reference the same Atom; they do not create a new Atom for each language or market.

## 7. Lifecycle and immutability

- Draft and review states must be explicit in the current canonical lifecycle controls.
- Published content is not silently edited or reformatted.
- Corrections create a governed superseding record while retaining the prior record and provenance.
- Hashes detect content change; they do not independently authorize publication or establish immutability.
- Publication requires a review gate, rights/provenance check, validation pass and recorded approval.
- Branch protection and repository access controls complement, but do not replace, content-level validation.

## 8. Exceptions and unknowns

No source content or concept is discarded merely because it does not fit the current taxonomy. Put it in a controlled exception/parking register with:
- original source reference and locator;
- preserved text/data or pointer to it;
- reason it is not yet classified;
- known rights status;
- proposed disposition and review owner/date.

Do not force false mappings or invent Atom IDs to make dashboards appear complete.

## 9. Current implementation audit queue

These are audit questions, not claims that the controls already exist:

1. Reconcile the JSON Atom schema, ASB-PACKET-1 documentation, actual canonical records and `estate-tools/validation/integrity_sweep.py`. In particular, verify whether packet headers are present and enforced across the full canonical population.
2. Identify the authoritative Atom ID registry and verify uniqueness across all source/subject silos.
3. Inventory curriculum crosswalks and identify which mappings have exact descriptor evidence versus provisional or inferred matches.
4. Inventory assessment and outcome event structures; separate objective learning outcomes from voice/coaching measures.
5. Inventory consent, rights, retention and access controls for voice/coaching data.
6. Inventory MCP/agent permissions and audit trails; verify agents cannot directly publish canonical records.
7. Inventory video/YouTube/SaaS assets and ensure every asset points to existing Atom IDs and carries rights/credit metadata.
8. Reconcile localization overlays to canonical Atom IDs and identify accidental locale-specific identity forks.
9. Verify publication immutability and supersession controls against the actual canonical store.
10. Establish coverage/exception ledgers so unclassified source material remains visible and countable.

## 10. Acceptance criteria

The architecture is considered coherent only when:
- one and only one canonical Atom ID resolves each reusable knowledge unit;
- packets validate against the existing packet contract and refer to existing Atom IDs;
- every mapping, lesson, assessment, voice event and delivery asset points back to canonical Atom IDs;
- no independent skill-node identity is generated;
- provenance and rights survive every transformation;
- unknowns remain explicit and recoverable;
- deterministic checks validate actual estate records, not only sample fixtures or a parallel schema.


## 11. Implemented production contracts and verified gates (2026-12-17)

The following machine-readable contracts now exist:

- `canonical/schemas/assessment-event.schema.json` — objective assessment evidence.
- `canonical/schemas/objective-outcome-observation.schema.json` — independent objective outcome measurement.
- `canonical/schemas/voice-coaching-event.schema.json` — consent-authorized, restricted voice-coaching events.
- `canonical/schemas/agent-access-policy.schema.json` — public-read/proposal-only default; no private-runtime scope or direct-write mode.
- `canonical/schemas/delivery-asset.schema.json` — versioned video, YouTube, lesson, handout, teacher-guide and SaaS assets.
- `canonical/schemas/localization-overlay.schema.json` — locale overlays that reference existing Atom IDs.
- `canonical/schemas/lesson-occurrence.schema.json` — grade-scoped lesson occurrence records with typed Atom/code anchors, separate from Atom identity.

The schema test suite checks Draft 2020-12 validity, positive fixtures, and negative privacy/authority fixtures. These schemas are contracts, not proof of runtime enforcement. Consent services, evidence vault controls, retention/deletion execution, identity/access management, publisher rights checks, platform withdrawal, audit-log integrity and private runtime isolation still require implementation and operational verification.

The 4,771 senior lesson occurrences are indexed separately at `index/senior-lesson-occurrence-registry-2026-12-17.json`. Occurrence keys are grade-scoped and never become Atom IDs. The current pass resolves 340 SCSA code anchors; 4,431 explicit `NOT-YET-SUPPORTED` anchors remain held (all G11/G12 occurrences and 35 G10 occurrences). No placeholder was converted into an Atom identity.

The production CI workflow now includes:
- source-native Atom inventory and catalogue/mirror reconciliation;
- A11/T-S1 and Cambridge 0058 crosswalk validation against the source spine and framework base;
- full canonical Cambridge K–6 Atom population and ASB-PACKET-1 validation;
- integration schema and privacy fixture tests;
- deterministic rebuild and persistence of the source-native Atom address index.

The source-native address index was rebuilt from 368 Markdown Atom records and committed at
`index/rebuild-atom-address-index-2026-12-17.json`. A single global registry was then built and committed at `index/atom-address-registry-2026-12-17.json`: 1,022 unique Atom IDs across 368 source-native Markdown records, 27 new Year 10 canonical records and 627 structured lexical JSON records. The 275 Y1–9 Markdown files are verified mirrors and do not create new identities. Two same-ID Year 10 rebuild pairs are held for governed supersession. Profile is registry metadata; it is not a second identity. The earlier 326-row snapshot is retained as historical evidence.

The first independent A11/Cambridge recomputation established:
- 273/273 WA spine rows resolve; 273/273 source sentences match exactly; all 273 carry the recorded verification statement.
- 326/326 crosswalk Atom file references resolve and match their source frontmatter IDs.
- 326/326 Atom parent references resolve to a WA spine code, S.1–S.21 sentence component or IELTS intake parent.
- 256/256 container file references resolve. Five IELTS intake parent containers intentionally have no SCSA code and remain standard-neutral; they are explicit exceptions, not missing mappings.
- All 1,191 Cambridge objective references in the A11 atom/spine/container surfaces resolve against the 581-objective framework base.
- The 581-objective coverage map's declared classes and stage counts reproduce exactly from its evidence arrays; zero evidence-class mismatches.

These results validate structural integrity and declared crosswalk accounting. They do not independently prove that every semantic curriculum judgment is pedagogically correct or that the original Cambridge/SCSA source documents are rights-cleared for every proposed distribution use.

**Production release status remains HOLD.** The complete 627-record canonical packet audit, global 995-ID uniqueness audit, A11/Cambridge structural audit and integration-schema fixture suite all pass in GitHub Actions run [50027085466](https://github.com/mikehosley/atomic-estate/actions/runs/50027085466). Remaining release blockers are the 30 IELTS provenance exceptions, two Year 10 same-ID content conflicts, and 4,431 senior lesson occurrences with unsupported anchor references; implementation and operational testing of private learner/voice runtimes, consent, retention/deletion, evidence vault, agent authorization and audit sinks; verification of repository branch protection and publication approvals; and rights/quality review of actual video, YouTube, SaaS and localized assets. A successful CI run certifies the tested repository contracts, not the operation of external services.

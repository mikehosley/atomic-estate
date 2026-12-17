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

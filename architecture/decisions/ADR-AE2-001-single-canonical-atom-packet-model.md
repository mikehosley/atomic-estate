# Architecture Decision Record: Single Canonical Atom and Packet Identity

- **Decision ID:** ADR-AE2-001
- **Status:** Accepted
- **Date:** 2026-12-17
- **Scope:** Atomic Estate 2.0 / Atomic Skills Bank

## Decision

Atomic Estate retains the existing Atomic Skills Bank Atom and Packet model as its sole canonical knowledge identity and record architecture.

The separate Atomic Skill Node v2 identity model is retired. It will not be bridged to, run alongside, or replace the existing atom identity model. The `skill_id` namespace and duplicate identity/metadata envelope are not adopted.

## Rationale

The established atom and packet architecture already provides stable atom identity, packet structure, substrate verification, provenance, prerequisite relationships, sequencing, priority and review controls. A second identity namespace would introduce reconciliation work and permit duplicate or conflicting representations of the same learning concept without a demonstrated capability gain.

The design objective is one canonical knowledge identity with multiple governed uses—not multiple competing knowledge identities.

## Retained capabilities (implemented within existing Atom/Packet contracts)

The following capabilities remain requirements, but are to be represented through existing atom/packet fields, registries, manifests, or separately versioned event/extension records where appropriate:

1. Curriculum mappings: framework, version, exact descriptor, mapping status, and evidence/provenance.
2. Learning relationships: prerequisites, sequence, reinforcement/remediation/advancement routing, and cross-atom links.
3. Source provenance and rights: substrate reference, source/content hashes, extraction method, rights evidence, and coverage reconciliation.
4. Agent/MCP access: explicit read/write permissions and auditable access; agents do not own canonical identity.
5. Voice coaching: opaque references to separately permissioned profiles/rubrics and coaching events; no voiceprints, recordings, biometrics, or student identifiers embedded in canonical curriculum atoms.
6. Distribution: YouTube/SaaS/product asset references, attribution/credit policy and access tiers remain delivery metadata, not curriculum identity.
7. Localization: locale overlays reference canonical atoms; they do not fork atom identity.
8. Validation/publication: deterministic validation, immutable published records, supersession rather than silent mutation, and review gates.

## Separation of concerns

- **Atom:** canonical, reusable knowledge/skill unit and stable identity.
- **Packet:** verified, sequenced, governed unit of transfer/processing, using the existing ASB-PACKET contract.
- **Substrate/source:** source material and its provenance; preserve source fidelity and coverage.
- **Lesson/course occurrence:** a pedagogical assembly that references atoms; it is not a new atom identity.
- **Assessment/outcome event:** evidence of performance or mastery at a time and context; never conflated with the knowledge atom.
- **Voice/coaching event:** separate, permissioned evidence and coaching process; never embedded as biometric content in an atom.
- **Delivery adapter:** MCP, YouTube, SaaS, localization and other delivery mechanisms reference canonical atoms/packets and remain independently versioned.

## Migration and repository treatment

The experimental Skill Node v2 schema, fixture, validator, hash helper, tests, and node-specific CI workflow are retired from the active architecture. Their commits remain in Git history for auditability. They are not canonical data and must not be used to create production records.

No existing canonical atom or packet is rewritten as part of this decision. The existing `canonical/schemas/atomic_skills_bank_entry.schema.json` and ASB-PACKET-1 contract remain authoritative. Any future changes to those contracts must be additive, compatibility-tested, and separately reviewed.

## Acceptance tests for future architecture work

- No second canonical skill/atom ID is introduced.
- Every crosswalk or mapping points to existing atom IDs and retains exact source evidence.
- Lesson, assessment, voice, localization and distribution records reference atoms rather than duplicate their identity.
- Published atom/packet records are not silently mutated; corrections use governed supersession.
- Unknown or unmapped material is retained in a controlled exception/parking area with provenance, not discarded or forced into a false classification.
- Validation checks the actual canonical Atom/Packet estate and its invariants; no retired Skill Node validator is allowed to gate or define the architecture.

## Consequences

This decision removes duplicate identity management and reduces migration complexity. It also places the burden on the existing Atom/Packet architecture to carry any genuinely missing capabilities through carefully scoped, additive extensions. No second identity model may be reintroduced without a new explicit architecture decision demonstrating a concrete unmet requirement.

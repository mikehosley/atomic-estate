# Governance contracts — Atom-ID baseline

**Authority:** `architecture/ATOMIC_ESTATE_2.0_CANONICAL_ARCHITECTURE.md`  
**Status:** Initial machine-validated contract layer  
**Identity rule:** Existing canonical Atom IDs are the only knowledge identities.

## Compendium, showcase, studio and onboarding

- `WORKFORCE-ONBOARDING-AND-COMPILATION-STANDARD-v1.md` defines the Compendium / Showcase / Studio operating model and its cross-cutting, all-participant onboarding function. It covers financial/commercial onboarding; teachers and contributors; learners and audiences; partners and other participants; complete lifecycle phases; source-backed compilation; 24/7 access and human coverage; and the boundaries around rights, privacy and external accreditation. It operates over existing Atom IDs and source assets, not a parallel Skills Bank or an external accreditation award.

## Contracts

- `manifest.schema.json`: governance manifest; `lineage.atom_ids` points directly to existing Atom IDs.
- `audit_event.schema.json`: append-only event envelope; `target_atom_ids` points directly to existing Atom IDs.
- `exception.schema.json`: durable exception/quarantine record; `affected_atom_ids` points directly to existing Atom IDs.
- `exceptions/*.yaml`: exception instances, each validated against the exception schema.
- `gate_policy.schema.json`: machine-readable policy contract for the 24 lifecycle gates.
- `gate_policy.yaml`: deliberately incomplete DRAFT registry; it is not release authority.
- `release_blockers.schema.json` and `release_blockers.yaml`: evidence-linked inventory of production-release blockers documented in the canonical architecture; the register keeps release status at HOLD.
- `audit.events.jsonl`: optional append-only event stream, validated line-by-line when present.

No `skill_id`, `skill_ids`, Skill Node identity, or parallel knowledge registry is defined by these contracts.

## Audit hash-chain rule

For each JSONL event:

1. The first event's `previous_hash` is 64 zeroes.
2. Each later event's `previous_hash` equals the immediately preceding event's `event_hash`.
3. `event_hash` is the lowercase SHA-256 hex digest of UTF-8 canonical JSON for the event with `event_hash` omitted, using sorted keys and separators `,` and `:` with no insignificant whitespace.
4. Blank lines, malformed JSON, schema violations, broken links, or digest mismatches fail validation.

This is tamper-evidence, not authorization. It does not prove that an actor was entitled to perform an action or that event details are truthful.

## CI

`governance-contract-audit.yml` runs on relevant pushes, pull requests and manual dispatch. It has read-only repository permissions and does not replace or modify the existing Atom packet audit workflow.

The validator checks JSON Schema Draft 2020-12 validity, positive fixtures, rejection of a parallel `skill_ids` manifest field, exception YAML, and audit-chain integrity.

## Production release blocker register

The release blocker register records only blockers already stated in the canonical architecture, with source locators and next actions. It currently tracks the documented IELTS provenance exceptions, Year 10 same-ID conflicts, unsupported senior lesson anchors, private-runtime and data-governance controls, repository protection/publication approval verification, and rights/quality review of released assets.

The validator rejects duplicate blocker IDs, source references that diverge from the declared authority, and any attempt to change the register's release status away from HOLD. A blocker cannot be marked VERIFIED without at least one resolution-evidence reference. The validator's positive verification fixture uses an explicitly synthetic reference and does not represent production evidence. A blocker marked VERIFIED is not, by itself, a release authorization. The register does not invent owners, deadlines, acceptance criteria, or completion evidence.

## Deliberately not asserted yet

The repository establishes 24 gates across six stages but does not yet supply authoritative per-gate definitions, severity assignments, waivability, pass criteria, or actor/approval role pairs. `gate_policy.yaml` therefore remains DRAFT with zero fabricated gate definitions. CI validates its structure and rejects promotion to APPROVED unless exactly 24 sourced gates cover all six stages, have unique IDs and distinct actor/approval roles, and have no unresolved inputs. Each waivable gate must identify a waiver-authority role; unwaivable gates cannot declare one. Runtime identity-level SoD enforcement still requires a trusted actor-to-role source and event fields. Schema validation alone is not semantic approval or release authorization.

# Governance contracts — Atom-ID baseline

**Authority:** `architecture/ATOMIC_ESTATE_2.0_CANONICAL_ARCHITECTURE.md`  
**Status:** Initial machine-validated contract layer  
**Identity rule:** Existing canonical Atom IDs are the only knowledge identities.

## Contracts

- `manifest.schema.json`: governance manifest; `lineage.atom_ids` points directly to existing Atom IDs.
- `audit_event.schema.json`: append-only event envelope; `target_atom_ids` points directly to existing Atom IDs.
- `exception.schema.json`: durable exception/quarantine record; `affected_atom_ids` points directly to existing Atom IDs.
- `exceptions/*.yaml`: exception instances, each validated against the exception schema.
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

## Deliberately not asserted yet

The repository's canonical architecture identifies broader lifecycle gates, but this initial contract does not invent the missing detailed policy for the proposed 24-gate matrix, unwaivable gate classes, exception-waiver authority, or segregation-of-duties actor roles. Those rules require explicit policy fields and evidence before CI can enforce them. Schema validation alone is not semantic approval or release authorization.

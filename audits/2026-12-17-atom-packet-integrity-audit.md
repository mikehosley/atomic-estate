# Atomic Estate 2.0 — Underlying Estate Integrity Audit

**Date:** 2026-12-17  
**Status:** Initial audit findings; remediation in progress  
**Scope:** Canonical Atom identity, ASB-PACKET-1 schema/spec alignment, repository population and validation enforcement.

## Executive finding

The repository contains a substantial Atom corpus, but the available contracts are not yet aligned closely enough to claim end-to-end Atom/Packet integrity. The existing Atom and Packet architecture remains the sole canonical model; the retired Skill Node v2 model is not reinstated.

The repository tree reports **368 Markdown files under `atoms/`**. The tree response was complete (not truncated). This is a file count, not a verified count of unique or valid canonical atoms.

## Confirmed discrepancies

### 1. Packet header is specified as universal but is not schema-required

- `docs/ASB-PACKET-FORMAT-SPEC-2026-12-16.md` states that every record carries `packet_header`.
- `canonical/schemas/atomic_skills_bank_entry.schema.json` defines `packet_header` as a property but omits it from the top-level `required` list.
- Therefore, schema validation can accept a record without the packet header. The written specification and schema enforcement disagree.

### 2. Canonical ID formats disagree

- The packet specification declares canonical Atom IDs in the form `ATOM-<FAMILY>-<NNNNNN>`.
- The JSON schema requires an `atom_id` matching that form.
- Inspected Markdown Atom files expose frontmatter `id` values such as `DH01` and `S01`.
- These are not equivalent formats on their face. The repository must explicitly identify whether the Markdown IDs are legacy canonical IDs, catalogue-local IDs, or aliases to ATOM IDs. No silent inference or generated crosswalk is permitted.

### 3. Field-name mismatch between schema and Markdown corpus

- The JSON schema requires `atom_id`.
- Inspected Markdown Atom frontmatter uses `id`.
- A parser/validator must not silently treat these as interchangeable without an explicit, tested migration or canonical-source rule.

### 4. Packet header schema does not fully encode the published specification

The JSON schema's packet header currently omits specification fields including `verification_by`/verifier information, verification basis text, `rests_on.doctrine`, sequence routing pointers, and `priority_basis`. The schema also models some fields with different requiredness/shape than the specification. A schema that is merely similar is not conformance.

### 5. Integrity sweep implementation was not located in the current repository tree

The Atom schema description references `estate-tools/validation/integrity_sweep.py`, but that path was not present in the complete recursive tree listing inspected. This is a documentation-to-repository mismatch. It may exist in another repository or private runtime; this audit does not assume it is absent from every environment.

## Evidence sample and coverage limitation

Two existing Markdown Atom files were read directly:
- `atoms/deep-harvest/rhetoric-composition/atom--deep-harvest--rhetoric-composition--separable--dh01.md` — frontmatter uses `id: DH01`, with no packet header.
- `atoms/grade-10/sentence-components/atom--grade-10--sentence-components--separable--s01.md` — frontmatter uses `id: S01`, with no packet header.

A 368-file population-wide content scan did not complete in this audit pass. Consequently, this report does **not** claim that all 368 records lack packet headers or that all use legacy IDs. The file population count is confirmed; population-wide field counts remain open.

## Immediate remediation order

1. **Freeze identity authority:** existing Atom ID remains the sole knowledge identity. Determine from the actual registry/catalogue and inbound references which existing identifier is canonical. Do not create a second identity namespace.
2. **Publish a compatibility ruling:** explicitly define how Markdown frontmatter, catalogue IDs, packet IDs and any historical aliases resolve to that one Atom identity.
3. **Reconcile packet contract:** align the JSON schema exactly to ASB-PACKET-1, including all required fields and types. Decide whether the packet header is mandatory for all records immediately or introduced through a measured migration gate. Do not make it required until corpus readiness is measured.
4. **Build deterministic corpus validator:** scan all 368 Atom Markdown files; parse frontmatter; validate unique canonical IDs; verify packet-header conformance; recompute substance hashes; check all prerequisite and routing references resolve; check sequence uniqueness and review dates; emit machine-readable findings.
5. **Run in report-only mode first:** capture exact totals and per-file exceptions. No automatic repairs to IDs, dependencies or source text.
6. **Repair in controlled batches:** add missing headers and reconcile field names only after the compatibility ruling. Preserve source content and Git history.
7. **Gate publication:** once the corpus passes, make validation a required CI check and prevent silent edits to published records.

## Proceeding immediately after the foundation

Once identity and packet conformance are enforceable, proceed without a new identity layer to:
- framework/version registry and evidence-backed curriculum crosswalks;
- lesson/course assembly references to existing Atom IDs;
- separate objective assessment/outcome events;
- separate permissioned voice/coaching events;
- MCP/agent authorization and audit trails;
- YouTube/video/SaaS/localization delivery references;
- exception/parking register and coverage metrics.

Objective learning outcomes and voice/coaching outcomes remain separate measurement tracks. Delivery acknowledgement and engagement are not mastery.

## Acceptance criteria

The underlying estate is considered repaired only when:
- every canonical Atom resolves to exactly one existing Atom ID;
- all references resolve to existing Atom IDs or are explicitly quarantined as unresolved;
- packet headers validate against the published packet specification;
- the validator reports exact corpus coverage and zero unexplained omissions;
- all exceptions are visible, sourced and dispositioned;
- CI validates the real canonical corpus, not a parallel sample schema.

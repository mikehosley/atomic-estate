# Atomic Estate 2.0 — Integration Surface Audit

**Date:** 2026-12-17  
**Status:** Initial evidence-based inventory; implementation gates follow  
**Identity rule:** Existing Atom IDs only. No parallel skill/node identity.

## 1. Current estate baseline

The repository contains 368 Markdown files under `atoms/`. A full GitHub Actions inventory scanned all 368 files successfully.

Run: https://github.com/mikehosley/atomic-estate/actions/runs/50021690378  
Artifact: `atom-packet-corpus-audit`  
Artifact SHA-256: `5c52a8dfc69d83c9d1aad045770c24e6238e21894ea3a6850839b700559135e5`

Population results:
- 368/368 files have a frontmatter `id`.
- 0/368 have a frontmatter `atom_id`.
- 0/368 carry an `ASB-PACKET-1` `packet_header`.
- 0 duplicate identifier values were detected by the report-only scanner.
- All 368 records therefore fail the packet-header presence requirement as currently written.
- This scan did not validate all coupler references, sequence collisions, packet hash semantics, or source provenance. Those remain separate gates.

## 2. Identity and packet reconciliation — blocking

The repository has three competing representations that must be reconciled without creating another identity:
1. Markdown atom frontmatter uses `id` values such as `DH17`, `S01`, and WA curriculum-family identifiers.
2. The JSON lexical-entry schema requires `atom_id` in the `ATOM-<FAMILY>-<NNNNNN>` format.
3. ASB-PACKET-1 specification describes that same ATOM address format and says every record carries a packet header.

The current audit does not establish that the lexical-entry JSON schema and all Markdown Atom files are intended to be the same physical record profile. The architecture must explicitly decide whether:
- the Markdown corpus is the canonical Atom profile and the JSON schema is a narrower lexical-entry payload profile; or
- the Markdown records are a legacy serialization of the same canonical Atom records and need a deterministic compatibility mapping.

Until that is proven from existing registries and inbound references, no IDs are rewritten and no ATOM-* aliases are minted.

### Required resolution
- Identify the authoritative ID registry and enumerate all references to each ID.
- Identify the exact scope of `atomic_skills_bank_entry.schema.json`.
- Define one canonical ID per existing Atom, with aliases allowed only as non-authoritative historical lookup values if evidence proves they are needed.
- Reconcile the packet spec to the actual record profile and decide whether packet metadata is embedded or stored in a separately versioned envelope that references the same Atom ID.
- Produce a deterministic report of unresolved references before any repair.

## 3. Curriculum crosswalk inventory

Existing crosswalk assets include:
- `canonical/crosswalk/a11-ts1-crosswalk-2026-12-15.json`
- Cambridge 0058 coverage maps dated 15 and 16 December 2026.
- Cambridge 0058 framework base.
- `docs/a11-ts1-australian-crosswalk-2026-12-15.md`

The A11/T-S1 crosswalk declares:
- Cambridge Primary English 0058 Framework v2.1 as its Cambridge base, with 581 objectives.
- A Western Australian SCSA spine of 273 codes.
- 273 crosswalk rows: 86 CARRIED, 70 PARTIAL, 117 NOT_CARRIED.
- Year 1–6: 170 judged rows; Years 7–10: 103 out-of-span rows.
- 326 atom records and 256 container files in the described WA-side population.
- Explicitly separate out-of-span and standard-neutral material rather than claiming false Cambridge equivalence.

These are source-document declarations, not independently re-run validations in this audit. The existing crosswalk itself records internal checks for objective existence, row accounting, atom accounting and container accounting. The next validation pass must independently recompute those assertions from the referenced source assets and compare them to the declared counts.

### Required crosswalk controls
- Framework registry: stable framework key, exact edition/version, source URI or held source ID, rights, acquisition date and content hash.
- Descriptor registry: exact code, verbatim descriptor, stage/year, source locator and source hash.
- Mapping record: existing Atom ID, framework/version, descriptor code, role (coverage/scaffold/nearest), verdict, evidence and reviewer.
- No inferred equivalence based on similar labels or code patterns.
- `NOT_CARRIED`, `PARTIAL`, `OUT_OF_SPAN`, `STANDARD_NEUTRAL` and unmapped content remain distinct.
- A mapping correction must be versioned and auditable; it must not silently rewrite the Atom.

## 4. Pedagogy and assessment separation

The course/lesson layer must reference existing Atom IDs. It must not duplicate Atom substance or create a second identity for a learning objective.

Assessment must be a separate event stream:
- assessment/task ID and version;
- rubric ID and version;
- existing Atom ID(s) assessed;
- attempt and timestamp;
- observed result and diagnostic codes;
- mastery state and threshold basis;
- evidence reference and assessor/review provenance.

Delivery acknowledgement is not mastery. A lesson delivered, video viewed, or activity completed is not attainment unless a defined assessment event supports that conclusion.

## 5. Voice and coaching separation

Voice coaching is a separate permissioned event stream, not an Atom property:
- opaque learner token where permitted;
- consent/rights reference and retention policy;
- session ID and date;
- rubric/profile version references;
- feature-level coaching feedback and outcome;
- Atom ID(s) and lesson occurrence reference;
- deletion/retention state and access audit.

Do not store raw audio, voiceprints, biometric embeddings or student-identifying data in canonical Atom files. Voice coaching outcome metrics remain separate from objective learning outcomes; correlation may be studied, but the tracks must not be merged into one score.

## 6. Agent/MCP and delivery separation

Agents are clients of the estate, not owners of canonical records.
- Read/write scopes must be explicit and least-privilege.
- Agent writes remain proposals until deterministic validation and human review pass.
- Every accepted change needs actor, timestamp, source, diff and validation result.
- Delivery adapters for YouTube/video, SaaS and localization reference existing Atom IDs and Packet references.
- Asset IDs and event IDs identify delivery artifacts or occurrences, never the underlying knowledge unit.
- Attribution, source rights, territory, pricing and access tier belong to distribution policy, not Atom identity.

## 7. Immediate work sequence

### Gate A — Repair the underlying record contract
1. Inspect all registries, manifests and inbound references to determine canonical ID authority.
2. Reconcile the Markdown Atom profile with the lexical-entry JSON schema.
3. Reconcile ASB-PACKET-1 field requirements and hashing semantics to the selected canonical record profile.
4. Run a full population report for missing fields, malformed YAML, duplicate IDs, broken prerequisite/routing references, sequence collisions and source/hash failures.
5. Repair in controlled batches only after a compatibility ruling; preserve all existing IDs and source text.

### Gate B — Validate curriculum crosswalks
1. Independently recompute the 581-objective framework base and 273-code SCSA spine accounting.
2. Reconcile all 273 mapping rows to existing Atom IDs.
3. Verify exact descriptor evidence for every CARRIED/PARTIAL mapping.
4. Preserve nearest-objective orientation as non-coverage.
5. Report all missing/ambiguous/out-of-span items explicitly.

### Gate C — Implement governed integration records
1. Lesson/course assemblies reference Atom IDs.
2. Objective assessment events reference Atom IDs and rubric versions.
3. Voice/coaching events reference Atom IDs but remain a separate outcome track.
4. MCP authorization and agent audit trail.
5. Video/SaaS/localization delivery assets and rights records.
6. Exception register for all unclassified or unresolved source material.

## 8. Acceptance rule

No scale claim until the actual corpus—not only sample fixtures—passes deterministic validation. Every integration must resolve to the existing canonical Atom ID; unresolved items remain visible in the exception register.

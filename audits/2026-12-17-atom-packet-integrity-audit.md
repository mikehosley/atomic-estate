# Atomic Estate 2.0 — Underlying Estate Integrity Audit

**Date:** 2026-12-17  
**Status:** Superseded initial diagnosis; corrected contract and expanded validator in progress  
**Scope:** Canonical Atom identity, ASB-PACKET-1 schema/spec alignment, repository population and validation enforcement.

## Executive finding

The repository contains a substantial Atom corpus, but the available contracts are not yet aligned closely enough to claim end-to-end Atom/Packet integrity. The existing Atom and Packet architecture remains the sole canonical model; the retired Skill Node v2 model is not reinstated.

The repository tree reports **368 Markdown files under `atoms/`**. The tree response was complete (not truncated). This is a file count, not a verified count of unique or valid canonical atoms.

## Corrected contract ruling

The initial audit overgeneralized the lexical-entry schema and packet format. Repository evidence establishes the following:

1. `catalogue/rebuild-atom-catalogue-2026-12-13.md` identifies the remedial-bank catalogue as the authority for 273 original Atom records, with later amendments and separate senior/component catalogues.
2. `catalogue/rebuild-atom-catalogue-sentence-components-2026-12-13.json` uses IDs such as `S01`; `catalogue/rebuild-atom-catalogue-deep-harvest-2026-12-15.json` uses IDs such as `DH01`. Source Markdown records carry the same values in `id`.
3. `canonical/schemas/atomic_skills_bank_entry.schema.json` describes the structured lexical-entry record shape. Its `atom_id` pattern is scoped to that shape and is not a universal ID rule for every Markdown Atom.
4. ASB-PACKET-1 is the packet envelope contract. It must be complete when an Atom is serialized/released as a packet. A source-native Atom is not invalid merely because it has not yet been packetized.
5. No second Atom identity or Skill Node bridge is authorized. Packet references carry the existing catalogue ID unchanged.

The packet specification and machine-readable estate contract have been amended to state these boundaries. The lexical-entry schema has not been rewritten to force its ID pattern onto unrelated Markdown records.

## Population-level findings and live exceptions

The deterministic CI audit now distinguishes source-native Atoms, canonical Y1–Y9 publication mirrors, catalogue references, dated index snapshots and packet release status. The source corpus contains 368 files with 368 unique IDs and no duplicate source IDs. Source-native Atom records are not packetized yet; this is a packet-release gap, not a reason to mass-edit their frontmatter.

Thirty IELTS Atom records reference `ielts-distillation-2026-12-13.md`, which is not present in the repository tree. Their provenance is explicitly registered as `RESEARCH_REQUIRED` in `audits/2026-12-17-atom-source-provenance-exceptions.md`. This does not prove the source is absent from the wider Skills Bank or Library; it means the GitHub repository cannot presently verify it.

The 13 Dec address index is a dated snapshot of 326 records and predates the 40 Deep Harvest records and two T-S4 spelling-rung records. A deterministic rebuild from all source-native Atom frontmatter is now part of CI.

Five Y10 files under the Y1–Y9 publication tree are explicitly in a `superseded` directory and do not belong in the active Y1–Y9 mirror population. They are not counted as active mirrors and are not silently deleted.

## Evidence sample and coverage limitation

Two existing Markdown Atom files were read directly:
- `atoms/deep-harvest/rhetoric-composition/atom--deep-harvest--rhetoric-composition--separable--dh01.md` — frontmatter uses `id: DH01`, with no packet header.
- `atoms/grade-10/sentence-components/atom--grade-10--sentence-components--separable--s01.md` — frontmatter uses `id: S01`, with no packet header.

The population scan has since run in CI. Its complete machine-readable report is published as a workflow artifact; the validator does not rewrite source content.

## Immediate remediation order

1. Preserve the single canonical catalogue ID and keep the dated address index synchronized with source records.
2. Resolve the 30 IELTS source-provenance exceptions from the original source artifact.
3. Finish and verify the expanded CI audit, including the 304 active Y1–Y9 mirror records and superseded-file exclusions.
4. Validate narrative dependency statements and normalize only those relationships whose authority is explicit; no regex-derived foreign keys are published automatically.
5. Build complete ASB-PACKET-1 envelopes from measured source hashes, verified substrates, explicit dependencies, sequence/routing evidence, priority basis and review dates. Unresolved fields block packet release.
6. Independently recompute curriculum crosswalk claims and enforce mapping evidence.
7. Gate production on private runtime, assessment, voice, delivery, access-control and publication controls.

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


## 2026-12-17 follow-up: source-native integrity and registry refresh

The expanded deterministic audit completed successfully on GitHub Actions run
[50023346753](https://github.com/mikehosley/atomic-estate/actions/runs/50023346753).

Verified against the full repository tree:

- 368 source-native Markdown Atoms; 368 unique IDs; zero duplicate IDs.
- 368/368 have the required source-native frontmatter fields.
- 338/368 `catalogue_source` references resolve to a repository file.
- 30/368 point to the absent `ielts-distillation-2026-12-13.md`; all 30 are
  registered under `PROV-IELTS-001` in
  `audits/2026-12-17-source-provenance-exceptions.json`. These records remain
  intact but are under a provenance production hold.
- 275 canonical Y1–9 mirror records; 275 unique mirror IDs; zero duplicates
  within that mirror surface.
- 21 catalogue JSON entries with explicit `atom_file` paths were verified
  against their source records.
- The prior 326-row address index omitted 42 source-tree IDs. A deterministic
  rebuild generated a 368-row index from all 368 source Atom frontmatter
  records. The build passed in CI. The workflow now persists the refreshed
  dated index to the canonical index directory when the generated content
  changes.

The 368 source-native records are intentionally not packetized merely by
adding headers. ASB-PACKET-1 metadata is attached at packetization/release.
All 368 are therefore PRE_PACKET until a governed packetization process
populates evidence-backed verification, dependency, sequence, priority and
review fields. No guessed metadata has been inserted.

This is a successful **source integrity and index-build gate**, not a
production release approval. Remaining release blockers include the 30
provenance exceptions, governed packetization, full reference/dependency
validation, crosswalk evidence validation, and runtime controls for
assessment, voice capture, authorization, delivery and localization.

# Atomic Estate 2.0 — Engineering Findings Register

**Status:** Active working register  
**Branch:** `v2-source-of-truth-hardening`  
**Last reviewed:** 2026-12-17  
**Rule:** Findings remain open until a code change, reproducible test and evidence record demonstrate closure. A passing contract workflow is not proof of instructional effectiveness, security invulnerability or production-scale performance.

## Closed in this tranche

| ID | Finding | Disposition | Evidence |
|---|---|---|---|
| AE2-RET-001 | Repository queries lacked a formal reproducibility and coverage contract. | Added GitHub source-of-truth and retrieval contract. | `v2/docs/AE2-GITHUB-SOURCE-001.md` |
| AE2-SEC-001 | V2 workflow used mutable action tags and checkout credential persistence was not disabled. | Pinned the three used actions to verified full commit SHAs; set `persist-credentials: false`; set workflow/job contents permission to read. | `.github/workflows/v2-contract.yml` |
| AE2-DOC-001 | Substrate documentation understated implemented adapters and overstated no capabilities in some areas. | Reconciled documentation against adapter code and stated limitations explicitly. | `v2/docs/substrate-processing-pipeline.md` |
| AE2-TEST-001 | A regression test name described an image-only PDF although its fixture was a blank PDF. | Renamed test to describe the actual blank-PDF fixture. No OCR claim is inferred. | `tests/test_substrate_purgatory.py` |

The changes above were committed as `46c91361145eea7446c465b9d8f2fdee4cdc2d0e`. Pull-request contract workflow run `50008106852` completed successfully. It passed Python compilation, substrate regression tests, and V2 schema/registry/native-index validation.

## Open engineering findings

### AE2-ID-001 — Typed endpoint identity coverage

**Severity:** High  
**Status:** Open — evidence collection required

The edge schema enumerates ten endpoint entity types. It constrains identifier patterns for only five types: `atom`, `standard`, `scope`, `substrate` and `manifest`. The native adapter types `canonical_atom` and `native_standard`, and the extended types `student_component`, `assessment_evidence` and `audit_record`, currently accept any non-empty string at the edge-schema level.

The validator merges native IDs from `v2/adapters/native-entity-index.json` for endpoint existence checks, but this does not establish a canonical ID grammar for those types. Do not invent prefixes. Inspect representative source records and the authoritative schemas/specifications, document the actual native patterns, then add positive and negative fixtures for all ten endpoint types. Also confirm that each type is represented in the relevant record scanner or explicitly handled by its native adapter.

**Acceptance:** all ten types have evidence-backed identity rules; schema and graph-validator tests reject malformed IDs and unresolved endpoints without rejecting valid native IDs.

### AE2-PROV-001 — Edge provenance is structurally weak

**Severity:** High  
**Status:** Open — contract discovery required

The edge schema currently requires `provenance` to be an object with at least one property, but does not constrain its fields. The graph validator checks endpoint existence, relationship compatibility, symmetric ordering and DAG constraints; it does not currently enforce a common attributable provenance contract for every edge.

Before changing the schema, inspect existing edge records, relationship semantics and the governance baseline to establish which provenance fields are mandatory for each relationship class. Do not force one guessed shape onto all edge types if their evidence requirements differ.

**Acceptance:** documented provenance contract, schema-level validation, graph-level source resolution where applicable, and positive/negative fixtures covering each provenance class.

### AE2-OCR-001 — OCR confidence and page-layout evidence

**Severity:** High  
**Status:** Open — implementation gap

Current image OCR calls `pytesseract.image_to_string`; the current adapter does not collect token confidence, bounding boxes, page-level confidence or layout/reading-order evidence. The current PDF adapter extracts digital text but does not rasterize scanned pages for OCR. Empty extraction is held, which is safer than treating it as successful extraction, but it is not OCR coverage.

**Acceptance:** source/image hash, page number, bounding boxes, token/page confidence, reading order, engine/version/configuration, raw/normalized text lineage and human-review routing. Enforce the adopted OCR-PROV-01, OCR-CONF-02, OCR-STR-03 and OCR-NORM-04 gates. Test with actual rasterized image-only PDF fixtures, not blank PDFs.

### AE2-EXC-001 — Purgatory is not yet a complete exception lifecycle

**Severity:** High  
**Status:** Open — design must reuse current substrate hold outputs

The substrate processor has a working holding path for rights failures, unsupported extensions and extraction failures. The repository does not yet demonstrate a full estate-wide lifecycle with stable exception IDs, owners, review deadlines, reassessment events, disposition evidence and queue metrics.

**Acceptance:** schema and append-only register for exception identity, source hash/location, reason, classification, owner/reviewer, next action, evidence, reassessment and disposition; integration with current Purgatory outputs; tests for preserve/hold/review/release/exclude transitions. Restricted data must not be copied into public exception records.

### AE2-SCALE-001 — Executable scale benchmark

**Severity:** High  
**Status:** Open — test plan exists; benchmark not executed

`docs/v2-skills-bank-scale-throughput-test-plan.md` is a design plan, not a benchmark result. It records a branch-specific baseline of 627 individual canonical Cambridge atom files, 13 families, 13 tranche packages and 470 unique package IDs, with 157 individual files not represented in those package snapshots. These are distinct denominators and must not be collapsed.

The benchmark must be non-destructive, use the correct branch and source commit, preserve the distinction between source stock and package stock, and report actual counts, elapsed time, memory where measurable, integrity failures, label/provenance failures, unresolved pointers and repeat-run determinism. Do not fabricate performance figures.

**Acceptance:** executable harness, deterministic fixture set, staged pilot/family/package/full-stock runs, machine-readable result manifest and human-readable report with source commit and environment.

### AE2-RET-002 — Usable deterministic repository query index

**Severity:** Medium  
**Status:** Open — implementation required

The retrieval contract is documented, but a deterministic local index/query utility is not yet implemented. GitHub remains authoritative; a generated index is a derived convenience and must be rebuildable from a pinned checkout.

**Acceptance:** read-only tool inventories tracked repository files at a named commit, hashes each file, applies explicit exclusion rules for secrets and protected learner/voice data, records unsupported/binary files without silently dropping them, and supports exact phrase/path/metadata queries with a coverage report. It must not imply that private Drive or other stores were searched.

## Work order

1. Close AE2-ID-001 and AE2-PROV-001 using source-backed identity/provenance evidence.
2. Implement AE2-RET-002 so repository queries are practical and reproducible.
3. Implement AE2-EXC-001 by extending, not replacing, the existing Purgatory path.
4. Build and run AE2-SCALE-001 once the inventory and deterministic fixtures are ready.
5. Implement OCR confidence/layout evidence and real scanned-PDF regression fixtures under AE2-OCR-001.

## Branch and evidence discipline

- Do not modify `main` without explicit owner authorization.
- Make small commits on the active engineering branch.
- Every closure must point to changed paths, commit SHA, test command and actual CI result.
- Record blockers and unverified claims here rather than silently weakening gates.

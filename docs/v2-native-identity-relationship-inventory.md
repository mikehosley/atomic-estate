# Version 2.0 — Native Identity and Relationship Inventory

**Status:** Phase 1 discovery artifact; evidence-based draft for owner review  
**Inspected ref:** `v2-governance-mapping`  
**Inspection method:** GitHub recursive Git tree plus direct reads of representative records, schemas, indexes, manifests, and package files  
**Scope:** Public repository contents only. External Google Drive, AssetOS, Knowledge Bank, local desk files, and uncommitted pipeline files are not treated as inspected source records.

## 1. Executive finding

The estate does not have one universal atom identity or one universal record shape. It contains several native families whose identifiers and relationship fields serve different purposes. Version 2.0 must preserve those distinctions and connect them through typed, explicit mappings.

The most consequential finding is a measurable difference between the canonical atom stock and its tranche-package snapshots:

- The inspected tree contains **627** individual JSON files under `canonical/atoms/cambridge_k6/`.
- The 13 dated tranche packages contain **470** atom records in total, with 470 unique IDs.
- Every one of those 470 package IDs has a matching individual JSON file.
- **157 additional individual JSON files** exist in the canonical atom directories but are not represented in those 13 dated tranche packages.
- The cross-tier key map describes a measured set of 470 individual records and 13 package files. That description does not cover the 627-file tree observed on this branch.

This is a reconciliation item, not evidence that the additional records are invalid. Do not delete, overwrite, regenerate, or force the extra records into old packages. First identify their provenance, status, and intended package/version relationship.

## 2. Repository inventory at inspected ref

The recursive tree returned 7,577 entries: 6,555 files and 1,022 directories. It was not truncated.

| Native area | Files | Observed role |
|---|---:|---|
| `atoms/` | 368 | Markdown atom records in several native families |
| `canonical/atoms/cambridge_k6/` | 627 | Individual canonical Skills Bank JSON records |
| `canonical/crosswalk/` | 5 | Framework base and dated crosswalk/coverage artifacts |
| `canonical/families/` | 1 | Thirteen-family definition |
| `canonical/schemas/` | 5 | Canonical atom, controller, delivery, and key-map contracts |
| `canonical/scsa_g10_12/` | 4,786 | G10, G11, G12 occurrence records, indexes, leftovers, verification |
| `canonical/scsa_y1_9/` | 364 | Year-level SCSA atom records, indexes, leftovers, verification |
| `canonical/spine/` | 6 | WA load-bearing spine and phoneme spine artifacts |
| `canonical/supplemental/` | 104 | IELTS/WA apparatus, supplemental records, and crossover material |
| `canonical/tranche-packages/` | 13 | Dated family package snapshots |
| `containers/` | 258 | 256 registered container records plus README and manifest |
| `catalogue/` | 6 | Rebuild catalogues and sentence-component catalogue |
| `index/` | 2 | Atom address index (JSON and human-readable form) |
| `docs/` | 7 | Packet spec, crosswalk/verification/reconciliation docs, V2 mapping plan |
| Root files | 3 | NOTICE and English/Arabic README |

These are path-based file counts, not semantic counts of teachable concepts, standards, components, or lesson assemblies.

### 2.1 Atom family distribution

The 368 Markdown files under `atoms/` are distributed across year-level collections, Grade 10, Grades 11–12, senior examination, and deep-harvest material. The tree also contains separate canonical SCSA conversion records under `canonical/scsa_y1_9/` and `canonical/scsa_g10_12/`; those are not included in the 368 count.

The 627 canonical JSON files are distributed as follows:

| Family | JSON files |
|---|---:|
| ELAI | 101 |
| ELALA | 78 |
| ELAP | 67 |
| ELAT | 75 |
| ELAW | 75 |
| ELICO | 42 |
| ELICR | 31 |
| ELIEN | 46 |
| ELIEX | 48 |
| ELYA | 19 |
| ELYC | 22 |
| ELYI | 13 |
| ELYT | 10 |
| **Total** | **627** |

The 13 tranche packages contain 470 unique records, distributed ELAI 74, ELALA 72, ELAP 56, ELAT 28, ELAW 43, ELICO 37, ELICR 29, ELIEN 35, ELIEX 32, ELYA 19, ELYC 22, ELYI 13, and ELYT 10. All package IDs are present in the individual-file tree. The remaining 157 files are outside those package snapshots.

## 3. Native identity matrix

The following matrix records what is actually declared in inspected examples. “Primary key” means the native identifier for that family; it does not assert that IDs are globally unique across every family.

| Record family | Native form / location | Declared identity | Important secondary/address fields | Current relationship evidence |
|---|---|---|---|---|
| Year 1–9 source Markdown atom | `atoms/year-XX/<family>/...md` | Frontmatter `id` (example `WA1ELAI1`) | `parent`, `level`, `family`, `mode`, `mode_basis`, `separation`, catalogue/source provenance | Parent/container ID, sibling IDs, WA code/spine references, deep-harvest back-pointers where declared |
| Grade 10 sentence-component Markdown atom | `atoms/grade-10/sentence-components/...` | Frontmatter `id` (example `S01`) | `parent` (example `S.1`), `level`, `family`, `mode`, `mode_basis`, `separation`, `catalogue_source` | Parent component/container, load-bearing prose and named component/back-pointer relations |
| Senior examination Markdown atom | `atoms/senior-examination/<kind>/...` and `canonical/supplemental/ielts-records/` | Frontmatter `id` (example `INT-IELTS-EXAM1`) | `parent`, `level`, `family`, `mode`, `mode_basis`, `separation`, `catalogue_source` | Parent exam/listen/read/speak/write record and declared sequence/skill relationships |
| Canonical Cambridge Skills Bank JSON atom | `canonical/atoms/cambridge_k6/<FAMILY>/<atom_id>.json` | `atom_id` (example `ATOM-ELAI-000001`) | `target_lexical_unit`, `linguistic_container_type`, `cambridge_k6_mapping.objective_code`, `packet_header` | Typed front/back couplers, prerequisite IDs, routing pointers, objective code, verification and source citations |
| Canonical SCSA Years 1–9 Markdown atom | `canonical/scsa_y1_9/yN/records/<family>/...` | Frontmatter `id` (example `WA1ELAI1`); the chunk index repeats it as `records[].id` | `parent`, `family`, `separation`, `mode`, `source_atom`, `record_path`, `container_path` in the index | Parent container, source atom, sibling IDs, WA spine code; index carries internal and cross-chunk couplers |
| Canonical SCSA Grades 10–12 occurrence Markdown record | `canonical/scsa_g10_12/gN/records/lesson-X/...` | `occ_id` (example `1.1:STD:01`); the inspected record also has `id` with the same value | `kind`, `type`, `disposition`, `grade`, `chunk`, `lesson`, `semester`, `source_file`, `anchor_type`, `anchor_id`, `record_path` | Sibling and same-anchor occurrence IDs, cross-chunk target and destination, source lesson/body/preamble provenance |
| WA SCSA curriculum spine row | `canonical/crosswalk/a11-ts1-crosswalk-*.json` `spine_rows[]`; spine skeleton JSON | `scsa_code` (example `WA1ELAI1`) | `year`, `family`, `strand`, `sub_strand`, `sentence`, `standing`, verification and carry-state fields | Crosswalk row maps to zero or more Cambridge objective codes and to atom/container records |
| Cambridge 0058 objective | `canonical/crosswalk/cambridge-0058-framework-base-*.json` `objectives[]` | `code` (example `1Rw.01`) | `stage`, `text`, `asterisk_in_framework` | Referenced by canonical atom objective mapping and crosswalk coverage arrays |
| Container | `containers/year-XX/<family>/...md` | Frontmatter `id` and `source_container_id` (example `WA1ELAI1`) | `level`, `semester`, `family`, `standing`, `source_kind`, `source_doc_id`, `source_doc_title`, `source_heading`, `source_state` | Manifest entry, source Google Doc ID where present, parent/anchor code, atom IDs and curriculum sentence/content |
| Container register entry | `containers/manifest.json` `files[]` | `id` / `source_container_id` | `kind`, `path`, `source_doc_id`, `body_chars`, `body_sha256`, measurement provenance | File-of-record pointer and integrity hash; manifest also records volume counts, gaps and reconciliation notes |
| Canonical family | `canonical/families/13_canonical_families.json` | `families[].code` | `name`, `cambridge_strand`, `stages` | Used by canonical atom paths/IDs and controller family definitions |
| Tranche package | `canonical/tranche-packages/package-<family>-tranche-*.json` | No separate package ID observed; package metadata includes `family`, `version`, `generated_timestamp`, `scope`, `target_repository`, `title` | Embedded `atomic_skills_bank_records[].atom_id` | Snapshot/packaging relation to individual canonical atom files; package is not itself an atom |
| Delivery-state entry | `canonical/schemas/living-file-delivery-state.schema.json` (schema only in this repository) | `block_id` within a learner ledger keyed by opaque `learner_ref` | `state`, `attempts`, `history`, `evidence_ref`, delivery dates | Append-only delivery/acknowledgement transitions; separate from attainment |
| Curriculum controller | `canonical/schemas/master-schema-controller-config.json` | `config_id` (schema requires `master-schema-controller`) plus semantic `version` | Framework namespaces, families, routing, voice, validation rules | Governs framework code sets, family definitions and rules; must be version-pinned when referenced |
| Cross-tier key map | `canonical/schemas/cross-tier-key-map.json` | `version` and rule/check IDs; individual tier keys are separately defined | Tier-specific keys for GitHub atoms, Drive documents, AssetOS rows, Knowledge Bank paths | Describes cross-tier pointers and planned/real validation rules; some tiers are external/private and were not independently read in this repository inspection |

### 3.1 Identity rules that follow from the evidence

1. **Do not unify the identifiers above into one guessed field.** `id`, `atom_id`, `occ_id`, `scsa_code`, Cambridge `code`, `block_id`, and package `family` have different meanings.
2. **Do not infer identity from filenames.** Paths and filenames are addresses. They can be used as a consistency check against a declared ID, not as a replacement when the declared ID is absent.
3. **Do not treat a parent or anchor as the record's identity.** A single curriculum code can be the anchor for many lesson occurrences; a parent can be shared by several atom siblings.
4. **Preserve compound and local identifiers.** SCSA occurrence identity such as `1.1:STD:01` includes lesson, kind, and occurrence ordinal. Do not reduce it to the anchor code `WA10ELICO1`.
5. **Crosswalk identity is a source-standard code plus authority/version context.** A bare code is not sufficient when two authorities or versions may use similar codes.
6. **Every external pointer must carry its source tier and target type.** A Drive file ID, AssetOS UUID/row reference, Knowledge Bank path/hash, and repository atom ID are not interchangeable.
7. **Missing or ambiguous native identity is an explicit discovery/validation failure.** No generic frontmatter `id` fallback, filename-derived ID, or plausibility-based retargeting.

## 4. Relationship inventory

### 4.1 Existing relationships observed

| Source family | Relationship carrier | Target family | Semantics |
|---|---|---|---|
| Markdown atom | `parent`, body “Load-bearing” / “Couplers” | Parent atom/container or named atom | Parentage, sibling membership, prerequisite/back-pointer; meaning may be expressed in prose and needs typed extraction only when unambiguous |
| Canonical JSON atom | `couplers.front_coupler.prerequisite_atom_ids[]` | Canonical JSON atom | Explicit prerequisite edge |
| Canonical JSON atom | `couplers.back_coupler.downstream_routing_pointers.*_atom_id` | Canonical JSON atom | Remedial/reinforcement/advancement routing |
| Canonical JSON atom | `cambridge_k6_mapping.objective_code` | Cambridge 0058 objective | Standard coverage/mapping |
| SCSA Y1–9 index record | `cross_chunk_couplers[]`, `internal_couplers.siblings[]` | Container, spine, sibling atom | Parent container, WA code, sibling relations |
| SCSA G10–12 occurrence | `anchor_id`, `parent`, body Couplers | WA spine/code, same-anchor and sibling occurrences | Curriculum anchor carriage and occurrence-level relationships |
| Crosswalk spine row | `cambridge_objectives[]` | Cambridge 0058 objective | Coverage mapping, with role, stage, stage offset, and rationale |
| Crosswalk atom record | `atom_id`, `parent`, `file`, `cambridge_objectives[]` | Source Markdown atom and Cambridge objective | Atom identity, parent and coverage inheritance/disposition |
| Container manifest | `path`, `source_doc_id`, `body_sha256` | Container file and source document | Source provenance and body-integrity check |
| Delivery ledger | `history[]`, `evidence_ref`, `block_id` | Delivery event and opaque evidence | Delivery, acknowledgement, retransmission; not attainment |
| Packet header | `rests_on.prerequisite_atom_ids[]`, `sequence`, `verification` | Canonical atom, sequence position and source evidence | Dependency, ordering, integrity/provenance |

### 4.2 Relationship cautions

- A relationship described in prose is not automatically a machine-verifiable edge. Preserve the original prose and classify an extracted edge as derived unless the source explicitly declares it.
- The SCSA G10–12 chunk index explicitly reports several fields as not yet supported: separation verdict, load-bearing rests-on dependencies, per-occurrence bibliography, and characteristics beyond kind/statement. The inventory must preserve those gaps.
- SCSA Y1–9 index records explicitly identify `source_atom`, `container_path`, and `cross_chunk_couplers`; they also report some parent-container gaps and dependency-coupler limits.
- A container is not a lesson assembly. It is an instructional/content packaging structure with source and placement provenance.
- A delivery acknowledgement is not assessment attainment. The existing schema explicitly separates those axes.

## 5. Version and authority identity

| Authority or control surface | Evidence in repository | Identity/version handling required |
|---|---|---|
| Cambridge Primary English 0058 | Framework base JSON with 581 objectives; controller config; verified atom mappings | Keep framework title/version and exact objective code/stage; do not infer a code from stage or wording |
| SCSA / WA curriculum spine | Year-level crosswalk, WA spine skeleton, SCSA Y1–9 and G10–12 records | Preserve WA code and exact syllabus/scope version; separate source curriculum statement from lesson occurrence |
| Cambridge family taxonomy | 13-family register and master controller | Family code is a classification namespace, not an authority objective; flagged house labels remain flagged |
| ASB packet contract | `ASB-PACKET-1` in atom packet headers and dated format specification | Record packet format/version and canonical payload hash; do not equate packet version with atom version |
| ASB delivery contract | `ASB-DELIVERY-1` delivery-state schema | Keep delivery-state contract separate from assessment/attainment schema |
| Build/conversion provenance | Indexes cite scripts and pipeline source paths that are not present in the public root | Treat as external provenance pointers until executable source is independently available and pinned |

## 6. Existing V2 entity disposition after identity inspection

| V2 entity | What is present | What remains unestablished in this public tree |
|---|---|---|
| 1. Curriculum Standard | Cambridge 0058 objective set; WA/SCSA spine, crosswalks, grade chunks, verification | A fully normalized authority/version register across all jurisdictions |
| 2. Canonical Atom | Markdown source atoms; canonical Cambridge JSON atoms; SCSA conversion atoms/occurrences; native schemas and indexes | One cross-family identity registry and fully evidenced cross-family mappings |
| 3. Teacher-Guide Atom | Teaching-facing language and instructional content appears in several source records and containers | A separately typed, authoritative teacher-guide register with its own IDs/schema/versioning |
| 4. Student-Facing Component | Learner-facing tasks, probes, prompts, practice and examples occur inside container content and related material | A separate component register distinguishing component identity from container/packaging identity |
| 5. Assessment & OCR Evidence | Delivery/acknowledgement schema; diagnostic probes and evidence instructions embedded in container text | Public assessment/OCR capture, correction, rubric, judgement, moderation and outcome registers; learner data must remain private |
| 6. Teacher-Created Lesson Assembly | Ordering and grouping information exists in lesson-addressed SCSA occurrence records, manifests, sequence fields and containers | A separately typed teacher-owned assembly manifest with pinned selected component versions and renderer/config hashes |
| 7. Accreditation & Audit Record | Packet verification hashes, chunk verification reports, source/body hashes, reconciliation notes and Git provenance | A unified append-only audit ledger with independent protected chain-head checkpoint |

## 7. Measured discrepancies and unresolved questions

### D-01 — Canonical atom stock versus tranche packages

**Measured:** 627 individual canonical atom JSON files; 470 unique records across 13 dated tranche packages; 157 individual files not represented in those packages. All 470 package IDs resolve to individual files.

**Also observed:** `canonical/schemas/cross-tier-key-map.json` describes 470 canonical records, 483 files including 13 package files, and records a 16 December measurement. That description does not match the 627 individual files in the inspected branch tree.

**Required resolution:** Determine whether the 157 additional records are a later tranche, an un-packaged extension, a separate record state, or another class. Inspect their native fields and provenance before updating the cross-tier map or package snapshots.

### D-02 — Multiple source atom families use similar-looking but distinct IDs

The year-level Markdown, sentence-component Markdown, senior-examination Markdown, canonical JSON, SCSA Y1–9 Markdown, and SCSA G10–12 occurrence records all have different native identity patterns and/or semantic scopes. They must not be deduplicated by filename similarity, parent code, or shared curriculum anchor.

### D-03 — Pipeline source files referenced but absent from public root

SCSA index records cite `scripts/remedial_atomic_conversion.py` and `scripts/senior_atomic_conversion.py`; canonical packet headers cite `estate-tools/...`; delivery schema cites `ingestion/living_file.py`. These paths are not present in the inspected repository root. The generated artifacts are present; the cited executable source is not verified in this public checkout.

### D-04 — Cross-tier map includes external/private tiers

The cross-tier key map describes Google Drive documents, an AssetOS spreadsheet ledger, and a private Knowledge Bank, as well as repository atoms and a planned private student-state ledger. Those are architecture references, not proof that this chat has read or verified the underlying external systems. The map itself records planned and gap states; those must not be upgraded to verified by implication.

## 8. Recommended canonical V2 identity approach

Do not impose a universal identifier syntax on legacy records. Use a typed identity envelope for relationships and registry views while preserving the native key.

A relationship reference should minimally identify:

- `entity_type`
- `native_id`
- `authority_or_namespace` where needed
- `record_version` or source snapshot where needed
- `source_ref` (repository path/URI or private opaque reference)
- `content_hash` where integrity pinning is required

The envelope is a V2 reference wrapper, not a replacement field to be injected into every legacy source record. For example, a canonical JSON atom and a Grade 10 SCSA occurrence can both be referenced by V2 relationships without pretending that `ATOM-ELAI-000001` and `1.1:STD:01` are the same class of identity.

No adapter should be written until the owner approves this distinction and the D-01 package discrepancy has a documented disposition.

## 9. Review gates before implementation

- [ ] Confirm the native identity matrix, especially the distinction between atom IDs, occurrence IDs, curriculum codes, objective codes, container IDs, and package metadata.
- [ ] Resolve or explicitly accept D-01 as a known stock/package divergence.
- [ ] Decide whether the 157 non-package canonical JSON files belong in a new tranche, a supplemental package, or another declared stock state.
- [ ] Confirm that the cross-tier key map is a governing contract or a measured snapshot that must be refreshed; do not assume either.
- [ ] Complete representative inspection of every remaining Markdown atom family and SCSA year/grade family before declaring the matrix exhaustive.
- [ ] Only then draft read-only adapters and validator fixtures.

## 10. Inspection evidence

Representative files directly read on `v2-governance-mapping` include:

- `atoms/year-01/elai/atom--year-01--elai--separable--wa1elai1.md`
- `atoms/grade-10/sentence-components/atom--grade-10--sentence-components--separable--s01.md`
- `atoms/senior-examination/exam/atom--senior-examination--exam--separable--int-ielts-exam1.md`
- `canonical/atoms/cambridge_k6/ELAI/ATOM-ELAI-000001.json`
- `canonical/scsa_y1_9/y1/index--y1-chunk.json`
- `canonical/scsa_g10_12/g10/records/lesson-1.1/atom--grade-10--lesson-1-1--std--carried--1-1-std-01.md`
- `canonical/scsa_g10_12/g10/index--g10-chunk.json`
- `canonical/scsa_g10_12/g10/verification--g10.json`
- `canonical/crosswalk/cambridge-0058-framework-base-2026-12-15.json`
- `canonical/crosswalk/a11-ts1-crosswalk-2026-12-15.json`
- `canonical/tranche-packages/package-<family>-tranche-2026-12-15.json` (all 13 packages)
- `canonical/families/13_canonical_families.json`
- `canonical/schemas/atomic_skills_bank_entry.schema.json`
- `canonical/schemas/master-schema-controller.schema.json`
- `canonical/schemas/living-file-delivery-state.schema.json`
- `canonical/schemas/cross-tier-key-map.json`
- `containers/manifest.json` and a representative container record

The inventory is a measured discovery artifact, not an executed validation report. No repository files were rewritten by this inventory.


### D-05 — Year 10 chunk under the `scsa_y1_9` directory

The recursive tree contains `canonical/scsa_y1_9/y10/` with 42 files, alongside y1 through y9. The directory name implies a Years 1–9 scope, while the presence of a y10 chunk implies either a wider scope, a misplaced chunk, or a legacy naming boundary. The chunk's own index and source records must determine its intended authority and scope; do not relocate or rename it during discovery.

# Atomic Taxonomy — File-System and Labeling Standard

**Status:** Cutover design baseline — not yet applied to the production tree  
**Date:** 2026-12-18  
**Working branch:** atomic-taxonomy-cutover  
**Scope:** Atomic Estate, workshop, mathematics, and future subject estates

## 1. Decision

Replace the existing mixed, duplicated, grade-sharded file organization with one object-first structure governed by Atomic Taxonomy.

This is a single cutover. The target structure is built and validated on a working branch; the production tree is switched once the complete migration passes. There will be no long-lived dual structure and no gradual folder-by-folder adoption.

The pre-cutover snapshot branches are recovery points. They are not the target architecture.

## 2. Core design rules

1. **Identity is permanent; location is not.** Moving or reclassifying a file never changes its permanent object identity.
2. **Atom-only identity.** An Atom has exactly one canonical Atom ID. No parallel skill ID, node ID, title key, or duplicate registry identity is permitted.
3. **Framework codes are not Atom IDs.** Cambridge, SCSA/WACE, examination, grade, and syllabus codes are mapping targets or source references. They do not become Atom identity.
4. **Containers are not Atoms.** A container has its own container identity and references Atom IDs. A container must never reuse an Atom ID or curriculum code as its identity.
5. **Canonical is a governance state, not a folder name.** The canonical/ directory is eliminated as a structural organizing principle.
6. **Grade is placement metadata, not an Atom storage address.** Year, grade, stage, semester, and examination level belong in explicit placement or framework-mapping records, not in the Atom's permanent path.
7. **Classification is orthogonal.** Subject, domain, family, concept, language, pedagogical role, standing, and rights status are metadata dimensions—not a concatenated filename.
8. **One authoritative object record.** Mirrors and hand-maintained duplicate copies are eliminated after references and hashes have been reconciled. Generated indexes are rebuilt from authoritative records.
9. **No forced classification.** Unresolved, ambiguous, rights-unclear, duplicate, and conflicting material is retained in a controlled quarantine with evidence and disposition.
10. **Hash integrity is not rights clearance.** SHA-256 proves byte identity, not permission to ingest, adapt, or publish.

## 3. Target repository layout

The same top-level object model applies across all subjects. A repository may contain only the domains relevant to its purpose, but it must not invent a different identity model.

    /
    ├── README.md
    ├── taxonomy/
    │   ├── classification.schema.json
    │   ├── object-types.schema.json
    │   └── controlled-vocabularies/
    ├── sources/
    │   └── <subject>/<collection>/<source_id>/
    │       ├── source.json
    │       ├── originals/
    │       ├── extracts/
    │       └── evidence/
    ├── substrates/
    │   └── <subject>/<domain>/<substrate_id>/
    │       ├── substrate.json
    │       └── content/
    ├── atoms/
    │   └── <subject>/<domain>/<family>/<ATOM-ID>.md
    ├── containers/
    │   └── <subject>/<purpose>/<container_id>/
    │       ├── container.json
    │       └── content.md
    ├── assemblies/
    │   └── <subject>/<product>/<assembly_id>/
    │       ├── assembly.json
    │       └── content/
    ├── assessments/
    │   └── <subject>/<instrument_id>/
    ├── evidence/
    │   ├── objective-outcomes/
    │   ├── voice-coaching/
    │   └── review-records/
    ├── production/
    │   └── <factory>/<batch_id>/
    │       ├── batch.json
    │       ├── inputs/
    │       └── outputs/
    ├── distribution/
    │   └── <channel>/<release_id>/
    ├── governance/
    │   ├── schemas/
    │   ├── policies/
    │   ├── registries/
    │   ├── audit/
    │   └── exceptions/
    ├── indexes/
    │   └── generated/
    └── quarantine/
        └── <reason>/<quarantine_id>/

### What the folders mean

- **sources/** — acquired originals and source-level provenance, edition, locator, rights, and hash records.
- **substrates/** — source-derived, independently reusable bodies of knowledge that can support multiple Atoms.
- **atoms/** — the single authoritative reusable knowledge units.
- **containers/** — structured teaching/intervention packages that compose Atoms; they are not subject-grade filing cabinets.
- **assemblies/** — lessons, units, courses, teacher guides, student materials, and other compositions.
- **assessments/** and **evidence/** — instruments and learner evidence, kept separate from knowledge identity.
- **production/** — owned voice/video/content factory inputs, batch records, outputs, and provenance.
- **distribution/** — versioned publication and channel-specific release packages.
- **governance/** — contracts, controlled vocabularies, policies, registries, exceptions, and audit controls.
- **indexes/generated/** — disposable deterministic indexes; never an independent source of identity.
- **quarantine/** — retained material that is not yet eligible for canonical classification or release.

## 4. File and label rules

### Atom files

The filename is the canonical Atom ID only:

    atoms/<subject>/<domain>/<family>/<ATOM-ID>.md

Do not encode grade, band, family, standing, language, curriculum code, title, or status into the filename. Those values are validated metadata.

The current filename pattern atom--<band>--<family>--<standing>--<id>.md is retired at cutover. Existing Atom IDs are preserved exactly; this change does not authorize minting replacement Atom IDs.

### Container records

Each container receives a permanent container_id from the container registry. The ID is distinct from every Atom ID and every framework code. The container filename is container.json; its human-readable title and classifications live in the record.

A container record must declare:
- container_id and schema version;
- subject, domain, purpose, and family classifications;
- referenced Atom IDs and their roles/order;
- source/substrate references;
- framework and grade/stage placements, where applicable;
- content hash and version;
- standing (draft, review, approved, retired, quarantined);
- rights/provenance and review evidence.

The container body is stored separately as content.md or a typed content asset. A container may reference many Atoms; it cannot redefine their identity.

### Source and substrate labels

Source IDs and substrate IDs are distinct namespaces. A source record identifies the acquired work/edition/object. A substrate record identifies a reusable extracted or authored knowledge body and points back to its source evidence. Neither can be mistaken for an Atom ID.

### Classification vocabulary

Classification fields are structured, independently validated dimensions:

- subject
- domain
- family
- concept
- pedagogical_role
- language
- standing
- rights_status
- framework_placements[]

A grade or standard code is a relationship/placement, not a taxonomy root. Multiple placements are allowed without duplicating the Atom.

## 5. Known structural defects the cutover must resolve

The 2026-12-18 repository inventory found the following in mikehosley/atomic-estate:

- 7,663 Git tree entries.
- 6,669 entries under canonical/, including 642 under canonical/atoms/.
- 511 entries under the separate atoms/ tree.
- 384 entries under containers/.
- 6 catalogue files and 6 index files at the inspected baseline.

The current tree has multiple storage models at once: canonical/atoms/, a separate atoms/ tree, grade/year-sharded folders, and container filenames that repeat grade/family/standing information.

The inspected atoms/year-01/elai/atom--year-01--elai--separable--wa1elai1.md carries id: WA1ELAI1, and its corresponding container also carries id: WA1ELAI1; that value is a curriculum code, not a canonical Atom ID. Treat this as a legacy identity-label collision and classification defect, not proof that the current Atom registry contains a duplicate canonical ID. The current registry reports 1,022 unique Atom IDs across 1,022 records, with 368 source-native Markdown records, 29 canonical Year 10 Markdown records, 275 verified Year 1–9 Markdown mirrors, and 627 structured lexical JSON records. It also records two unresolved same-ID Year 10 rebuild conflicts (WA10ELAW1(a) and WA10ELAW1(b)). The migration must preserve these facts and reconcile every legacy code-labelled record against the authoritative Atom registry and source evidence; do not auto-mint or guess replacement Atom IDs.

The current architecture also contains a documented discrepancy: the Atom schema describes ASB-PACKET-1 as carried by every canonical record, but the schema's top-level required list does not require packet_header. This must be resolved against actual record population and validators before the new schema is finalized.

## 6. Cutover mapping requirements

Every existing file receives one migration disposition:

- MOVE_AS_SOURCE
- MOVE_AS_SUBSTRATE
- MOVE_AS_ATOM
- MOVE_AS_CONTAINER
- MOVE_AS_ASSEMBLY
- MOVE_AS_EVIDENCE
- MOVE_AS_PRODUCTION_ASSET
- MOVE_AS_GOVERNANCE
- REBUILD_AS_GENERATED_INDEX
- MERGE_DUPLICATE_AFTER_HASH_MATCH
- SUPERSEDE_WITH_LINEAGE
- QUARANTINE_UNRESOLVED
- EXCLUDE_WITH_RECORDED_REASON

The migration ledger must include repository, old path, old blob SHA, byte size where available, detected IDs, proposed object type, proposed new path, classification evidence, rights state, duplicate group, disposition, and validation result.

No path is changed until:
- every source file is accounted for;
- every Atom ID is reconciled against the authoritative registry;
- every container ID is distinct and resolvable;
- all framework codes are separated from object identities;
- all cross-references resolve or are explicitly recorded as open;
- duplicate content has been hash-compared;
- rights status is retained;
- generated indexes rebuild deterministically.

## 7. One-shot cutover protocol

1. Complete full-tree inventories and hash manifests for all in-scope repositories.
2. Build the complete old-path → new-path migration ledger.
3. Build the target tree on the cutover branch; do not edit production paths in place.
4. Run ID uniqueness, schema, reference, rights, hash, and generated-index checks.
5. Produce a signed cutover manifest that records source commits, tree hashes, migration-tool version, and validation results.
6. Replace the production tree in one cutover commit (or one coordinated set of repository cutover commits).
7. Keep the snapshot branches and source commits as immutable recovery points.
8. After cutover, reject old path and label patterns in CI. No permanent compatibility tree or dual-write system.

A failed gate blocks the cutover. It does not trigger a partial production migration.

## 8. Current execution status

- [x] Snapshot branches created in all three known repositories.
- [x] Initial tree inventories collected for all three repositories.
- [x] Existing Atomic Estate architecture and representative Atom/container records inspected.
- [x] Target object-first layout and naming rules drafted.
- [ ] Full path-level and blob-hash inventories generated.
- [ ] Canonical Atom identity conflicts reconciled.
- [ ] Container registry and permanent container IDs generated.
- [ ] Cross-repository references and shared assets reconciled.
- [ ] Target tree and deterministic migration tooling built.
- [ ] Full validation suite passed.
- [ ] One-shot production cutover executed.

## 9. Authority and scope boundary

This standard is the proposed Atomic Taxonomy file-system contract. The current working copy is held on the Atomic Estate cutover branch because the Atomic Taxonomy control-plane repository's exact GitHub identity is not yet resolvable through the connected GitHub account. Do not represent this branch as the Atomic Taxonomy control-plane repository.

No production file has been renamed, moved, deleted, or overwritten by this design commit.


### Container identity namespace — applied initial allocation

- Permanent container IDs use the `CTN-` namespace (for example, `CTN-000001`).
- The `id` field on a container record is the permanent CTN identity.
- The prior identifier is retained in `legacy_id`; the original `source_container_id` remains unchanged as source provenance.
- Curriculum codes and Atom IDs are not changed to resolve legacy label overlap.
- Every legacy alias is typed. A matching string does not establish whether a reference denotes an Atom, a curriculum code, or a container.
- Initial IDs are assigned once from lexicographic path order and recorded in `taxonomy/registries/container-identity-registry-v1.json`. The registry is authoritative. Never renumber existing IDs when new containers are added.
- The initial allocation covers 256 existing containers. New containers receive the next unused CTN ID through a controlled registry update, never by regenerating the sequence.

# Version 2.0 — Seven-Entity Mapping and Migration Plan

**Status:** Phase 1 discovery artifact; proposed mapping, not an implementation contract  
**Baseline:** `main` at `b504a1984393346b826d533a2caee8366cef19b2` (16 December 2026)  
**Working branch:** `v2-governance-mapping`  
**Purpose:** Map the Version 2.0 governance model onto the existing Atomic Estate without replacing, flattening, or silently reinterpreting the published estate.

## 1. Governing decision

The existing repository remains the authoritative, read-only baseline during discovery and mapping. Version 2.0 is an integration and governance layer around the estate, not a replacement for it.

The existing atom → block → container model remains valid. The new seven-entity model adds explicit records for standards, instructional transformations, student-facing derivatives, assessment evidence, teacher-controlled lesson assemblies, and audit/accountability. It must not collapse these distinct concerns into a generic atom or a single lesson record.

No migration, renumbering, mass rewrite, or change to `main` is authorised by this document.

## 2. Seven entities and their mapping

| V2 entity | Meaning / authority | Existing repository correspondence | Mapping disposition |
|---|---|---|---|
| **1. Curriculum Standard** | A versioned external authority: framework, syllabus, objective, outcome, or code, with jurisdiction and effective/version dates. | `canonical/spine/`, `canonical/crosswalk/`, `canonical/scsa_y1_9/`, `canonical/scsa_g10_12/`; Cambridge mappings embedded in canonical atom records; coverage and verification reports in `docs/`. | Preserve each authority as a distinct namespace and version. ACARA, SCSA, Cambridge, and other authorities are not interchangeable. A mapping edge must identify the exact authority version and objective/code. |
| **2. Canonical Atom** | The authoritative, smallest teachable knowledge/skill unit. | `canonical/atoms/` (JSON families); `atoms/` (Markdown records); `canonical/schemas/atomic_skills_bank_entry.schema.json`; family and tranche manifests. | Preserve native record forms and native validation. Canonical ID/URI is immutable and outranks path, filename, band, family, or standing. Existing atom IDs are not regenerated during refactoring. |
| **3. Teacher-Guide Atom** | An instructional-register unit: teacher-facing explanation, model, prompt, sequence, misconception handling, differentiation, voice/performance direction, or teaching move. It may reference canonical atoms but is not itself a canonical knowledge atom. | No complete, separately typed Teacher-Guide Atom register is established by the inspected repository tree. Existing atom couplers, containers, and teaching-oriented content may inform links, but must not be relabelled as teacher-guide records without evidence. | Introduce as a distinct entity and register. Give it its own stable ID, type-specific schema, provenance, version, and links to standards and canonical atoms. The teacher guide is an authoritative instructional register, not merely a PDF export. |
| **4. Student-Facing Component** | A learner-facing rendering or derivative: explanation, example, task, text, worksheet item, prompt, or practice component. | Existing `containers/` texts and manifests; canonical atom payloads may supply source knowledge. No separate, comprehensive student-component register was established in the inspected tree. | Treat as a derived, versioned view with explicit source links and transformation/rendering provenance. Do not confuse a container (a grouping/packaging structure) with the student-facing component itself. |
| **5. Assessment & OCR Evidence** | Evidence records and decisions: rubric/version, source capture/OCR, correction, judgement, moderation, and outcome. Evidence is append-only; later corrections or decisions add records rather than overwriting prior evidence. | No assessment/OCR evidence register was established in the inspected public repository tree. Public coverage reports and verification reports are not learner assessment records. | Keep learner-identifiable content and raw student work outside this public repository. The public estate may hold schemas, procedures, aggregate/non-identifying summaries, and opaque evidence references only. Separate OCR output, correction, rubric, judgement, moderation, and outcome records. |
| **6. Teacher-Created Lesson Assembly** | A teacher-authored, versioned manifest that selects and orders instructional components for a particular lesson or sequence. The teacher remains the architect of the assembly. | Existing atom/block/container model, `containers/` and manifests, and packet sequence/coupler fields provide reusable substrate and ordering information. No distinct teacher-owned assembly register was established by the inspected tree. | Add a separate assembly manifest. It references (does not copy or own) canonical atoms, teacher-guide atoms, student-facing components, standards, and assessment plans. Pin component IDs and versions, order, configuration, renderer/build version, and content hashes. Teacher edits create a new assembly version. |
| **7. Accreditation & Audit Record** | An independently protected, append-only record of provenance, validation, delivery, acknowledgement, assessment, moderation, outcomes, approvals, and release decisions. | Existing `docs/` verification/coverage reports, packet integrity hashes, catalogue/index rebuild records, and repository commit history. These are useful evidence sources but do not yet constitute one complete independent audit ledger. | Preserve source reports as evidence; add an independent audit ledger and protected chain-head checkpoint. Do not treat a mutable branch, commit history, or a report stored beside the data it audits as the sole independent audit control. |

## 3. Existing estate: preserve and map, do not flatten

The inspected repository has distinct structures that must retain their native identity:

- `atoms/`: Markdown atom records, including separation-standing in filenames.
- `canonical/atoms/`: canonical JSON atom records, including Cambridge K–6 and other canonical families.
- `canonical/schemas/`: current record and controller schemas.
- `canonical/families/` and `canonical/tranche-packages/`: family definitions and construction manifests.
- `canonical/spine/`, `canonical/crosswalk/`, and jurisdiction-specific canonical directories: standards and mapping substrate.
- `containers/`: container texts and their grouping/placement structure.
- `catalogue/` and `index/`: catalogue and retrieval/address surfaces.
- `docs/`: verification, coverage, reconciliation, and format specifications.

The current ASB packet specification (ASB-PACKET-1 / ASB-DELIVERY-1) remains a relevant contract for packet headers, couplers, sequence, priority, delivery acknowledgement, and research returns. Version 2.0 must compose with it rather than silently supersede it.

## 4. Identity and relationship rules

1. **Identity outranks location.** A canonical immutable ID/URI is the primary identity. A path, filename, band, family, or standing is an address or classification, not the identity.
2. **No generic ID fallback.** Adapters must use each native type's declared identifier. Missing or ambiguous identity is an error, not an invitation to infer.
3. **Native adapters.** Markdown atoms, canonical JSON atoms, curriculum records, teacher-guide atoms, student components, assemblies, evidence, and audit records require type-aware adapters and validators. Do not force all records through one generic schema.
4. **References are typed.** A relationship must state its source entity type, source ID, relation, target entity type, target ID, and (where relevant) authority/version or component version.
5. **Preserve order.** Ordered lists and manifests retain source order. Do not alphabetise or normalise sequence-bearing data unless the source specification explicitly requires it.
6. **No destructive normalisation.** Original payloads, source paths, hashes, and provenance remain recoverable. A mapped view is not a replacement for its source record.
7. **Teacher agency.** Teachers choose and order instructional components within the rules of the relevant standards and school programme. The system validates and explains; it does not silently author or override the teacher's assembly.

## 5. Cross-entity relationship model

The following are relationship classes, not a new universal record format:

- Curriculum Standard **defines** objectives and requirements.
- Canonical Atom **maps_to** one or more versioned standard objectives, with the exact coverage standing and evidence.
- Teacher-Guide Atom **teaches**, **models**, **prompts**, or **scaffolds** one or more canonical atoms and may cite standard objectives.
- Student-Facing Component **renders_or_practises** selected knowledge/skills and references its source atoms and teacher-guide design where appropriate.
- Teacher-Created Lesson Assembly **selects_and_orders** teacher-guide atoms and student-facing components, and records intended canonical coverage and standards alignment.
- Assessment & OCR Evidence **observes_or_records** learner performance against a versioned rubric or criterion and links to the delivered assembly/component by opaque IDs.
- Accreditation & Audit Record **attests_to** versions, hashes, validation results, delivery events, evidence transitions, moderation, and release decisions.

The existing atom → block → container relations remain intact. A block can be reused by a lesson assembly; a container can package components; neither becomes synonymous with a teacher assembly.

## 6. Validation and status semantics

Validation is read-only: it reports and does not repair source records.

- **ERROR**: invalid identity, schema violation, broken required reference, hash mismatch, prohibited data exposure, or other correctness failure. Exit code 1.
- **WARNING**: incomplete or non-blocking condition that must remain visible. Exit code 0.
- **BLOCKER**: governance, safety, privacy, or release condition that prevents the requested operation. Exit code 2.

A repository-specific result is not marked **VERIFIED** unless the exact check has been executed against the relevant repository state and its evidence is retained. A proposed schema, plan, or code review is not an executed validation.

## 7. Audit, privacy, and event separation

- Hash canonical JSON using the declared canonical serialisation rules; pin hashes for assembly components and build configuration.
- Maintain an independent protected audit chain-head checkpoint, not solely a mutable in-repository ledger.
- Record delivery, acknowledgement, assessment, moderation, and outcomes as separate events. Delivery is not mastery; acknowledgement is not attainment.
- Keep identifiable student data, raw student work, voice recordings, and sensitive learner records outside this public repository. Public records use opaque references and non-identifying metadata only.
- Preserve prior OCR output, corrections, rubric versions, judgements, moderation decisions, and outcomes as separately addressable records. Do not overwrite the history.

## 8. Phase 1 discovery tasks and acceptance criteria

| Task | Required output | Acceptance condition |
|---|---|---|
| Inventory all native record families | Path/extension/count inventory plus representative records and schemas | Counts derived from the complete repository tree; representative samples fetched from the named ref |
| Establish identity map | Type-specific ID/URI rules for every existing family | No generic `id` fallback; duplicate and missing IDs reported |
| Map standards layer | Authority/version/objective inventory and mapping-edge inventory | ACARA/SCSA/Cambridge remain distinct; every edge names its authority version |
| Map canonical knowledge layer | Markdown and JSON atom adapters and relation inventory | Both native forms preserved; ID continuity demonstrated |
| Map instructional layer | Teacher-guide register discovery and gap statement | No inferred records; missing register explicitly reported |
| Map student-facing layer | Component/derivative inventory and provenance requirements | Containers remain distinct from components |
| Map assembly layer | Current manifest patterns and proposed teacher-owned assembly contract | Ordered selections and hashes are representable without copying source payloads |
| Map evidence and audit layers | Existing report inventory, privacy boundary, event model, independent checkpoint design | Learner data excluded; event types remain separate |
| Validation plan | Type-aware validator matrix and test fixtures | Read-only; ERROR/WARNING/BLOCKER semantics implemented and tested before claiming VERIFIED |

## 9. Explicit non-goals for this phase

- Do not rewrite or renumber the 6,554 existing files.
- Do not replace Markdown atom records with JSON or JSON records with Markdown.
- Do not merge curriculum authorities into a single undifferentiated framework.
- Do not convert containers into lessons or lesson assemblies.
- Do not place identifiable student data in the public repository.
- Do not edit `main`, change published terms, or claim execution evidence that has not been produced.

## 10. Discovery snapshot

The repository tree was fetched recursively from the `main` commit recorded above. GitHub returned `truncated=false`, with 7,576 tree entries: 6,554 files and 1,022 directories. The file inventory contained 5,824 Markdown files, 729 JSON files, and one extensionless file. These are tree counts, not a semantic count of atoms, components, or records.

The branch `v2-governance-mapping` was created from `main` for this work. This document is the first mapping artifact; it does not alter `main`.


## 11. Phase 1 discovery addendum — verified repository structures

**Inspection ref:** `v2-governance-mapping` at the time of this addendum. The findings below are based on GitHub directory and file reads; they are not claims that validators or build scripts were executed.

### 11.1 Native record families confirmed

- `atoms/` is not one homogeneous folder. Its visible subdivisions include year-level collections, Grade 10 and senior collections, Grade 11–12 collections, senior-examination records, and a deep-harvest area split by knowledge kind (grammar analysis, lexis, phonetics, reader sequence, rhetoric/composition, spelling/vocabulary, and usage/style).
- The Markdown atom example at `atoms/grade-10/sentence-components/...` declares native frontmatter fields including `id`, `parent`, `level`, `family`, `mode`, `mode_basis`, `separation`, and `catalogue_source`. Its body also carries statement, characteristics, load-bearing relations, separation rationale, voice, and address. This is a native record form and must not be inferred from its filename alone.
- A senior-examination atom uses a different identifier and parent convention (`INT-IELTS-EXAM1` / `INT-IELTS-EXAM`). This confirms that identity adapters must be family-aware; a single filename parser or generic ID fallback is unsafe.
- `canonical/atoms/cambridge_k6/<FAMILY>/` contains JSON records named with the canonical `ATOM-<FAMILY>-<NNNNNN>` pattern. These records are governed by a separate JSON schema and ASB packet header. Markdown atom IDs and canonical JSON atom IDs are therefore not interchangeable by assumption.
- `canonical/families/13_canonical_families.json` defines 13 canonical families. Family labels include house labels that are explicitly flagged in the data; the family name must not be treated as proof of a single official Cambridge strand.
- `canonical/scsa_g10_12/` is split by grade (G10, G11, G12), with indexes, record areas, leftovers, and verification files. The SCSA standards layer is already substantially structured and should be mapped as versioned authority records rather than recreated.
- `canonical/schemas/` includes the canonical atom schema, master schema controller schema/configuration, cross-tier key map, and living-file delivery-state schema. The canonical atom schema requires `atom_id` in its own format and a packet header with verification, rests-on, sequence, priority, and review-by fields.

### 11.2 Containers and learner-delivery evidence

- `containers/README.md` states that the container texts were migrated from live Google Docs and describes the Google Docs bank as the source rule. It distinguishes remedial container texts, Year 10 draft containers, IELTS intake parent records, and historical placement gaps.
- `containers/manifest.json` contains 256 register entries: 248 remedial containers, 3 Year 10 completion containers marked DRAFT, and 5 IELTS intake parent records marked DRAFT. Its `files_written` value is 252. The 18 semester volumes report 246 live segments. These are different measures and must not be collapsed into one count.
- The README's population sentence says 248 + 1 + 5 = 254, while the current manifest reports 248 + 3 + 5 = 256. The README and manifest are therefore not numerically aligned. This is a documented reconciliation issue, not permission to silently edit either source during discovery.
- The manifest preserves two historical GAP descriptions for WA5ELAP2 and WA6ELAP2 and records their 16 December placement resolution. It also records a fold-back note for WA5ELAP2, WA6ELAP2, WA10ELYC3, and WA10ELYC4. Historical gap text and later resolution must both remain visible.
- `canonical/schemas/living-file-delivery-state.schema.json` already defines an `ASB-DELIVERY-1` delivery/acknowledgement axis, separate from attainment. It specifies opaque learner and evidence references and prohibits names, learner free text, and learner content in that ledger. This is an existing part of Entity 5's adjacent evidence lifecycle and Entity 7's audit trail; it does **not** establish that a full assessment/OCR evidence register, rubric register, moderation register, or outcome register exists in this public repository.
- The delivery schema describes an implementation at `ingestion/living_file.py`, but an `ingestion/` directory is not present in the inspected repository root. The referenced implementation is therefore not verified as repository-resident or executable from this checkout.

### 11.3 Repository visibility boundary

The inspected repository root contains `NOTICE`, `README.md`, `README.ar.md`, `atoms/`, `canonical/`, `catalogue/`, `containers/`, `docs/`, and `index/`. The root does not expose the referenced `hidden_files/`, `ingestion/`, or `estate-tools/` directories. References in documentation to local scripts or desk files must be treated as external provenance pointers until those artifacts are independently supplied or found in an accessible repository ref.

### 11.4 Revised mapping implications

1. Entity 1 (Curriculum Standard) has substantial existing standards, crosswalk, index, and verification substrate. The next task is to inventory authority/version/objective records and their exact mapping fields.
2. Entity 2 (Canonical Atom) has at least two materially different native record families: Markdown instructional/skills atoms and canonical JSON ASB atoms. Their identifiers and schemas must remain distinct unless an explicit, evidenced crosswalk connects them.
3. Entity 4 (Student-Facing Component) cannot be equated with Entity 3 (Teacher-Guide Atom) or with containers. The existing container register is a packaging/source structure; its contents need separate semantic classification before any component mapping.
4. Entity 5 (Assessment & OCR Evidence) is partially adjacent to an existing delivery/acknowledgement schema, but the assessment/OCR, correction, rubric, judgement, moderation, and outcome registers remain unestablished in the inspected public tree.
5. Entity 7 (Accreditation & Audit Record) can reuse packet verification hashes, delivery histories, schema/coverage verification reports, and commit provenance as evidence inputs, but no unified independent audit ledger or protected external chain-head was found in the inspected root.
6. The public repository is not a complete executable checkout of every script referenced by its documentation. Implementation claims must distinguish repository-resident artifacts from external/local desk references.

### 11.5 Immediate next discovery work

- Build a type-aware inventory from the complete Git tree, grouping by native path family and extracting only declared native identifiers and schema versions.
- Inspect representative canonical JSON atoms, SCSA objective records, crosswalk records, and tranche packages to identify actual fields and relation semantics.
- Reconcile the container README/manifest count discrepancy as a finding; do not rewrite the source manifest or README until the owner approves a specific correction.
- Search the complete accessible tree for assessment, OCR, rubric, moderation, teacher-guide, and lesson-assembly artifacts before declaring those registers absent.
- Produce a native identity matrix and relation matrix before writing adapters or validators.

# Atomic Estate 2.0 — Accretive Content Aggregation Implementation Contract

**Status:** Development-branch implementation contract; not approved for merge to `main`  
**Branch:** `v2-accretive-content-aggregation`  
**Base:** `v2-governance-mapping`  
**Purpose:** Add durable source provenance, typed connectivity, and teacher-controlled assembly without replacing or flattening the existing instructional estate.

## 1. Governing rule: accretion, not replacement

Version 2.0 is an additive integration layer. Existing records remain authoritative in their native registers and retain their native identities, schemas, paths, order, and validation rules.

This contract does **not** replace the existing seven-entity governance model documented in `docs/v2-entity-mapping-and-migration-plan.md`. The four records introduced here—Substrate, Anchor, Atom, and Edge—provide source registration, provenance coordinates, instructional extraction, and typed connectivity. They do not erase distinctions among:

1. Curriculum Standard
2. Canonical Atom
3. Teacher-Guide Atom
4. Student-Facing Component
5. Assessment & OCR Evidence
6. Teacher-Created Lesson Assembly
7. Accreditation & Audit Record

The terms overlap at the conceptual level but are not interchangeable record types. The new V2 `atom` register implements the teacher-guide instructional-atom layer; it does not re-key the existing canonical Skills Bank atom register. In particular, a canonical Skills Bank atom must not be silently reclassified as a teacher-guide atom, student component, or assessment evidence.

## 2. The four core records

| Record | Responsibility | Identity rule |
|---|---|---|
| Substrate | Immutable physical source snapshot; publication identity, edition, binary hash, storage and rights metadata | New immutable `sub_...` for each changed binary snapshot |
| Anchor | Coordinate pointer into one exact substrate snapshot and extraction text basis | Stable `anc_...` tied to `substrate_id` and `substrate_sha256` |
| Atom | Recovered, independently addressable instructional element | Stable `atm_...`; classification changes do not regenerate identity |
| Edge | One typed, directed relationship with its own provenance, conditions and validation standing | Stable `edg_...`; one joint type per edge |

The source binary is never consumed or rewritten by extraction. An atom is a recoverable representation, not a replacement for its substrate.

## 3. Entity endpoint compatibility

The initially approved endpoint set is `atom`, `standard`, `scope`, `substrate`, and `manifest`. Repository discovery establishes additional authoritative registers that must remain distinct. To avoid a future graph migration, the implementation schema provides explicit extension endpoint types:

- `canonical_atom` (preserves existing native Skills Bank atom IDs)
- `native_standard` (preserves authority-native standard codes)
- `student_component`
- `assessment_evidence`
- `audit_record`

These extensions preserve the seven-entity model. They do not make every entity an atom. New V2 teacher-guide instructional atoms use the `atom` endpoint type and `atm_...` IDs. Existing Skills Bank records retain their native IDs and use the separate `canonical_atom` endpoint type. Student-facing components, assessment evidence, and audit records retain their own endpoint types.

A type-to-ID prefix rule and a registry-resolution check are both mandatory. Schema-valid prefixes do not prove that a referenced record exists.

## 4. Typed relationship registry

The relationship registry is authoritative for:
- allowed source and target entity types;
- edge direction;
- symmetry and canonical endpoint ordering;
- whether a relationship participates in DAG cycle detection;
- runtime conditions and validation requirements.

An edge must match exactly one registry row. The same two endpoints may have multiple edges only when their relationship types differ. Symmetric relationships are stored once using canonical endpoint ordering.

The initial relationship matrix supplied for the five core endpoint types is retained. Additional rows are explicitly marked as extensions for the existing seven-entity registers. No unregistered relationship is valid.

## 5. Provenance and coordinate rules

- Each substrate record identifies an immutable file snapshot by SHA-256.
- Each anchor points to one substrate ID and repeats the expected substrate hash.
- Anchor locations identify page range and extraction sequence, with optional structural, tabular, footnote, character-span, and spatial coordinates.
- Character offsets use `normalized_utf8_v1`: NFC-normalized UTF-8 text produced by a pinned extractor/parser version.
- Atom provenance references an anchor and may narrow it with a `sub_span`.
- Each extracted excerpt has its own `text_sha256`; it is not interchangeable with the substrate binary hash.
- The extractor tool, version, and reproducible artifact URI are retained.
- When OCR or parser versions change, old anchors remain valid against their original extraction artifact. Re-extraction creates new evidence; it does not silently move old coordinates.

## 6. Identity and classification history

An atom ID is assigned once and remains stable through classification changes. Every classification change is append-only and records the previous type, new type, actor, timestamp, and reason. Record versions increase monotonically. Native source text, normalized text, and classification metadata must remain distinguishable.

Atom splitting follows the single-instructional-move rule only when the resulting pieces retain independent instructional meaning. Multiple atoms may point to one paragraph anchor with distinct sub-spans. The complete source paragraph remains recoverable.

## 7. Edge and hook semantics

Every edge has exactly one `joint_type`, a typed source, a typed target, edge-level provenance, validation status, and a hook. An atom has no embedded relationship list.

Hook conditions use strict AND semantics. Missing or unknown condition values make a hook dormant. Conflicting applicable rules produce a conflict warning. Lesson-manifest overrides may change runtime inclusion for dormant or conflicting hooks, but may not bypass schema, endpoint, relationship-compatibility, hash, or cycle failures.

The evaluation log records included, dormant, conflict-warning, and teacher-overridden decisions. The teacher controls lesson assembly; the teacher does not override graph integrity.

## 8. Manifest authority

A lesson manifest selects and orders references to existing instructional components. It does not duplicate their canonical content. It records context, delivery role, sequence, optional duration/adaptation, overrides, and assembly provenance.

Two manifests may reference the same atom ID in different positions or delivery roles. The atom remains one record with one provenance chain.

## 9. Acceptance gates

A vertical slice must pass all of the following before it is considered proven:

1. **Provenance reconstruction:** resolve atom → provenance reference → anchor → exact substrate snapshot and verify both binary and excerpt hashes.
2. **Relationship integrity:** resolve every typed endpoint, enforce relationship compatibility, reject dangling references, detect configured DAG cycles, and reject duplicate reverse symmetric edges.
3. **Instructional reconstruction:** starting from one versioned standard, retrieve the linked rationale, teaching instruction, and assessment criterion without copying or conflating their source records.
4. **Distribution:** assemble two distinct manifests from the same atom IDs with different delivery roles; prove atom identity and provenance hashes remain identical.

JSON Schema validation is necessary but not sufficient. Registry resolution, graph integrity, runtime conditions, hashes, and reconstruction require executable tests.

## 10. Repository implementation boundary

The first implementation commits only schemas, registries, validation code, test fixtures, and documentation under the V2 development namespace. It does not rewrite `atoms/`, `canonical/`, `containers/`, `catalogue/`, `index/`, or published records.

No synthetic record is represented as a real teacher-guide extraction. The first real vertical slice must wait for an actual teacher-guide source file and its rights/provenance details.

## 11. Development and release policy

- Work only on `v2-accretive-content-aggregation`.
- Treat `main` and existing source records as read-only.
- Keep changes small, auditable, and additive.
- Record test commands, exact inputs, commit SHA, counts, and failures.
- Do not label a test VERIFIED unless it has actually run against the stated inputs.
- Merge only after owner review and successful vertical-slice acceptance.

## 12. First accretive aggregation pass

The first machine-generated native identity index is intentionally non-destructive:

- It reads the 627-file Cambridge K–6 canonical JSON atom register under `canonical/atoms/cambridge_k6/` (the count is measured at run time, not hard-coded).
- It reads the WA load-bearing spine and Cambridge 0058 framework base as authoritative native-standard sources.
- It records native atom IDs and namespaced standard IDs without changing their source records.
- It hashes every source file included in the index and pins the source commit.
- CI retains the generated index as a workflow artifact; the generated file is not committed back into the source estate by automation.

The first pass does not yet index Markdown atom families, senior lesson occurrences, teacher-guide source volumes, or learner assessment evidence. Those require their own native adapters and must be added as separate, attributable passes. The current index is a measured first tranche, not a claim of complete estate coverage.

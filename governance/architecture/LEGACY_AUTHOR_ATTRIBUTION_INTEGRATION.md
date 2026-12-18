# Legacy Author-Attribution System Integration

**Status:** Proposed preservation and integration contract; legacy source specification not yet located
**Version:** 0.1.0
**Reconciliation record:** REC-0021

## 1. Decision

The estate will preserve and reuse the existing historical author-attribution coding system. It is treated as a legacy intellectual asset and compatibility dependency, not replaced by a newly invented identifier scheme.

The original code values, namespace, syntax, semantics, assignment rules, and historical records must remain intact. Until the original specification and representative records are inspected, the code is opaque: implementations must store and transmit its exact observed value without parsing, normalizing, truncating, reassigning, or inferring meaning.

## 2. Separate identity domains

The following concepts must never be collapsed into one field:

| Domain | Purpose | Rule |
|---|---|---|
| Legacy author-attribution code | Historical author reference | Preserve exact code and original namespace/semantics. |
| Person or organization identity | Identifies an author/contributor | Use a stable person/organization reference where lawfully and safely available. |
| Attribution statement | States who created or contributed what | Preserve role, ordering, source wording, and evidence. |
| Snippet/Atom/Asset identity | Identifies the governed object or rendition | Keep its own stable typed ID; never derive it from an author code. |
| Rights and ownership | Records copyright holder, license, permissions, and restrictions | Attribution is not proof of ownership or permission. |
| Provenance and lineage | Records source, derivation, transformation, and review history | Preserve the chain of evidence independently of attribution. |

## 3. Granular application

Attribution is supported at the level where the evidence applies: source work, edition, chapter, page, Atom, snippet, Asset, media segment, message, or assembly.

A child snippet may inherit an attribution assertion from a parent only through an explicit, versioned inheritance rule. A local attribution may supplement or override inherited attribution only with evidence and an auditable reason. Do not assume every segment of a composite work has the same author.

Multiple contributors and roles are supported, including author, co-author, editor, translator, adapter, illustrator, narrator, performer, reviewer, and other declared roles. A role must not be inferred from a person's presence in production metadata.

## 4. Legacy compatibility requirements

- Retain the exact legacy code string as observed, including case, punctuation, leading zeroes, and spacing where the source format treats them as significant.
- Record the legacy system/namespace and source location.
- Preserve original source records and hashes before migration.
- Maintain a crosswalk from each legacy code to modern identity references; do not rewrite the original code.
- Permit unresolved, ambiguous, disputed, and retired codes without silently assigning a person.
- Never recycle a legacy code for a different person or entity.
- Do not expose private personal data merely because a legacy code resolves internally.
- Do not use the legacy author code as a snippet ID, Atom ID, Asset ID, packet ID, account credential, or authorization token.

## 5. Required evidence before semantic implementation

The following are not yet verified and must be recovered from the original system:

1. The authoritative specification or codebook.
2. The original code syntax and namespace.
3. Whether codes identify people, authoring entities, contributor roles, works, or a combination.
4. Assignment, uniqueness, reuse, retirement, and correction rules.
5. Historical examples with source context.
6. Any software or data tables that generate, resolve, or validate the codes.

Until these are found, only opaque preservation and reference are permitted. Do not create a replacement code generator or claim compatibility beyond exact storage and pass-through.

## 6. Snippet contract

Every persistent snippet must carry an attribution assessment state, even when the author is not yet known. The state distinguishes attributed, unattributed, unknown, and disputed cases. Where available, it references one or more attribution assertions and preserves the original legacy code in a dedicated legacy reference object.

Attribution evidence may be inherited from a source object, but the snippet record must make the inheritance explicit. A missing author is not permission to invent one.

## 7. Rights and publication gate

Attribution, copyright ownership, license, permission, and public-domain status are separate facts. Publication eligibility must be determined by rights evidence and applicable policy, not by the presence of an author code or attribution statement.

## 8. Migration sequence

1. Locate the original codebook, source software, and historical data.
2. Snapshot and hash source materials.
3. Inventory distinct codes and their observed contexts.
4. Reconstruct semantics from primary evidence; document uncertainty.
5. Build a read-only resolver and crosswalk.
6. Validate one representative sample against the original system.
7. Add dual-read support and migration tests.
8. Only then approve broader ingestion or conversion.

No bulk reassignment, normalization, or source rewrite is authorized by this contract.

## 9. Non-claims

This contract does not assert that the legacy system has already been located, that its semantics are known, that a resolver exists, or that any attribution mapping has been validated. It establishes preservation rules and the target integration boundary pending source recovery.

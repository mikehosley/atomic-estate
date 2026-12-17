# Webster Source-Layer Audit — Initial Pass

**Date:** 2026-12-17  
**Repository:** `mikehosley/atomic-estate`  
**Branch:** `audit/webster-source-layer-2026-12-17`  
**Status:** INITIAL INVENTORY COMPLETE — SOURCE ARTIFACT AND LDU CONTRACT REQUIRED  
**Scope:** Locate the Webster contribution in the current estate, distinguish it from adjacent dictionary authorities, and define a safe next pass without ingesting source text or changing canonical Atom identity.

## 1. Executive finding

The current repository does **not** contain a Webster source record, a Webster-named Atom, or an explicit Webster entry in the searchable repository tree.

The existing Deep-Harvest lexical-dictionaries tranche contains three method Atoms:

| Atom | Named authority | What it represents |
|---|---|---|
| DH34 | Samuel Johnson, *A Dictionary of the English Language* (1755) | Genus-and-difference definition, supported by illustrative quotation |
| DH35 | Walter W. Skeat, *An Etymological Dictionary of the English Language* (first ed. 1879–82; 1884 supplement) | Historical roots, cognates, and semantic development |
| DH36 | Charles Richardson, *A New Dictionary of the English Language* (1836–37) | Dated quotation evidence and sense ordering |

These are useful neighboring authorities, but **Johnson is not Webster**. DH34 must not be relabelled, retitled, or treated as a Webster extraction. DH35 and DH36 likewise remain their own authorities.

## 2. What the current estate establishes

- The Deep-Harvest catalogue describes a 40-Atom tranche across seven kinds, including three lexis/dictionaries Atoms.
- The catalogue states that the individual dictionary entries in Knowledge Bank sources KB 095–109 were retained as source feedstock and were not atomized in that tranche.
- DH34–DH36 each carry a bibliography, a source attribution, a separation statement, and load-bearing relationships.
- The repository's canonical identity rule remains one existing Atom ID per knowledge unit. No second Skill Node identity or parallel metadata identity is warranted.
- The global Atom registry and packet validation work are separate from source-layer acquisition. This audit does not alter either.

## 3. Webster-specific disposition

**Finding:** Webster is not yet represented in the inspected repository corpus.

**Do not infer:**
- which Webster edition or printing is the intended source;
- whether the intended authority is Noah Webster's 1828 dictionary, an earlier or later edition, or another Webster work;
- a Knowledge Bank identifier;
- page, entry, or column locators;
- a rights determination for a particular scan, transcription, editorial apparatus, or digital edition.

The underlying historical text may be public domain, but that does not automatically settle the rights status of a modern scan, transcription, annotations, database, or edition-specific editorial material. Rights must be attached to the exact source manifestation, not to the author's name alone.

## 4. Source-layer treatment — no ingestion

This pass intentionally does not copy dictionary entries, quotations, page images, or transcription into the repository.

When the authoritative source record is located, the source layer should register only verifiable bibliographic and rights metadata first:

- source identity and exact title;
- author/editor and edition/printing;
- publication date and imprint;
- authoritative source location and stable identifier;
- source manifestation type (original scan, facsimile, transcription, or edited digital text);
- locator scheme (page, column, entry, or stable section);
- checksum for the exact acquired file, where available;
- rights basis for the underlying text and separate rights status for the manifestation;
- acquisition and verification dates;
- known limitations, omissions, and edition differences.

No source-content ingestion is authorized by this audit.

## 5. LDU/common-denominator gate

The inspected repository contains Atom frontmatter and the current layer contract, but this pass did not find an adopted, machine-readable LDU field vocabulary that can safely be applied to every source and Atom.

Therefore:
- do not invent LDU field names or tag values;
- do not retrofit arbitrary tags into the 368 source-native Atoms;
- do not confuse a source descriptor, Atom classification, curriculum mapping, or lesson occurrence with an LDU;
- once the authoritative LDU schema is located, map its required elements to the existing Atom and source records using the existing Atom ID unchanged;
- record unknown, inapplicable, and unresolved values explicitly rather than filling them by guess.

The LDU contract should be tested against at least one source-native Atom, one structured lexical record, one curriculum-mapped Atom, and one lesson occurrence before corpus-wide application.

## 6. Quality assessment of the existing dictionary-method Atoms

DH34–DH36 provide a useful initial framework, but they are not a substitute for Webster-specific work.

The next substantive review should test each dictionary-method Atom for:
1. **Authority accuracy:** exact edition and claim trace to the named source.
2. **Method fidelity:** whether the distilled rule accurately represents the source's actual practice, not a later generalization.
3. **Separation:** original wording and protected editorial matter are not reproduced.
4. **Evidence:** representative claims can be checked against exact source locators.
5. **Coverage:** definition, sense division, usage labels, etymology, pronunciation, spelling variants, quotations, dated evidence, and cross-reference practices are treated as distinct methods where the source supports them.
6. **Load-bearing integrity:** dependencies point to existing Atom IDs and express real conceptual dependencies, not merely bibliographic adjacency.
7. **Pedagogical transfer:** any proposed classroom use is distinguished from historical description and from a curriculum alignment claim.

A claim that a dictionary method is universal, inherited, or foundational requires evidence beyond the fact that a later dictionary resembles an earlier one.

## 7. Immediate next actions

1. Locate the exact Webster source record in the authoritative Skills Bank / Knowledge Bank or Library.
2. Verify the intended edition and manifestation; record its source ID and rights basis.
3. Register source metadata and locators without copying the source text.
4. Retrieve the adopted LDU schema and tag vocabulary; do not create a competing standard.
5. Run a Webster-specific method extraction plan against the source's structure and editorial apparatus.
6. Create new Atoms only for separable, evidence-backed knowledge units; preserve all existing Atom IDs and relationships.
7. Add source and Atom validation to CI only after the metadata contract is grounded in the actual schema.

## 8. Explicit non-changes

- No existing Atom was renamed, rewritten, deleted, or re-identified.
- DH34 remains Johnson; DH35 remains Skeat; DH36 remains Richardson.
- No Webster entry or quotation was copied into the repository.
- No LDU tags were fabricated or applied.
- No curriculum equivalence or mapping was asserted.
- No packet headers were added to source-native Atoms.
- No production-release status was changed.

**Acceptance condition for the next pass:** the exact Webster source manifestation and the adopted LDU schema are both located and verified. Until then, this audit is a grounded inventory and a controlled hold, not a completed Webster extraction.

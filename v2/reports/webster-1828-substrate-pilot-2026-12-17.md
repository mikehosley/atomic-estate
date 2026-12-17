# Webster 1828 — substrate volume pilot: identification and tagging readiness

**Record date:** 2026-12-17  
**Project:** Atomic Estate 2.0  
**Repository:** `mikehosley/atomic-estate`  
**Working branch:** `v2/cambridge-overlay-scsa-extraction`  
**Pilot source identity:** Knowledge Bank KB 096 — Webster 1828  
**Current status:** IDENTIFIED; COMPONENT TAGGING NOT YET COMPLETE

## 1. Purpose and phase boundary

This record opens the Webster pilot under the approved sequence: tag each current substrate volume in its existing form before appending supplemental pages or constructing teacher guides.

This is an identification and readiness record, not a claim that the source volume has been re-ingested, fully extracted, or component-tagged. No source content has been changed, relocated, or supplemented.

## 2. Source identity established from existing project evidence

The existing dictionary-stratum accounting file, `canonical/supplemental/dictionaries/DICTIONARIES-STRATUM-LOG-2026-12-16.md`, identifies:

- **Knowledge Bank ID:** KB 096
- **Source:** Webster, 1828
- **Volume inspected in the prior pass:** Volume I
- **Recorded extent:** Volume I ends at the headword IVY and is marked “END OF VOL I”.
- **Prior search scope:** onomatopoeia; fewer/less rule; guide words; alphabetical apparatus; dissertation/preface.
- **Recorded prior result:** no onomatopoeia search result because O is in Volume II; no fewer/less rule statement found; no guide-word result; alphabetical apparatus/preface searched.
- **Known remainder:** Volume II was not opened in that pass.

The same accounting record distinguishes KB 096 Webster 1828 from KB 099 Webster's International 1890. These are separate source identities and must not be merged into one volume or edition record.

## 3. Initial tags — source-level only

| Field | Current value | Evidence / qualification |
|---|---|---|
| Source record ID | KB 096 | Existing dictionary-stratum log |
| Normalized title | Webster 1828 | Existing dictionary-stratum log; full title not yet verified |
| Author/editor | Not yet verified | Do not infer from short label |
| Edition / issue statement | 1828 (short label only) | Exact edition statement and imprint not yet verified |
| Volume | Volume I and Volume II are indicated | Only Volume I was opened in prior pass |
| Language | English (provisional) | Source identity; confirm from source front matter |
| Source class | Historical dictionary / reference work | Functional classification; schema mapping awaits adjudication |
| Source authority | Historical lexicographic reference; not a curriculum authority | Keep separate from Oxford, Cambridge and SCSA standards |
| Rights status | UNADJUDICATED | Do not infer public-domain status from age or online availability |
| Source snapshot / SHA-256 | NOT ESTABLISHED | No exact source file snapshot is recorded in this repository evidence |
| Page count / pagination | NOT ESTABLISHED | Do not substitute scan-page counts for printed pagination |
| Component inventory | NOT STARTED | Prior topical search is not a full inventory |
| Supplemental destinations | NONE CONFIRMED IN THIS RECORD | Preserve any future destination as a pointer; do not append yet |

## 4. Component tagging protocol for this volume

When the exact held source snapshot is available to the project workflow, tag every recoverable component in original sequence, including:

1. Front matter: title page, imprint, edition statements, preface, introduction, dissertation, editorial notes and pronunciation/key material.
2. Main dictionary matter: every headword/entry, sense division, definition, etymology, pronunciation, usage label, quotation, cross-reference and illustration.
3. Structural apparatus: alphabetical divisions, guide/catchwords, running heads, signatures, pagination, volume boundaries, appendices and indexes.
4. Supporting substrate: tables, plates, marginalia, footnotes, errata, advertisements or publisher matter bound into the source, and any scan/OCR artifacts needed to explain omissions or uncertainty.

Each component record must retain: source volume ID; stable component ID; original sequence; printed page and scan page separately where both exist; section/headword locator; component type; extracted-text hash; extraction method; confidence; source/edition provenance; and review status.

Do not collapse an entry's definition, etymology, usage label, quotation or cross-reference into one untraceable text block when the extraction format permits separate components. Do not silently repair OCR or normalize historical spelling in the preserved source layer. Any normalized reading belongs in a separate derived field with the original retained.

## 5. Known gaps and holds

- **Volume II:** explicitly outstanding. The earlier pass did not open it. Do not report KB 096 as a complete two-volume source.
- **Exact source file and identifier:** not present in the inspected GitHub evidence. The prior log records the Knowledge Bank key, but not a stable source-file identifier, download URL, or content hash in the passage examined.
- **Full title / imprint / editor attribution:** not independently verified from front matter.
- **Rights adjudication:** not established by this record. Keep the source held from downstream instructional distribution until the rights gate is satisfied.
- **Page and component counts:** unknown; do not invent counts.
- **OCR/extraction fidelity:** unknown; no page-by-page comparison has been completed.

## 6. Supplemental placement register

No supplemental page is appended by this pilot record. The prior dictionary-stratum log records bibliography attribution for KB 096 and reports selected negative search findings. It does not establish a confirmed supplemental-page destination for Webster 1828.

Any later candidate must be recorded separately with:
- source component anchor;
- target supplemental page / objective / lesson identifier;
- relationship classification (direct evidence, supporting context, near match, duplicate, or not applicable);
- reviewer decision and rationale.

A near match or contextual reference must never be promoted to direct coverage by keyword similarity alone.

## 7. Acceptance gates before calling Webster tagged

- [ ] Exact held source file(s) and edition/imprint verified.
- [ ] Volume I and Volume II source boundaries independently confirmed.
- [ ] Immutable source snapshots and SHA-256 hashes recorded.
- [ ] Rights decision recorded under the existing fail-closed substrate process.
- [ ] Complete page/section/component inventory reconciled to source extent.
- [ ] All components tagged in original order, including supporting substrate.
- [ ] OCR/extraction exceptions and unreadable regions enumerated.
- [ ] Double-check of a stratified sample against page images completed.
- [ ] Supplemental destinations recorded as pointers only; no append operation performed.
- [ ] Deterministic validation passes and the volume-level audit is signed off.

## 8. Explicit non-actions

This pilot does **not**:
- append supplemental pages;
- build a teacher guide;
- rewrite, modernize, or correct Webster's text;
- merge Webster 1828 with Webster's International 1890 or other Webster revisions;
- treat dictionary entries as SCSA, Cambridge, or Oxford curriculum objectives;
- claim full-volume coverage based on the prior targeted searches.

**Disposition:** Webster 1828 / KB 096 is the first named substrate pilot. Source identification is established from the existing project log. Full component tagging remains open pending exact source snapshot and complete two-volume inventory.

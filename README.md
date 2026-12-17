English | [العربية](README.ar.md)

# Atomic Estate — an open atomic standard for English

English, taken down to its smallest teachable parts and rebuilt as a
standard anyone can build on.

Every unit in this bank is an **atom**: one sense, one skill, at the
grain at which it can actually be taught. Atoms are composed into
**blocks** — the load-bearing teachable units — and blocks are stocked
by kinship in **containers**. A block exists only where its
construction can be shown: which atoms, in what arrangement, sourced
from where. No construction record, no block.

The bank is one stock in two registers: the same blocks are the
Skills Bank and the material lesson plans are assembled from. It is
mapped against two public standards — **Cambridge Primary English
(0058)** and the **Western Australian curriculum (SCSA/WACE)** — so a
teacher working to either standard can find every atom's address in
their own framework.

This is a working document: a work in progress, but also a solid
resource — a solid resource that will continue to be improved
recursively. It is published in that state, and its thin places are
marked, not smoothed over.

## Where the bank stands (16 December 2026)

Stated the way we state everything: real, planned, and gap — against
the standard, without compromise.

| Strand | State | Count |
|---|---|---|
| Cambridge Primary (K–6), atomic records | **REAL** | 627 records in 13 families |
| Cambridge objective codes | **REAL — verified (180), mapped (627)** | The 180 baseline records were checked code by code against the 581 objectives of the Cambridge Primary English 0058 framework, and every code corrected where it failed ([verification report](docs/a3-cambridge-objective-verification-2026-12-15.md)). The bank then grew through the distillation and search tranches to 627 records, and the [rebuilt coverage map](canonical/crosswalk/cambridge-0058-coverage-map-REBUILT-2026-12-16.json) states the whole bank's position against the 581 objectives exactly: 458 covered-verified · 123 carried-supplemental · 0 covered-partial · 0 not covered. Every objective in the framework is carried |
| Australian spine (SCSA), Years 1–12 | **REAL — skeleton** | 273 curriculum codes standing as the load-bearing spine |
| Spine coverage, Years 1–10 | **REAL — 273 of 273** | 273 verified · 0 partial · 0 not covered — every code in Years 1–10 carries a verified record, Year 10 included |
| Senior book, Grades 10–12 | **REAL — decomposed** | 558 lessons resolved into 5,554 atom occurrences, 3,439 distinct atoms |
| Senior lists, Years 11–12 | **REAL — lists verified** | The senior frames stand as verified lists: 714 SCSA items across seven courses (Years 11–12) and 65 Cambridge 7–12 items. The mapping of senior stock to those lists is a named **GAP** — the next programme's first work |
| Kindergarten (SCSA) | **REAL — complete** | The Kindergarten list is built from the Authority's curriculum guidelines (5 outcomes, 20 parts, 43 focus points); all 43 focus points are covered-verified, standing in 42 stage-K records among the bank's records |
| Remedial containers, Years 1–9 | **REAL** | 248 container texts stand in `containers/`, and all 248 are placed in the 18 semester volumes |
| Senior containers, Year 10 | **GAP — named** | Three draft containers stand in `containers/year-10/` (WA10ELAW1, WA10ELYC3, WA10ELYC4); there is no complete Year 10 container layer yet |
| Cambridge Years 7–12 | **PLANNED — lists held** | The 7–12 lists stand verified (65 items: IGCSE First Language English, Literature, AS & A Level English). The Lower Secondary framework document is not held — it stands behind the publisher's support site and no third-party copy has been taken; that is a named gap, and the build-out is a later programme |
| WA5ELAP2 / WA6ELAP2 | **REAL — closed** | Two bodies stood under each of these numbers — a spelling body and the reading-fluency body the codes actually name. The reconciliation is of record (tranche T-S4, in `docs/`): the fluency atoms stand adopted into the catalogue of record (275 entries), checker-verified against the Authority's revised sentences, and both containers stand placed in their semester volumes, verified by read-back |
| Pre-primary (WA0) | **GAP — named** | No coded Pre-primary list exists; the arc begins at Kindergarten and Year 1 |
| Retrieval proof | **REAL** | The bank answers queries by objective code, record ID and keyword. On the full-frame sweep over this tree — 581 Cambridge objectives and 273 WA codes, 854 items — the instrument's verdicts were correct 854 of 854 times. 827 items return a covering record (whole-frame retrieval 96.8%); the 27 answered NOT_FOUND were WA Year 10 codes then standing with no catalogue record; those codes have since been built out, and the spine now stands complete (above) |

The Cambridge K–6 frame stands complete: every objective carried.
The bank is still filling — the Australian build-out and the senior
mapping stand ahead of it — and this page will not say otherwise.

## Finding your way

- `canonical/` — the verified core: Cambridge K–6 atom records,
  the SCSA spine, crosswalks, families and schemas.
- `canonical/tranche-packages/` — the tranche package manifests for
  the 13 families, kept as part of the construction record.
- `atoms/` — atom records by band and family, including the
  deep-harvest tranches distilled from public-domain sources.
- `containers/` — container texts, with their own manifest.
- `catalogue/` and `index/` — the catalogue of record and the
  programmatic address index.
- `docs/` — verification reports, registers and coverage maps,
  including the [Cambridge objective verification](docs/a3-cambridge-objective-verification-2026-12-15.md)
  and the [SCSA enrichment register](docs/scsa-y1-12-atomic-enrichment-register.md).

Atom files are named `atom--<band>--<family>--<standing>--<id>.md`;
the standing element is the atom's separation standing (SEPARABLE /
FUSED-EXEMPLAR / FUSED-STATEMENT).

## How the stock was made

Source material is learned from, never lifted. What enters the bank
is distilled — cross-checked and restated in our own words, with the
source named in the record's bibliography. Copyright governs
reproduction of expression; this bank reproduces none. Deep-harvest
records name their public-domain sources (Webster 1913, Strunk, Reed
& Kellogg, Hill, and their peers) on their face.

## What this repository is

This repository publishes the standard: the Skills Bank — the atoms,
the blocks, the containers and the instruments. The company's source
library is not part of it. No individual's record is published
here — no student's work, marks or voice, and no learner's living
file.

## Terms

This standard is published for reading and study, and all rights are
reserved by the proprietor. The whole bank as a downloadable copy is
a product, priced at US$150,000: to buy it, open a pull request from
your named GitHub account stating who you are and the use you
intend, and the copy is delivered on approval and payment. Querying
the bank and building on the answers you receive is welcome; taking
the corpus wholesale without the approved copy is not permitted. The
notice stands in full in [NOTICE](NOTICE).

## Status of this repository

This repository is the system of record for the atomic estate. It
stands public by the owner's ruling while it fills — a work in
progress and a solid resource, improved recursively — and its gaps
stand named with it.


## Learning distribution and revenue workstream

A separate proposal covers teacher and learner onboarding, public video distribution, lesson products, institutional licensing and other revenue channels. It is distinct from the complete Motherlode download and its separate commercial terms.

- [Learning revenue workstream index](commercial/learning-revenue/README.md)
- [Onboarding rationale](commercial/learning-revenue/01-onboarding-rationale.md)
- [Experience wireframes](commercial/learning-revenue/02-experience-wireframes.md)
- [Full business proposal](commercial/learning-revenue/03-full-business-proposal.md)
- [Assumptions and measurement](commercial/learning-revenue/04-assumptions-and-measurement.md)
- [Platform policy research](commercial/learning-revenue/05-platform-policy-research.md)
- [Atomic English production system](commercial/learning-revenue/08-atomic-english-production-system.md)
- [Distribution portfolio architecture](commercial/learning-revenue/09-distribution-portfolio-architecture.md)

This workstream is a staged proposal, not an approved launch or revenue forecast. It does not grant additional content rights.

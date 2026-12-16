# A11 / T-S1 — The Australian Crosswalk

**SCSA (Western Australia) → Cambridge Primary English 0058: the crossover bridge.**

- **Tranche:** T-S1 of the SCSA parking workstream (register Part 4, `docs/scsa-y1-12-atomic-enrichment-register.md`); register **A11** in the controller (`canonical/schemas/master-schema-controller-config.json`, `frameworks.crosswalk`).
- **Built:** 15 December 2026, desk build in-house. **Structured data:** `canonical/crosswalk/a11-ts1-crosswalk-2026-12-15.json` (the machine-readable bridge; this document is its human audit surface).
- **Cambridge side:** Cambridge Primary English **0058 Curriculum Framework v2.1** (published September 2020; v2.1 June 2025) — 581 learning objectives, Stages 1–6.
- **WA side:** the load-bearing spine (273 codes, `canonical/spine/wa-load-bearing-spine-skeleton-2026-12-05.json`), the atom catalogue (326 records, `atoms/`), the containers (256 files, `containers/`).
- **Standing rule applied throughout:** the code-verification rule in the controller config — no curriculum code enters a record unless it has been verified against the source framework document itself (the code exists there, and the document's published text for that code covers the record's material). Codes assigned by pattern, sequence, analogy or plausibility are prohibited. A fit is never forced.

**Refresh — 15 December 2026 (WA sentence-defect repair).** This crosswalk was refreshed the same day it was built, after the WA sentence-defect repair (commit `780a87d`) proved the spine's WA sentences 273/273 against the held SCSA scope-and-sequence PDF. Changes in this refresh: (1) the WA1ELYC1 WA-side sentence in §5 and in the structured data (`canonical/crosswalk/a11-ts1-crosswalk-2026-12-15.json`) was updated to the repaired spine sentence — the word *some* removed before “one- and two-syllable words”, matching the source cell (S&S PDF, Year 1 column, Creating texts cell, pp. 21–22); its carry verdict was re-checked against the corrected sentence and stands unchanged, as the removed word narrowed the spelling element only and the row's Cambridge coverage basis does not rest on it; (2) the WA-side verification statements (§4, and in the structured data `metadata.wa_side.verification` and every row's `wa_side_verification`) were carried from the stale build position (127 of 273 proven; WA side UNVERIFIED, tranche T-S5 not yet run) to the ledger's proven position (273 of 273: 127 census-proven + 146 repaired, 144 verbatim + 2 text corrections). Evidence: `docs/sentence-defect-repair-ledger-2026-12-15.md` and commit `780a87d`. No carry verdict, Cambridge objective, atom record or container record was changed by this refresh, and the counts in §4 were re-verified by recount from the refreshed structured data. Addendum (same day, continuation tranche): the repair's second text correction, WA10ELIEN2 (insertion of *these*), has also been carried into this crosswalk — the row's sentence in §5 and in the structured data now matches the repaired spine text exactly. Both text corrections from the ledger now stand in the crosswalk files; the row is NOT CARRIED (out of span), unchanged.
---

## 1. What this is — two purposes, one instrument

**Parking.** This is the first tranche of the Australian-first sequence: the SCSA estate is parked in a form the world can build on, and the lessons of the Australian pass are carried into the Cambridge build. The crosswalk is the instrument that performs the transfer.

**Product.** The crosswalk is also a **crossover bridge** for SCSA-educated learners who move to the Cambridge standard — Australian students who change schools, including to schools in Europe, meet Cambridge at some point in their journey in English. Because the estate holds the Australian body at the atomic level, the bridge is built at the atomic level too: every spine code, every catalogue atom and every container carries its own carry state, so a learner standing in SCSA terms can be **run across the bridge in simulation** and shown their Cambridge position — what carries (verified), what carries as scaffold, and the differences they personally have to close (§8).

**Scaffold transfer, not a fresh build.** The two standards are far more alike than different. Where they align — the majority — the Australian body carries across as **scaffolding** for the Cambridge build: real structure, honestly labelled. A carried item is **Cambridge-verified only where the framework text covers it**; the scaffold is not the finished Cambridge wall, and it is not nothing. The **differences are the audit surface**: every difference is named on its item — different naming, different staging, no Cambridge fit, or beyond the verified span.

## 2. Specification (the T-S1 field mapping)

The register defines T-S1 as the crosswalk *specification*; the controller and the lane packet define A11 as the crosswalk itself. This deliverable satisfies both readings: the mapping below is the specification, and §§5–7 are its application. The record schema conforms to the held lane packet's §3 fields so the two builds reconcile row by row (§9).

| Field | Source / rule |
|---|---|
| `scsa_code` | The WA spine code, copied from the spine skeleton. |
| `family` | Derived from the code (ELAP, ELALA, ELAT, ELYC, ELYA, ELYT, ELAI, ELICO, ELIEN, ELIEX, ELICR, ELYI, ELAW). |
| `sentence` | The harvested WA curriculum statement for the code, as held in the spine skeleton. |
| `cambridge_objectives` | 0058 codes verified against the framework document (existence + published text covers the material), each with its stage, its stage offset against the WA year, and the published text. For NOT CARRIED rows the field holds the *nearest* objective, marked `role: nearest` — orientation, never coverage. |
| `cambridge_stage` | The stage of the primary (first-cited) covering objective. |
| `verdict` / `carry_state` | §3 taxonomy. |
| `basis` | The coverage basis, stated per row: which published texts cover the material, and what they do not cover. |
| `differences` | Itemised per row: `naming` · `staging` · `no-fit` · `span`, each with a note naming the exact element. |
| `dialect_routing` | "Australian English source → International English rendering, or NONE." Australian spelling conventions align with the conventions Cambridge uses; the phonics rows carry an Australian (non-rhotic) pronunciation basis in their examples while the grapheme material transfers unchanged — so routing is NONE at code level except the ELICO rows, where the specified author corpus is Australian content with no international rendering. |
| `standing` | Carried over from the catalogue: SEPARABLE / FUSED-EXEMPLAR / FUSED-STATEMENT (the strongest fusion among the code's atom records, with the atom split in `standing_detail`). |
| `wa_side_verification` + `wa_note` | The WA side's own verification state, on the face of every row (§4). The crosswalk maps what is actually there; it does not launder it. |

Atom records carry the same carry states plus `gap_elements` — the discrete elements a learner must close — which is what makes per-learner simulation computable (§8). Container records roll up from their code's row.

## 3. Verdict and difference taxonomy

- **CARRIED — Cambridge-verified.** One or more 0058 objectives, verified against the framework document, cover the item's material. The item crosses the bridge as verified scaffold.
- **CARRIED IN PART (PARTIAL).** Some of the material is covered by verified objectives; the rest is itemised as differences on the row. The covered part is verified scaffold; the named elements are the closing work.
- **NOT CARRIED.** No verified objective covers the material at or near the WA stage. The nearest objective is named for orientation. Two sub-kinds, distinguished by the difference type: **no-fit** (the material has no counterpart anywhere in 0058) and **span** (the item sits beyond Stage 6 — Years 7–10 — where the Cambridge counterpart is Lower Secondary English, which is not harvested or verified in this estate, so no code may be cited). One PARTIAL-adjacent staging case sits here too: WA3ELAI2 (modal verbs), where the material exists in 0058 only two stages later and nothing at the WA stage covers it.
- **Difference types.** `naming` — same material, different terminology (e.g. WA "noun groups" / 0058 "noun phrases"; WA "quotation marks" / 0058 "speech marks"). `staging` — covered, but at a different stage; the offset is on the row. `no-fit` — a named element with no 0058 counterpart. `span` — beyond the verified framework.

## 4. Counts — REAL / PLANNED / GAP

### Headline (spine rows, 273)

| Carry state | Count | Reading |
|---|---:|---|
| CARRIED — Cambridge-verified | 86 | REAL: verified scaffold |
| CARRIED IN PART | 70 | REAL in part: verified part + named differences |
| NOT CARRIED — no fit in span (Years 1–6) | 14 | GAP on the Cambridge side: WA-only material, itemised in §5 |
| NOT CARRIED — out of span (Years 7–10) | 103 | GAP: the bridge's missing span — Lower Secondary unverified (§10) |
| **Total** | **273** | |

Within the verified span (Years 1–6, 170 codes): **156 of 170 (92%) carry in whole or in part; 86 carry fully verified.** Of the 156 carried rows, 110 rest entirely on objectives at the WA year's own stage; 46 involve at least one stage offset (25 with maximum offset 1; 12 with 2; 7 with 3; 2 with 4) — every offset is flagged on its row. The WA body touches **283 of the 581** Cambridge Primary objectives as verified coverage.

### By year

| Year | CARRIED | PARTIAL | NOT CARRIED | Of which out of span |
|---:|---:|---:|---:|---:|
| 1 | 14 | 13 | 4 | 0 |
| 2 | 15 | 13 | 2 | 0 |
| 3 | 12 | 13 | 4 | 0 |
| 4 | 15 | 12 | 2 | 0 |
| 5 | 15 | 10 | 1 | 0 |
| 6 | 15 | 9 | 1 | 0 |
| 7 | 0 | 0 | 26 | 26 |
| 8 | 0 | 0 | 25 | 25 |
| 9 | 0 | 0 | 25 | 25 |
| 10 | 0 | 0 | 27 | 27 |

### By family (Years 1–6, the judged span)

| Family | CARRIED | PARTIAL | NOT CARRIED | Total |
|---|---:|---:|---:|---:|
| ELAI | 4 | 5 | 3 | 12 |
| ELALA | 15 | 15 | 3 | 33 |
| ELAP | 15 | 8 | 2 | 25 |
| ELAT | 9 | 7 | 0 | 16 |
| ELICO | 0 | 6 | 0 | 6 |
| ELICR | 6 | 0 | 0 | 6 |
| ELIEN | 3 | 3 | 0 | 6 |
| ELIEX | 7 | 5 | 0 | 12 |
| ELYA | 6 | 12 | 0 | 18 |
| ELYC | 15 | 3 | 6 | 24 |
| ELYI | 4 | 2 | 0 | 6 |
| ELYT | 2 | 4 | 0 | 6 |

### Differences itemised (entries across the 170 judged rows; a row may carry several)

- **Naming:** 29 entries — the material crosses; the label changes.
- **Staging:** 43 entries — the material crosses at a different stage.
- **No-fit elements:** 49 entries — named elements with no 0058 counterpart. The recurring ones, counted: visualising as a named comprehension strategy (6 rows, the ELYA3 set — already on the A3 watch list); digital-tool creation and digital navigation (10 rows, the ELYC4 set and the ELAT navigation elements); the ELICO author-corpus specification (6 rows — Australian content, not a defect); oral phoneme segmenting/manipulation (3 rows, ELAP entry years); meaning-monitoring/self-correction while reading (4 rows); filmic technique and image-composition analysis (3 rows); paraphrasing as a named skill (2 rows).
- **Span:** 103 entries — the 103 Years 7–10 rows.

### WA-side verification — stated on every row

**All 273 rows are WA-side VERIFIED — refreshed 15 December 2026.** Spine-sentence fidelity is proven **273 of 273** against the held SCSA scope-and-sequence PDF: **127 census-proven** (13 December 2026) **+ 146 repaired** under the WA sentence-defect repair, of which **144 verified verbatim** (122 contiguous in the PDF text layer + 22 verbatim under column reconstruction across a page break) and **2 text corrections** (WA1ELYC1 and WA10ELIEN2). Evidence: `docs/sentence-defect-repair-ledger-2026-12-15.md`, commit `780a87d`; independent verification sample: 16 repairs re-checked, 16 of 16 PASS (ledger). This supersedes the position stated at build earlier the same day (127 of 273 proven; WA side UNVERIFIED, tranche T-S5 not yet run). The proof's stated method is carried here in full: the 22 column-reconstructed sentences are verbatim as the document lays the cell out across a page break, not contiguous in the PDF text layer. The 25 ELAP container texts re-anchored on 13 December 2026 are flagged on their rows (`wa_note`); the re-anchored texts stand in local desk files and have not been re-placed into the bank volumes.

### Catalogue and containers (summary; detail in §§6–7)

- **Atoms (326):** CARRIED_VERIFIED 101 · CARRIED_PARTIAL 74 · NOT_CARRIED 18 · NOT_CARRIED_OUT_OF_SPAN 103 · STANDARD_NEUTRAL 30 (IELTS intake).
- **Container files (256):** CARRIED_VERIFIED 88 · CARRIED_PARTIAL 70 · NOT_CARRIED 14 · NOT_CARRIED_OUT_OF_SPAN 79 · STANDARD_NEUTRAL 5.

---

## 5. The crosswalk — 273 spine rows

Cambridge objectives are quoted from the framework document (v2.1). "Offset" is the objective's stage minus the WA year. For NOT CARRIED rows the objective shown is the *nearest*, for orientation only.

### Year 1

**WA1ELAI1** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explore how language, facial expressions and gestures are used to interact with others when asking for and providing information, making offers, exclaiming, requesting and giving commands. Ex: asking/answering questions in discussions; identifying emotions in film or picture books.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1SLm.04** (Stage 1, offset +0, coverage) — “Show some use of non-verbal communication techniques.”; **1SLs.01** (Stage 1, offset +0, coverage) — “Listen and respond appropriately, including following a sequence of simple instructions.”; **3Rg.05** (Stage 3, offset +2, coverage) — “Explore in texts, and understand, the grammar and purpose of different types of sentences (statements, commands/instructions, questions and exclamations).”

Basis: Non-verbal communication techniques (1SLm.04) and listening and responding appropriately including following instructions (1SLs.01) are covered at Stage 1. The speech-function inventory (statements, commands/instructions, questions, exclamations as language functions) is named grammatically at Stage 3 (3Rg.05, offset +2).

Differences: [staging] Sentence-type/speech-function grammar sits at Stage 3 in 0058.

**WA1ELAI2** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explore language to provide reasons for likes, dislikes and preferences. Ex: because; fabulous/excellent/terrible/awful; really like, extremely angry.

Carry: **NOT CARRIED.**

Cambridge: **2Wg.06** (Stage 2, offset +1, nearest) — “Begin to write multi-clause sentences using simple connectives, e.g. because, if, when.”

Basis: Giving spoken reasons for likes, dislikes and preferences is not an 0058 objective at any primary stage (consistent with the A3 no-direct-objective watch set: spoken reason clauses). Nearest: 2Wg.06 (writing multi-clause sentences using because, if, when — writing side, offset +1).

Differences: [no-fit] Spoken reason-giving for preferences: no 0058 counterpart.

**WA1ELAT1** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explore how texts are organised according to their purpose, such as to recount, narrate, express opinion, inform, report and explain. Ex: sequencing in recounts; headings/images/diagrams; opening, plot development and ending in narratives; following a recipe.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Rs.01** (Stage 1, offset +0, coverage) — “Talk about the sequence of events or actions in a text, e.g. what happens at the beginning, in the middle and at the end of a story.”; **1Rs.02** (Stage 1, offset +0, coverage) — “Explore and recognise the features of text structure in a range of different fiction and non-fiction texts, including simple poems.”; **1Rs.04** (Stage 1, offset +0, coverage) — “Explore and recognise how texts for different purposes look different, e.g. different uses of pictures.”

Basis: Sequence of events (beginning, middle, end) (1Rs.01), features of text structure in fiction and non-fiction (1Rs.02) and how texts for different purposes look different (1Rs.04) cover texts organised according to purpose at Stage 1.

Differences: [naming] WA names the genre purposes (recount, narrate, inform, report, explain); 0058 names structure features and purpose-related appearance.

**WA1ELAT2** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explore how repetition, rhyme and rhythm create cohesion in simple poems, chants and songs. Ex: repeated patterns, "In the dark, dark woods...".

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Ri.14** (Stage 1, offset +0, coverage) — “Show understanding of rhyme and repetition when joining in with reading familiar simple stories and poems.”; **1Rv.05** (Stage 1, offset +0, coverage) — “Explore sounds and words in texts, e.g. rhyming words, rhythm.”

Basis: Understanding rhyme and repetition in familiar stories and poems (1Ri.14) and sounds and words in texts including rhyming words and rhythm (1Rv.05) cover the material. 0058 does not frame it as cohesion.

Differences: [naming] WA frames rhyme/repetition/rhythm as cohesion devices; 0058 names the features without the cohesion frame.

**WA1ELAT3** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explore how print and digital texts are organised using features, such as page numbers, table of contents, headings and titles, navigation buttons, swipe screens, verbal commands, links and images.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1Rs.03** (Stage 1, offset +0, coverage) — “Explore and recognise parts of a book, including cover, title and contents.”; **2Rs.03** (Stage 2, offset +1, coverage) — “Explore and recognise organisational features that help the reader to find information in texts, including subheadings and labelled diagrams.”

Basis: Parts of a book including cover, title and contents (1Rs.03) cover the print features at Stage 1, extended by organisational features at Stage 2 (2Rs.03, +1). Digital navigation features (buttons, swipe screens, links) are not named in 0058.

Differences: [no-fit] Digital navigation features: no 0058 counterpart.

**WA1ELALA1** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that a simple sentence consists of a single independent clause representing a single event or idea. Ex: subject and verb (the seagulls / were flying).

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Rg.03** (Stage 1, offset +0, coverage) — “Identify sentences in texts.”; **1Rg.05** (Stage 1, offset +0, coverage) — “Explore in texts, and understand, the grammar of statements, including the importance of verbs and word order.”; **1Wg.04** (Stage 1, offset +0, coverage) — “Write simple sentences.”

Basis: Identifying sentences (1Rg.03), the grammar of statements including the importance of verbs and word order (1Rg.05) and writing simple sentences (1Wg.04) cover the simple-sentence material. 0058 does not use 'independent clause' terminology until its Stage 5-6 clause objectives.

Differences: [naming] WA 'single independent clause' vs 0058 'simple sentence / statement'.

**WA1ELALA2** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that words can represent people, places and things (nouns, including pronouns), happenings and states (verbs), qualities (adjectives) and details, such as when, where and how (adverbs). Ex: sorting words into categories by context.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1Rg.06** (Stage 1, offset +0, coverage) — “Explore in texts examples of nouns and verbs.”; **2Rg.06** (Stage 2, offset +1, coverage) — “Explore examples of pronouns in texts, including their purpose and how they agree grammatically with verbs.”; **3Rg.08** (Stage 3, offset +2, coverage) — “Identify nouns, pronouns, verbs and adjectives in texts.”; **4Rg.07** (Stage 4, offset +3, coverage) — “Explore in texts examples of adverbs and adverbial phrases, including their purposes.”

Basis: Nouns and verbs in texts are covered at Stage 1 (1Rg.06). The remaining word classes are staged later in 0058: pronouns at Stage 2 (2Rg.06, +1), adjectives identified at Stage 3 (3Rg.08, +2), adverbs at Stage 4 (4Rg.07, +3).

Differences: [staging] WA places the full word-class set at Year 1; 0058 stages it across Stages 1-4.

**WA1ELALA3** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Compare how images in different types of texts contribute to meaning. Ex: images in picture books, short films, informative texts.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Ri.01** (Stage 1, offset +0, coverage) — “Read and explore a range of simple stories and poems, including identifying the contribution of any visual elements.”; **1Ri.08** (Stage 1, offset +0, coverage) — “Find information by reading labels, lists and captions.”

Basis: Identifying the contribution of visual elements in stories and poems (1Ri.01) and finding information from labels, lists and captions (1Ri.08) cover how images contribute to meaning across text types at Stage 1.

Differences: [naming] WA 'images contribute to meaning' vs 0058 'contribution of visual elements'.

**WA1ELALA4** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Recognise the vocabulary in everyday contexts as well as learning area topics.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Rv.01** (Stage 1, offset +0, coverage) — “Begin to show understanding of words and sentences encountered in reading.”; **1Wv.01** (Stage 1, offset +0, coverage) — “Use vocabulary relevant to a familiar topic.”

Basis: Understanding words encountered in reading (1Rv.01) and using vocabulary relevant to a familiar topic (1Wv.01) cover everyday and learning-area topic vocabulary at Stage 1.

Differences: none recorded.

**WA1ELALA5** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that written language uses punctuation, such as full stops, question marks and exclamation marks, and uses capital letters for familiar proper nouns. Ex: punctuation guiding expression; own name and familiar places capitalised.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1Rg.02** (Stage 1, offset +0, coverage) — “Explore in texts, and understand, the use of full stops and different uses of capital letters.”; **1Wg.01** (Stage 1, offset +0, coverage) — “Use a capital letter and full stop to start and end a sentence.”; **1Wg.03** (Stage 1, offset +0, coverage) — “Use a capital letter for 'I', for proper nouns and to start some sentences in more extended writing.”; **2Rg.02** (Stage 2, offset +1, coverage) — “Explore in texts, and understand, the differences in use of full stops and question marks.”; **3Rg.02** (Stage 3, offset +2, coverage) — “Explore in texts, and understand, the use of exclamation marks.”

Basis: Full stops and capital letters including proper nouns are covered at Stage 1 (1Rg.02, 1Wg.01, 1Wg.03). Question marks are staged at Stage 2 (2Rg.02, +1) and exclamation marks at Stage 3 (3Rg.02, +2).

Differences: [staging] WA places all three end marks at Year 1; 0058 stages question marks to Stage 2 and exclamation marks to Stage 3.

**WA1ELAP1** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (1 atom record(s): separable 1)

> Segment words into separate phonemes (sounds), including consonant blends or clusters at the beginnings and ends of words (phonological awareness). Ex: p-o-t, sh-o-t, th-r-ow, b-e-n-d, b-r-a-n-d.

Carry: **NOT CARRIED.**

Cambridge: **1Rw.03** (Stage 1, offset +0, nearest) — “Blend to identify the sounds represented by adjacent consonants, e.g. br, nd.”

Basis: 0058 Stage 1 names blending (1Rw.03) and grapheme choice for writing (1Ww.05); no objective at any primary stage names segmenting spoken words into phonemes. Nearest: 1Rw.03.

Differences: [no-fit] Oral phoneme segmenting is WA-side material with no 0058 counterpart.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA1ELAP2** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (3 atom record(s): separable 3)

> Orally manipulate phonemes in spoken words by addition, deletion and substitution of initial, medial and final phonemes to generate new words (phonological awareness). Ex: spot -> pot -> pet -> pen.

Carry: **NOT CARRIED.**

Cambridge: **1Rw.05** (Stage 1, offset +0, nearest) — “Use phonic knowledge to read decodable words.”

Basis: Phoneme manipulation (addition, deletion, substitution in spoken words) is not named in 0058 at any primary stage. Nearest: 1Rw.05 (phonic knowledge applied to decodable words).

Differences: [no-fit] Oral phoneme manipulation is WA-side material with no 0058 counterpart.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA1ELAP3** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Use short vowels, common long vowels, consonant blends and digraphs to write words, and blend these to read one- and two-syllable words. Ex: the full grapheme sets on the page (a_e/ai/ay; ea/ee; i/ie/i_e/y; o_e/oa; u_e; initial and final blends; wh/ph; ck/ng/ff/ll/ss/zz).

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Rw.02** (Stage 1, offset +0, coverage) — “Identify the sounds (phonemes) represented by more than one letter (consonant digraphs; vowel digraphs; trigraphs, e.g. th, sh, ch; ai, ee; igh).”; **1Rw.05** (Stage 1, offset +0, coverage) — “Use phonic knowledge to read decodable words.”; **1Ww.01** (Stage 1, offset +0, coverage) — “Identify the most common letter(s) (grapheme(s)) associated with each sound in the English language.”; **1Ww.05** (Stage 1, offset +0, coverage) — “Choose plausible graphemes that match phonemes to write simple regular words and to attempt other words.”

Basis: Digraphs/trigraphs (1Rw.02), phonic knowledge to read decodable words (1Rw.05), graphemes for sounds (1Ww.01) and grapheme choice to write words (1Ww.05) cover the material at Stage 1.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA1ELAP4** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Understand that a letter can represent more than one sound and that a syllable must contain a vowel sound. Ex: <c> as [s] in circus/cent; final <s> as [z] in is/was/his; <y> as substitute vowel in why/happy.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Rw.01** (Stage 2, offset +1, coverage) — “Identify common ways in which graphemes can be pronounced differently, e.g. how and low; hot and cold.”

Basis: Graphemes pronounced differently is named at Stage 2 (2Rw.01, offset +1). The rule that a syllable must contain a vowel sound is not named anywhere in 0058.

Differences: [staging] Grapheme-pronunciation variation sits at Stage 2, one stage after the WA Year 1 placement. [no-fit] Syllable-must-contain-a-vowel rule: no 0058 counterpart.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA1ELAP5** — ELAP · Phonic and word knowledge · Standing: FUSED-EXEMPLAR (1 atom record(s): fused-exemplar 1)

> Spell one- and two-syllable words with common letter patterns. Ex: CVC, CVCC, CCVC, CCVCC, CVVC; r-controlled <ar>; diphthongs <ow>, <ou>.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Ww.05** (Stage 1, offset +0, coverage) — “Choose plausible graphemes that match phonemes to write simple regular words and to attempt other words.”; **1Ww.06** (Stage 1, offset +0, coverage) — “Spell familiar words accurately, including common exception words.”

Basis: Choosing plausible graphemes to write simple regular words (1Ww.05) and spelling familiar words accurately (1Ww.06) cover spelling one- and two-syllable words with common letter patterns at Stage 1.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number (25th record, run sample)); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA1ELAP6** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Read and write an increasing number of high-frequency words.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Rw.07** (Stage 1, offset +0, coverage) — “Begin to recognise a range of common words on sight, including common exception words.”; **1Ww.06** (Stage 1, offset +0, coverage) — “Spell familiar words accurately, including common exception words.”

Basis: Recognising common words on sight including exception words (1Rw.07) and spelling familiar words including exception words (1Ww.06) cover the high-frequency word material.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA1ELAP7** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (1 atom record(s): separable 1)

> Recognise and know how to use grammatical morphemes to create word families. Ex: jump, jumped, jumper, jumping.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1Rw.04** (Stage 1, offset +0, coverage) — “Read verbs with endings -s, -ed and -ing.”; **1Ww.04** (Stage 1, offset +0, coverage) — “Explore and use plural nouns with endings -s and -es, and understand the effect on the meaning of a noun of adding these endings.”

Basis: Inflectional morphemes are covered at Stage 1 for reading verb endings (1Rw.04) and plural endings with their effect on meaning (1Ww.04). Building word families with derivational morphemes (jumper) is named at Stage 2 (2Rw.03, offset +1).

Differences: [staging] Derivational word-family building sits at Stage 2 in 0058.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA1ELICO1** — ELICO · Literature and contexts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Discuss how language and images are used to create characters, settings and events in literature by Aboriginal and Torres Strait Islander, wide-ranging Australian and world authors and illustrators. Ex: vocabulary for images in picture books/movies; events that make texts exciting.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1Ri.01** (Stage 1, offset +0, coverage) — “Read and explore a range of simple stories and poems, including identifying the contribution of any visual elements.”; **1Ri.07** (Stage 1, offset +0, coverage) — “Identify the main characters in a story and talk about what happens to them.”

Basis: The contribution of visual elements (1Ri.01) and main characters and what happens to them (1Ri.07) cover the literary material at Stage 1. The author-corpus specification — literature by Aboriginal and Torres Strait Islander, Australian and world authors — is Australian-curriculum content with no 0058 counterpart; the texts themselves do not transfer as Cambridge content.

Differences: [no-fit] Author-corpus specification (Aboriginal and Torres Strait Islander, Australian and world authors): Australian-side content, no 0058 counterpart.

Dialect routing: AUSTRALIAN CONTENT — the specified author corpus is Australian; no international rendering applies.

**WA1ELIEN1** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Discuss literary texts and share responses by making connections with children's own experiences. Ex: a poem about families.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1Ri.12** (Stage 1, offset +0, coverage) — “Respond verbally to simple questions about texts read or heard.”; **1Ri.13** (Stage 1, offset +0, coverage) — “Answer questions about texts with some explanation of thinking.”; **5Ra.02** (Stage 5, offset +4, coverage) — “Express personal responses to texts, including predictions, opinions and reflections.”

Basis: Responding verbally to questions about texts (1Ri.12) and answering with some explanation of thinking (1Ri.13) are covered at Stage 1. Expressing personal responses including reflections, and connecting texts to one's own experience, are named at Stage 5 (5Ra.02, offset +4).

Differences: [staging] Personal-response reading (Ra strand) begins at Stage 5 in 0058.

**WA1ELIEX1** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Discuss plot, character and setting in stories. Ex: favourite characters; real or imagined settings; how the problem was resolved.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Ri.02** (Stage 1, offset +0, coverage) — “Identify the characteristics of simple stories.”; **1Ri.07** (Stage 1, offset +0, coverage) — “Identify the main characters in a story and talk about what happens to them.”

Basis: Characteristics of simple stories (1Ri.02) and main characters and what happens to them (1Ri.07) cover plot and character at Stage 1; describing settings is named at Stage 2 (2Ri.08).

Differences: none recorded.

**WA1ELIEX2** — ELIEX · Examining literature · Standing: SEPARABLE (2 atom record(s): separable 2)

> Listen to, discuss and perform literary texts, including stories, poems, chants, rhymes and songs, and imitate and invent sound patterns, including alliteration and rhyme.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1Ri.14** (Stage 1, offset +0, coverage) — “Show understanding of rhyme and repetition when joining in with reading familiar simple stories and poems.”; **1Rv.05** (Stage 1, offset +0, coverage) — “Explore sounds and words in texts, e.g. rhyming words, rhythm.”; **1SLp.02** (Stage 1, offset +0, coverage) — “Recite simple poems, showing awareness of rhythm.”; **4Rv.07** (Stage 4, offset +3, coverage) — “Identify and recognise meaning of figurative language in texts, including alliteration and similes, e.g. as ... as ...”

Basis: Rhyme and repetition (1Ri.14), sounds and words including rhythm (1Rv.05) and reciting poems with awareness of rhythm (1SLp.02) are covered at Stage 1. Alliteration is named at Stage 4 (4Rv.07, offset +3).

Differences: [staging] Alliteration sits at Stage 4 in 0058.

**WA1ELICR1** — ELICR · Creating literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Retell or adapt a story using plot and characters, language features, including vocabulary, and structure of a familiar text through spoken texts, role-play, writing, drawing or digital tools. Ex: yarning circles; adapting a story as a play.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Wc.01** (Stage 1, offset +0, coverage) — “Begin to write simple stories and poems, including using the structures of familiar stories and poems.”; **1Wc.03** (Stage 1, offset +0, coverage) — “Develop a short written retelling of a familiar story, e.g. by writing sentences to caption pictures.”

Basis: Writing simple stories using the structures of familiar stories (1Wc.01) and a written retelling of a familiar story (1Wc.03) cover retelling and adapting a story at Stage 1; role-play is at 1SLp.04.

Differences: [naming] WA bundles spoken, role-play, drawing and digital creation modes into the code; 0058 carries the writing material in Wc and enactment in SLp.

**WA1ELYT1** — ELYT · Texts in context · Standing: SEPARABLE (1 atom record(s): separable 1)

> Discuss different texts and identify some features that indicate their purposes. Ex: indexes in non-fiction; images in a story; rhyme in a poem.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Rs.02** (Stage 1, offset +0, coverage) — “Explore and recognise the features of text structure in a range of different fiction and non-fiction texts, including simple poems.”; **1Rs.04** (Stage 1, offset +0, coverage) — “Explore and recognise how texts for different purposes look different, e.g. different uses of pictures.”

Basis: Features of text structure (1Rs.02) and how texts for different purposes look different (1Rs.04) cover identifying features that indicate a text's purpose at Stage 1.

Differences: none recorded.

**WA1ELYI1** — ELYI · Interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use interaction skills, including turn-taking, speaking clearly, using active listening behaviours and responding to the contributions of others, and contributing ideas and questions.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1SLg.03** (Stage 1, offset +0, coverage) — “During a discussion, listen to others without interrupting.”; **1SLg.04** (Stage 1, offset +0, coverage) — “Take turns in speaking, expressing own feelings and ideas.”; **1SLs.01** (Stage 1, offset +0, coverage) — “Listen and respond appropriately, including following a sequence of simple instructions.”; **1SLm.01** (Stage 1, offset +0, coverage) — “Speak audibly and clearly with familiar people.”

Basis: Listening without interrupting (1SLg.03), taking turns in speaking (1SLg.04), listening and responding appropriately (1SLs.01) and speaking audibly and clearly (1SLm.01) cover the interaction skills at Stage 1.

Differences: none recorded.

**WA1ELYA1** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Describe some similarities and differences between imaginative, informative and persuasive texts. Ex: fictional picture book illustrations vs informative diagrams on the same topic.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1Ri.04** (Stage 1, offset +0, coverage) — “Begin to show awareness that different non-fiction text types have different purposes and begin to identify their features.”; **3Ri.05** (Stage 3, offset +2, coverage) — “Identify, discuss and compare the purposes and features of different non-fiction text types, including how texts engage the reader.”

Basis: Awareness that non-fiction text types have different purposes, and identifying their features (1Ri.04), is covered at Stage 1. Comparing the purposes and features of different text types, including how texts engage the reader, is named at Stage 3 (3Ri.05, offset +2).

Differences: [staging] Three-way comparison of imaginative/informative/persuasive texts is developed at Stage 3 in 0058.

**WA1ELYA2** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Read decodable and authentic texts using developing phonic and word knowledge, phrasing and fluency, and monitor meaning using context and grammatical knowledge. Ex: decodable readers (CV, VC, CVC, CCVC, CVCC, CCCVC); environmental print; self-monitoring and re-reading; punctuation for fluency and prosody.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1Rw.05** (Stage 1, offset +0, coverage) — “Use phonic knowledge to read decodable words.”; **1Rw.07** (Stage 1, offset +0, coverage) — “Begin to recognise a range of common words on sight, including common exception words.”; **2SLp.01** (Stage 2, offset +1, coverage) — “Read familiar stories and poems aloud with fluency and expression.”

Basis: Phonic knowledge to read decodable words (1Rw.05) and sight recognition of common words (1Rw.07) cover the decoding core at Stage 1. Reading aloud with fluency and expression is named at Stage 2 (2SLp.01, offset +1). Monitoring meaning while reading is not named in 0058.

Differences: [staging] Fluency in reading aloud sits at Stage 2 in 0058. [no-fit] Meaning-monitoring/self-correction while reading: no 0058 counterpart.

**WA1ELYA3** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use comprehension strategies, such as visualising, predicting, connecting, summarising, monitoring and questioning when listening, reading and viewing to build literal and inferred meaning in texts by drawing on vocabulary and growing knowledge of context and text structures. Ex: previewing; connections to other texts; topic-specific vocabulary for summarising; visualising a character/setting.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1Ri.06** (Stage 1, offset +0, coverage) — “Retell a familiar story verbally, including most of the relevant information.”; **1Ri.10** (Stage 1, offset +0, coverage) — “Anticipate what happens next in a story.”; **1Ri.11** (Stage 1, offset +0, coverage) — “Make simple inferences based on events in a text.”

Basis: Retelling a familiar story (1Ri.06), anticipating what happens next (1Ri.10) and making simple inferences (1Ri.11) cover summarising, predicting and inferring at Stage 1. Visualising is not named anywhere in 0058 (it is on the A3 no-direct-objective watch set), and 0058 does not frame comprehension as a named strategy set.

Differences: [no-fit] Visualising as a named comprehension strategy: no 0058 counterpart. [naming] WA names a six-strategy comprehension set (visualising, predicting, connecting, summarising, monitoring, questioning); 0058 names the underlying reading behaviours individually, without the strategy-set frame.

**WA1ELYC1** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Create, re-read and co-edit short written and/or multimodal texts to report on a topic, express an opinion, or recount a real or imagined event or experience, and use imagination to tell, retell or adapt a story, using grammatically correct simple sentences, some topic-specific vocabulary, sentence boundary punctuation and correct spelling of one- and two-syllable words. Ex: a recount of a shared experience; an informative text about a favourite hobby.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Wc.01** (Stage 1, offset +0, coverage) — “Begin to write simple stories and poems, including using the structures of familiar stories and poems.”; **1Wc.03** (Stage 1, offset +0, coverage) — “Develop a short written retelling of a familiar story, e.g. by writing sentences to caption pictures.”; **1Wc.04** (Stage 1, offset +0, coverage) — “Begin to write for a purpose using basic language and features appropriate for the text type.”; **1Wc.05** (Stage 1, offset +0, coverage) — “Include some relevant information when writing simple nonfiction texts in familiar real-life contexts.”; **1Wg.04** (Stage 1, offset +0, coverage) — “Write simple sentences.”

Basis: Simple stories using familiar structures (1Wc.01), written retelling (1Wc.03), writing for a purpose with features appropriate to the text type (1Wc.04), relevant information in simple non-fiction (1Wc.05) and writing simple sentences (1Wg.04) cover creating short written texts at Stage 1; re-reading own writing is at 1Wp.06.

Differences: [naming] WA 'creating texts' bundles composing, editing and multimodal creation; 0058 distributes the material across Wc, Wg and Wp.

**WA1ELYC2** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Create and deliver short oral and/or multimodal presentations on personal and learnt topics, which include an opening, middle and concluding statement, some topic-specific vocabulary and appropriate gesture, volume and pace.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **1SLm.01** (Stage 1, offset +0, coverage) — “Speak audibly and clearly with familiar people.”; **1SLm.02** (Stage 1, offset +0, coverage) — “Provide relevant information, as needed.”; **1SLp.05** (Stage 1, offset +0, coverage) — “Make a simple personal statement in a familiar context.”; **2SLp.04** (Stage 2, offset +1, coverage) — “Deliver a short presentation in a familiar context about a chosen object or event.”

Basis: Speaking audibly and clearly (1SLm.01), providing relevant information (1SLm.02) and making a simple personal statement (1SLp.05) are covered at Stage 1. Delivering a short structured presentation is named at Stage 2 (2SLp.04, offset +1).

Differences: [staging] The structured presentation (opening, middle, conclusion) sits at Stage 2 in 0058 and is developed at Stage 5 (5SLp.03).

**WA1ELYC3** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Write words using unjoined lower- and upper-case letters.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **1Wp.01** (Stage 1, offset +0, coverage) — “Develop a comfortable and efficient pencil grip.”; **1Wp.02** (Stage 1, offset +0, coverage) — “Form lower-case and upper-case letters correctly.”

Basis: A comfortable and efficient pencil grip (1Wp.01) and forming lower-case and upper-case letters correctly (1Wp.02) cover the letter-formation material. WA specifies unjoined letters at Year 1; 0058 introduces joining some letters at the same stage (1Wp.03).

Differences: [staging] 0058 introduces letter joining at Stage 1; WA holds unjoined print script through Year 2 and introduces joining at Year 3.

**WA1ELYC4** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explore features of familiar digital tools to create or add to texts. Ex: tablet camera adding an image to a text.

Carry: **NOT CARRIED.**

Cambridge: **1Wp.05** (Stage 1, offset +0, nearest) — “Present text in a range of different ways, e.g. diagrams with typed labels, storyboards with handwritten captions.”

Basis: Creating or adding to texts using features of digital tools is not an 0058 objective at any primary stage. Nearest: 1Wp.05 (presenting text in different ways, e.g. diagrams with typed labels, storyboards with handwritten captions).

Differences: [no-fit] Digital-tool creation: no 0058 counterpart; 0058 covers presentation modes and on-screen proofreading tools only.

### Year 2

**WA2ELAI1** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Investigate how interpersonal language choices vary depending on the context, including the different roles taken on in interactions. Ex: culturally appropriate greetings/conventions from different home languages; greeting Aboriginal and Torres Strait Islander peoples appropriately.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2SLm.05** (Stage 2, offset +0, coverage) — “Show some awareness of the listener, e.g. by varying tone to engage them, by responding to their non-verbal cues.”; **5SLm.05** (Stage 5, offset +3, coverage) — “Show awareness of different audiences, e.g. by using the appropriate register.”

Basis: Awareness of the listener, e.g. varying tone (2SLm.05), is covered at Stage 2. Register — language chosen for audience and context — is named at Stage 5 (5SLm.05, offset +3). Culturally specific greeting conventions are not named in 0058.

Differences: [staging] Register as a named concept sits at Stage 5 in 0058. [no-fit] Culturally specific greeting/interaction conventions: no 0058 counterpart.

**WA2ELAI2** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explore how language can be used for appreciating texts and providing reasons for preferences. Ex: prefer, enjoy; since, although, except for.

Carry: **NOT CARRIED.**

Cambridge: **2Wg.06** (Stage 2, offset +0, nearest) — “Begin to write multi-clause sentences using simple connectives, e.g. because, if, when.”

Basis: Using language to appreciate texts and give reasons for preferences is not an 0058 objective. Nearest: 2Wg.06 (writing multi-clause sentences using because, if, when — writing side).

Differences: [no-fit] Spoken text appreciation with reasons for preferences: no 0058 counterpart.

**WA2ELAT1** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explore how texts across learning areas are organised differently and use language features depending on purposes. Ex: subheadings in non-fiction; action verbs in procedures.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Rs.02** (Stage 2, offset +0, coverage) — “Explore and recognise the features of text structure in a range of different fiction and non-fiction texts, including simple poems.”; **2Rs.03** (Stage 2, offset +0, coverage) — “Explore and recognise organisational features that help the reader to find information in texts, including subheadings and labelled diagrams.”

Basis: Features of text structure across fiction and non-fiction (2Rs.02) and organisational features that help the reader find information (2Rs.03) cover texts organised differently by purpose at Stage 2.

Differences: none recorded.

**WA2ELAT2** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how texts are made cohesive by using personal and possessive pronouns and by omitting words that can be inferred. Ex: Jack was hungry. He bought some magic beans but his mother threw them out.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Rg.06** (Stage 2, offset +0, coverage) — “Explore examples of pronouns in texts, including their purpose and how they agree grammatically with verbs.”; **5Rg.04** (Stage 5, offset +3, coverage) — “Explore in texts use of pronouns, including possessive pronouns (e.g. theirs, mine), to avoid repetition of nouns while still maintaining clarity.”

Basis: Pronouns in texts, their purpose and agreement (2Rg.06) are covered at Stage 2. The cohesion function — pronouns avoiding repetition of nouns while maintaining clarity — is named at Stage 5 (5Rg.04, offset +3). Cohesion by omitting inferable words (ellipsis) is not named in 0058.

Differences: [staging] Pronoun cohesion is named at Stage 5 in 0058. [no-fit] Ellipsis as a cohesion device: no 0058 counterpart (6Rg.01 names ellipses only as punctuation).

**WA2ELAT3** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Navigate print and digital texts using chapters, table of contents, indexes, sidebar menus, drop-down menus or links.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Ri.14** (Stage 2, offset +0, coverage) — “Locate relevant information in texts, including using a contents page.”; **2Rs.03** (Stage 2, offset +0, coverage) — “Explore and recognise organisational features that help the reader to find information in texts, including subheadings and labelled diagrams.”; **3Ri.15** (Stage 3, offset +1, coverage) — “Locate relevant information in texts, including using an index.”

Basis: Locating information using a contents page (2Ri.14) and organisational features (2Rs.03) are covered at Stage 2; using an index is named at Stage 3 (3Ri.15, offset +1). Digital navigation (sidebar menus, drop-down menus, links) is not named in 0058.

Differences: [staging] Index use sits at Stage 3 in 0058. [no-fit] Digital navigation features: no 0058 counterpart.

**WA2ELALA1** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that connections can be made between ideas by using a compound sentence with two or more independent clauses usually linked by a coordinating conjunction. Ex: for, and, nor, but, or, yet, so; sorting simple vs compound.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Rg.03** (Stage 2, offset +0, coverage) — “Explore in texts sentences that contain and, but, because, if, when.”; **2Wg.05** (Stage 2, offset +0, coverage) — “Write simple sentences, and multi-clause sentences using and, but, or.”

Basis: Sentences containing and, but, because, if, when (2Rg.03) and writing multi-clause sentences using and, but, or (2Wg.05) cover joining two independent clauses with a coordinating conjunction. 0058 formalises 'compound sentence' terminology at Stage 5 (5Wg.04).

Differences: [naming] WA 'compound sentence / coordinating conjunction' vs 0058 'multi-clause sentences'; the compound/complex labels are formalised at Stage 5.

**WA2ELALA2** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that, in sentences, nouns may be extended into noun groups using articles and adjectives, and verbs may be expressed as verb groups. Ex: one very old, lazy cat; walked along the road slowly.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Rg.05** (Stage 2, offset +0, coverage) — “Explore in texts examples of nouns and noun phrases, including use of common adjectives and simple quantifiers (e.g. some, most, all).”; **2Wg.07** (Stage 2, offset +0, coverage) — “Begin to use suffixes -s, -ing and -ed appropriately for present and past verb forms in sentences.”

Basis: Nouns and noun phrases including adjectives and quantifiers are covered at Stage 2 (2Rg.05). 0058 does not use 'verb group' as a structure; verb forms in sentences are covered at 2Wg.07.

Differences: [naming] WA 'noun groups / verb groups' vs 0058 'noun phrases / verb forms'.

**WA2ELALA3** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that images add to or multiply the meanings of a text. Ex: detail in images not in words; facial expression; graphs, diagrams, maps.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Ri.02** (Stage 2, offset +0, coverage) — “Read and explore a range of simple stories and poems, including identifying the contribution of any visual elements.”; **2Ri.09** (Stage 2, offset +0, coverage) — “Find information from simple visual sources, including tables and labelled diagrams.”

Basis: Identifying the contribution of visual elements (2Ri.02) and finding information from visual sources including tables and labelled diagrams (2Ri.09) cover images adding to a text's meaning.

Differences: none recorded.

**WA2ELALA4** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Experiment with and begin to make conscious choices of vocabulary to suit the topic, situation or context.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Wv.01** (Stage 2, offset +0, coverage) — “Use vocabulary relevant to a familiar topic.”; **2Wv.04** (Stage 2, offset +0, coverage) — “Choose and use interesting words and phrases, including to describe people and places.”

Basis: Vocabulary relevant to a topic (2Wv.01) and choosing interesting words and phrases (2Wv.04) cover conscious vocabulary choice for topic and context at Stage 2.

Differences: none recorded.

**WA2ELALA5** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Recognise that capital letters are used in titles and commas are used to separate items in lists. Ex: peas, beans, carrots and pumpkin.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Wg.02** (Stage 2, offset +0, coverage) — “Explore and use commas to separate items in lists.”

Basis: Commas to separate items in lists are covered at Stage 2 (2Wg.02). Capital letters for titles are not named anywhere in 0058.

Differences: [no-fit] Capitalisation of titles: no 0058 counterpart.

**WA2ELAP1** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (3 atom record(s): separable 3)

> Manipulate more complex sounds in spoken words and use knowledge of blending, segmenting, phoneme deletion and phoneme substitution to read and write words. Ex: proud, scratch, stick; delete [s] in snail; flag [g]->[p].

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Rw.05** (Stage 2, offset +0, coverage) — “Use phonic knowledge to decode unfamiliar words.”

Basis: Phonic knowledge to decode unfamiliar words (2Rw.05) covers the reading/writing application. Phoneme deletion and substitution as oral manipulation are not named in 0058.

Differences: [no-fit] Oral phoneme deletion/substitution: no 0058 counterpart.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA2ELAP2** — ELAP · Phonic and word knowledge · Standing: FUSED-EXEMPLAR (2 atom record(s): fused-exemplar 2)

> Use phoneme-grapheme relationships and patterns, when blending and segmenting to read and write words of one or more syllables. Ex: less common long vowels (ey, eigh, ea break, ie chief, y funny, igh, o cold, oe, ow flow, ew); r-controlled (ar, er, ir, ur); diphthongs (oi, ow now, oy); clusters (qu, spl, str, spr, tw, gh, tch); onset and rime.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Rw.05** (Stage 2, offset +0, coverage) — “Use phonic knowledge to decode unfamiliar words.”; **2Rw.06** (Stage 2, offset +0, coverage) — “Read multi-syllabic and compound words by segmenting them into syllables.”; **2Ww.01** (Stage 2, offset +0, coverage) — “Explore and use different spellings of common phonemes, including long vowel phonemes, e.g. day, rain, made, great; apple, travel, metal.”; **2Ww.08** (Stage 2, offset +0, coverage) — “Use knowledge of phonemes and spelling patterns to spell a range of common regular words correctly.”

Basis: Decoding unfamiliar words (2Rw.05), segmenting multi-syllabic and compound words (2Rw.06), different spellings of common phonemes including long vowels (2Ww.01) and spelling patterns (2Ww.08) cover the material at Stage 2.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA2ELAP3** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Understand that a sound can be represented by various letter combinations. Ex: <ee>, <ea>, <y>, <ie> all long [e]; [s] as <s>, <c>, <sc>, <ce>, <ss>; Amy/Aimee, Mark/Marc.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Ww.01** (Stage 2, offset +0, coverage) — “Explore and use different spellings of common phonemes, including long vowel phonemes, e.g. day, rain, made, great; apple, travel, metal.”; **2Rw.01** (Stage 2, offset +0, coverage) — “Identify common ways in which graphemes can be pronounced differently, e.g. how and low; hot and cold.”

Basis: Different spellings of common phonemes (2Ww.01) and graphemes pronounced differently (2Rw.01) cover one sound represented by various letter combinations, in both directions.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA2ELAP4** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Use phoneme-grapheme matches, including vowel digraphs, less common long vowel patterns, consonant clusters and silent letters, when reading and writing words of one or more syllables, including compound words. Ex: silent <k> know, <g> gnome, <t> whistle, <h> hour, <l> walk; motorcycle, whiteboard, rainbow, breakfast.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Rw.05** (Stage 2, offset +0, coverage) — “Use phonic knowledge to decode unfamiliar words.”; **2Rw.06** (Stage 2, offset +0, coverage) — “Read multi-syllabic and compound words by segmenting them into syllables.”; **2Ww.01** (Stage 2, offset +0, coverage) — “Explore and use different spellings of common phonemes, including long vowel phonemes, e.g. day, rain, made, great; apple, travel, metal.”; **4Ww.01** (Stage 4, offset +2, coverage) — “Explore and use silent letters (e.g. knife, lamb) and different spellings of words with vowel phonemes (e.g. short vowel phonemes: umbrella, young and love ('o' before 'v'); long vowel phonemes after 'w': want, war, water, word).”

Basis: Digraphs, long-vowel patterns, clusters and compound words are covered at Stage 2 (2Rw.05, 2Rw.06, 2Ww.01). Silent letters are named only at Stage 4 (4Ww.01, offset +2).

Differences: [staging] Silent letters sit at Stage 4 in 0058, two stages after the WA Year 2 placement.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA2ELAP5** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Use knowledge of spelling patterns and morphemes to read and write words whose spelling is not completely predictable from their sounds, including high-frequency words. Ex: would/could/should; walk/chalk/talk; once/only/one/lonely; two/twelve/twenty/twin/twist.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Rw.07** (Stage 2, offset +0, coverage) — “Extend the range of common words recognised on sight, including homophones and near-homophones.”; **2Ww.08** (Stage 2, offset +0, coverage) — “Use knowledge of phonemes and spelling patterns to spell a range of common regular words correctly.”; **2Ww.09** (Stage 2, offset +0, coverage) — “Spell a range of common exception words accurately.”

Basis: Sight recognition including homophones (2Rw.07), spelling patterns for regular words (2Ww.08) and common exception words spelled accurately (2Ww.09) cover words not predictable from their sounds.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA2ELAP6** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (1 atom record(s): separable 1)

> Build morphemic word families using knowledge of prefixes and suffixes. Ex: cover, covers, covered, uncover, uncovered, uncovering; discover family.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Rw.03** (Stage 2, offset +0, coverage) — “Read words with common prefixes and suffixes, including un-, dis-, re-, -er, -est, -ly, -y and -ful.”; **2Ww.06** (Stage 2, offset +0, coverage) — “Spell some words with common prefixes and suffixes, including un-, dis-, -er, -est, -ful and -ly.”

Basis: Reading words with common prefixes and suffixes (2Rw.03) and spelling words with common prefixes and suffixes (2Ww.06) cover building morphemic word families at Stage 2.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA2ELICO1** — ELICO · Literature and contexts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Discuss how characters, events and settings are connected in literature created by Aboriginal and Torres Strait Islander, wide-ranging Australian and world authors and illustrators. Ex: characters' connection to Country; predicting from a setting.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Ri.08** (Stage 2, offset +0, coverage) — “Describe story settings and characters.”

Basis: Describing story settings and characters (2Ri.08) covers the literary material at Stage 2. The author-corpus specification is Australian-side content with no 0058 counterpart.

Differences: [no-fit] Author-corpus specification (Aboriginal and Torres Strait Islander, Australian and world authors): no 0058 counterpart.

Dialect routing: AUSTRALIAN CONTENT — the specified author corpus is Australian; no international rendering applies.

**WA2ELIEN1** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify features of literary texts, such as characters, events and settings, and give reasons for personal preferences. Ex: a favourite character, with reasons.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Ri.03** (Stage 2, offset +0, coverage) — “Identify the characteristics of simple stories.”; **2Ri.08** (Stage 2, offset +0, coverage) — “Describe story settings and characters.”; **5Ra.02** (Stage 5, offset +3, coverage) — “Express personal responses to texts, including predictions, opinions and reflections.”

Basis: Characteristics of simple stories (2Ri.03) and describing settings and characters (2Ri.08) are covered at Stage 2. Giving reasons for personal preferences in reading is named at Stage 5 (5Ra.02, offset +3).

Differences: [staging] Personal preferences with reasons sit in the Ra strand from Stage 5 in 0058.

**WA2ELIEX1** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Discuss the characters, settings and events of a range of texts and identify how language is used to present these features in different ways. Ex: language describing a setting in a poem; action verbs portraying events; portrayal across Aboriginal and Torres Strait Islander oral traditions.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Ri.08** (Stage 2, offset +0, coverage) — “Describe story settings and characters.”; **2Rv.04** (Stage 2, offset +0, coverage) — “Explore and comment on sounds and words in texts, including adjectives.”

Basis: Describing story settings and characters (2Ri.08) and commenting on sounds and words in texts including adjectives (2Rv.04) cover discussing characters, settings, events and the language presenting them at Stage 2.

Differences: none recorded.

**WA2ELIEX2** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify, reproduce and experiment with rhythmic sound and word patterns in literary texts, including stories, poems, chants, rhymes and songs.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Ri.16** (Stage 2, offset +0, coverage) — “Talk about patterns in simple stories and poems, e.g. rhyme, repetition.”

Basis: Patterns in simple stories and poems, e.g. rhyme and repetition (2Ri.16), covers rhythmic sound and word patterns in literary texts at Stage 2.

Differences: none recorded.

**WA2ELICR1** — ELICR · Creating literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Create and edit literary texts by adapting structures and language features of literary texts through drawing, writing, performance and digital tools. Ex: a well-known poem or story into a sequence of images.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Wc.01** (Stage 2, offset +0, coverage) — “Begin to write simple stories and poems, including using the structures of familiar stories and poems.”; **2Wp.05** (Stage 2, offset +0, coverage) — “Read own writing to others and share ideas for improvements.”

Basis: Writing stories and poems using the structures of familiar texts (2Wc.01) and reading own writing to others and sharing ideas for improvements (2Wp.05) cover creating and editing literary texts by adaptation at Stage 2.

Differences: [naming] WA bundles drawing, performance and digital modes into the code; 0058 carries the writing material in Wc/Wp.

**WA2ELYT1** — ELYT · Texts in context · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify how similar topics and information are presented in different types of texts. Ex: procedures organised differently; comparing texts on a common topic.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Ri.05** (Stage 2, offset +0, coverage) — “Begin to show awareness that different non-fiction text types have different purposes and begin to identify their features.”; **2Rs.02** (Stage 2, offset +0, coverage) — “Explore and recognise the features of text structure in a range of different fiction and non-fiction texts, including simple poems.”

Basis: Purposes and features of non-fiction text types (2Ri.05) and features of text structure across fiction and non-fiction (2Rs.02) cover how topics and information are presented in different text types at Stage 2.

Differences: none recorded.

**WA2ELYI1** — ELYI · Interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use interaction skills when engaging with topics, actively listening to others, receiving instructions and extending own ideas, speaking appropriately, expressing and responding to opinions, making statements, and giving instructions.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2SLg.02** (Stage 2, offset +0, coverage) — “Show understanding of the opinions of others.”; **2SLg.04** (Stage 2, offset +0, coverage) — “Take turns in speaking, adding relevant information.”; **2SLs.01** (Stage 2, offset +0, coverage) — “Listen and respond appropriately, including recalling the main points.”

Basis: Understanding the opinions of others (2SLg.02), taking turns and adding relevant information (2SLg.04) and listening and responding appropriately including recalling main points (2SLs.01) cover the interaction skills at Stage 2.

Differences: none recorded.

**WA2ELYA1** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify the purpose and audience of imaginative, informative and persuasive texts. Ex: child-friendly advertisements.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Ri.05** (Stage 2, offset +0, coverage) — “Begin to show awareness that different non-fiction text types have different purposes and begin to identify their features.”; **3Wc.06** (Stage 3, offset +1, coverage) — “Develop writing of a range of text types for a specified audience, using appropriate content and language.”

Basis: Purposes of non-fiction text types (2Ri.05) are covered at Stage 2. Identifying the AUDIENCE of texts in reading is not named in 0058; audience appears on the production side (3Wc.06 writing for a specified audience, offset +1; 3SLm.05 audience awareness in speaking).

Differences: [no-fit] Audience identification in reading: no 0058 counterpart at this stage; audience is a production-side concept in 0058.

**WA2ELYA2** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Read texts with phrasing and fluency combining phonic, word and grammatical knowledge, and monitor meaning using text processing strategies. Ex: blending/segmenting with known patterns; high-frequency automaticity; base word within a larger word; punctuation and word order for fluency.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Rw.04** (Stage 2, offset +0, coverage) — “Read familiar words quickly and accurately, usually without audible sounding and blending.”; **2Rw.05** (Stage 2, offset +0, coverage) — “Use phonic knowledge to decode unfamiliar words.”; **2SLp.01** (Stage 2, offset +0, coverage) — “Read familiar stories and poems aloud with fluency and expression.”

Basis: Reading familiar words quickly and accurately without audible sounding out (2Rw.04), decoding unfamiliar words (2Rw.05) and reading familiar stories and poems aloud with fluency and expression (2SLp.01) cover the fluency core at Stage 2. Monitoring meaning while reading is not named in 0058.

Differences: [no-fit] Meaning-monitoring while reading: no 0058 counterpart.

**WA2ELYA3** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use comprehension strategies, such as visualising, predicting, connecting, summarising, monitoring and questioning when listening, reading and viewing to build literal and inferred meaning in a range of texts for different purposes. Ex: connections to a character's motives; predictions in fables/Aboriginal tales; sharing clues when discussing inferences.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Ri.07** (Stage 2, offset +0, coverage) — “Identify and use the main events to retell a story verbally.”; **2Ri.11** (Stage 2, offset +0, coverage) — “Predict story endings.”; **2Ri.12** (Stage 2, offset +0, coverage) — “Make simple inferences based on what is said or done in a text.”

Basis: Retelling using main events (2Ri.07), predicting story endings (2Ri.11) and making simple inferences (2Ri.12) cover parts of the strategy set at Stage 2. Visualising is not named in 0058, and the strategy-set frame is WA-side.

Differences: [no-fit] Visualising as a named comprehension strategy: no 0058 counterpart. [naming] WA's named strategy set vs 0058's individually named reading behaviours.

**WA2ELYC1** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create and edit short imaginative, informative and persuasive written and/or multimodal texts for familiar audiences, using text structure appropriate to purpose, simple and compound sentences, noun groups and verb groups, topic-specific vocabulary, simple punctuation and correct spelling of some common two-syllable words. Ex: diagrams in an informative text; detailed descriptions in a narrative.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2Wc.02** (Stage 2, offset +0, coverage) — “Plan writing through discussion, e.g. talking about the setting and characters before writing a story.”; **2Wc.04** (Stage 2, offset +0, coverage) — “Begin to write for a purpose using basic language and features appropriate for the text type.”; **2Wc.05** (Stage 2, offset +0, coverage) — “Include additional information to develop some ideas when writing non-fiction texts.”; **2Wg.05** (Stage 2, offset +0, coverage) — “Write simple sentences, and multi-clause sentences using and, but, or.”; **2Wp.06** (Stage 2, offset +0, coverage) — “Begin to proofread for errors by re-reading own writing aloud (e.g. sentence punctuation, verb forms).”

Basis: Planning through discussion (2Wc.02), writing for a purpose with text-type features (2Wc.04), developing ideas in non-fiction (2Wc.05), simple and multi-clause sentences (2Wg.05) and proofreading by re-reading (2Wp.06) cover planning, creating and editing short texts at Stage 2.

Differences: [naming] WA 'noun groups / verb groups' inside the creation code vs 0058 'noun phrases / verb forms'.

**WA2ELYC2** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Create, rehearse and deliver short oral and/or multimodal presentations to inform or tell stories for familiar audiences and purposes, using text structure appropriate to purpose and topic-specific vocabulary, and varying tone, volume and pace.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **2SLp.04** (Stage 2, offset +0, coverage) — “Deliver a short presentation in a familiar context about a chosen object or event.”; **2SLm.01** (Stage 2, offset +0, coverage) — “Speak clearly and confidently with familiar people.”; **2SLm.03** (Stage 2, offset +0, coverage) — “Use relevant vocabulary to describe events and feelings.”

Basis: Delivering a short presentation in a familiar context (2SLp.04), speaking clearly and confidently (2SLm.01) and using relevant vocabulary (2SLm.03) cover rehearsed oral presentations at Stage 2.

Differences: none recorded.

**WA2ELYC3** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Write words legibly and with growing fluency using unjoined lower- and upper-case letters.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Wp.01** (Stage 2, offset +0, coverage) — “Ensure consistency in formation, size and proportion of letters and the spacing of words.”

Basis: Consistency in formation, size and proportion of letters and spacing of words (2Wp.01) covers legible, fluent letter formation at Stage 2. WA specifies unjoined letters at Year 2; 0058 expects knowledge of joining at the same stage (2Wp.02).

Differences: [staging] Handwriting staging differs: WA unjoined through Year 2, joined from Year 3; 0058 joining from Stage 1-2.

**WA2ELYC4** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use features of digital tools to create or add to texts. Ex: creating a story using a suitable app.

Carry: **NOT CARRIED.**

Cambridge: **2Wp.04** (Stage 2, offset +0, nearest) — “Present text in a range of different ways, e.g. diagrams with typed labels, storyboards with handwritten captions.”

Basis: Creating texts with digital tools is not an 0058 objective. Nearest: 2Wp.04 (presenting text in different ways, e.g. diagrams with typed labels, storyboards).

Differences: [no-fit] Digital-tool creation: no 0058 counterpart.

### Year 3

**WA3ELAI1** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that cooperation with others depends on shared understanding of social conventions, including turn-taking language, which vary according to the degree of formality. Ex: group work cooperation; social conventions of other cultures.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3SLg.03** (Stage 3, offset +0, coverage) — “Extend a discussion by contributing relevant comments.”; **3SLg.04** (Stage 3, offset +0, coverage) — “Take turns in a discussion, acknowledging what others have said.”; **6SLm.01** (Stage 6, offset +3, coverage) — “Adapt pace and tone of speech appropriately in formal and informal contexts.”

Basis: Extending a discussion with relevant comments (3SLg.03) and taking turns while acknowledging what others have said (3SLg.04) cover cooperative interaction at Stage 3. Formal and informal contexts for speech are named at Stage 6 (6SLm.01, offset +3).

Differences: [staging] Formality as a named dimension of speech sits at Stage 6 in 0058.

**WA3ELAI2** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how the language of evaluation and emotion, such as modal verbs, can be varied to be more or less forceful. Ex: could, should, will, must on a continuum.

Carry: **NOT CARRIED.**

Cambridge: **5Rg.05** (Stage 5, offset +2, nearest) — “Explore how different modal verbs express degrees of possibility, e.g. should, would, could.”

Basis: Nothing at Stage 3 covers modal verbs or degrees of force in evaluation. The material exists in 0058 at Stage 5 (5Rg.05: how different modal verbs express degrees of possibility; 5Wg.05 use — offset +2) but is not carried at the WA stage.

Differences: [staging] Modal verbs and degrees of possibility/force sit at Stage 5 in 0058, two stages after the WA Year 3 placement.

**WA3ELAT1** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Describe how texts across learning areas are organised into stages and use language features relevant to their purpose. Ex: stages in reports; persuasive features (modal verbs, cause-effect conjunctions, connectives); diagrams in procedures.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3Rs.02** (Stage 3, offset +0, coverage) — “Explore and recognise the key features of text structure in a range of different fiction and non-fiction texts, including poems and playscripts.”; **3Ri.05** (Stage 3, offset +0, coverage) — “Identify, discuss and compare the purposes and features of different non-fiction text types, including how texts engage the reader.”

Basis: Key features of text structure across fiction and non-fiction (3Rs.02) and the purposes and features of non-fiction text types (3Ri.05) cover texts organised into stages with purpose-relevant language features.

Differences: [naming] WA 'stages' of a text vs 0058 'key features of text structure'.

**WA3ELAT2** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that paragraphs are a key organisational feature of the stages of written texts, grouping related information together. Ex: classifying facts for a report; paragraphs in a narrative.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3Rs.03** (Stage 3, offset +0, coverage) — “Explore and recognise different ways that information is organised in texts, including paragraphs, sections and chapters, and bulleted and numbered lists.”

Basis: Ways information is organised in texts, including paragraphs, sections and chapters (3Rs.03) cover paragraphs as the organisational feature grouping related information.

Differences: none recorded.

**WA3ELAT3** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify the purpose of layout features in print and digital texts, and the words and symbols used for navigation.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Rs.03** (Stage 3, offset +0, coverage) — “Explore and recognise different ways that information is organised in texts, including paragraphs, sections and chapters, and bulleted and numbered lists.”; **5Wp.03** (Stage 5, offset +2, coverage) — “Begin to choose appropriate ways to lay out and present texts to suit the purpose and audience (handwritten, printed and onscreen).”

Basis: Information organisation including bulleted and numbered lists (3Rs.03) is covered at Stage 3. Choosing layout and presentation for purpose and audience is named on the production side at Stage 5 (5Wp.03, offset +2). The purpose of layout and navigation features in digital texts is not named in 0058.

Differences: [staging] Layout-for-purpose sits at Stage 5 in 0058, on the production side. [no-fit] Digital navigation symbols/features: no 0058 counterpart.

**WA3ELALA1** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that sentences are usually made up of clauses, and the subject and verb within the clauses need to agree. Ex: The boy was running fast because the dogs were chasing him.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Rg.06** (Stage 3, offset +0, coverage) — “Explore in texts, and understand, the grammar of multi-clause sentences, including conditional sentences.”; **4Rg.10** (Stage 4, offset +1, coverage) — “Explore in texts, and understand, subject-verb agreement.”

Basis: The grammar of multi-clause sentences is covered at Stage 3 (3Rg.06). Subject-verb agreement is named at Stage 4 (4Rg.10, offset +1).

Differences: [staging] Subject-verb agreement sits at Stage 4 in 0058.

**WA3ELALA2** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how verbs represent different processes for doing, feeling, thinking, saying and relating. Ex: walk; love; wonder; whisper; are; alternatives for did/said.

Carry: **NOT CARRIED.**

Cambridge: **3Rg.07** (Stage 3, offset +0, nearest) — “Explore the purpose and grammar of nouns, verbs and adjectives in sentences.”

Basis: The classification of verbs by process type (doing, feeling, thinking, saying, relating) is Australian functional-grammar material. 0058 explores the purpose and grammar of verbs (3Rg.07, nearest) but names no process-type taxonomy at any stage.

Differences: [no-fit] Verb process types (material/mental/verbal/relational processes): no 0058 counterpart.

**WA3ELALA3** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that verbs are anchored in time through tense. Ex: arrived, is arriving, will arrive — past, present, future.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Rg.10** (Stage 3, offset +0, coverage) — “Explore and identify past and present verb forms in texts, including irregular verbs.”; **3Rg.11** (Stage 3, offset +0, coverage) — “Identify common irregular verb forms in the past tense and relate them to the present tense.”; **4Rg.09** (Stage 4, offset +1, coverage) — “Explore and understand how past, present and future verb forms are used in texts.”

Basis: Past and present verb forms including irregular verbs are covered at Stage 3 (3Rg.10, 3Rg.11). Future verb forms are named at Stage 4 (4Rg.09, offset +1).

Differences: [staging] Future forms sit at Stage 4 in 0058.

**WA3ELALA4** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify the effect on audiences of techniques, such as shot size, vertical camera angle and layout in picture books, advertisements and film segments. Ex: close-ups create familiarity; high angle; reading pathways in infographics/webpages.

Carry: **NOT CARRIED.**

Cambridge: **3Ri.02** (Stage 3, offset +0, nearest) — “Read and explore a range of fiction genres, poems and playscripts, including identifying the contribution of any visual elements or multimedia.”

Basis: Filmic and layout techniques (shot size, vertical camera angle, reading pathways) and their effect on audiences are not named in 0058. Nearest: 3Ri.02 (contribution of visual elements or multimedia in fiction genres, poems and playscripts).

Differences: [no-fit] Shot size, camera angle and layout-pathway analysis: no 0058 counterpart.

**WA3ELALA5** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Extend topic-specific and technical vocabulary and know that words can have different meanings in different contexts.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Wv.01** (Stage 3, offset +0, coverage) — “Use specialised vocabulary accurately to match a familiar topic.”; **3Rv.01** (Stage 3, offset +0, coverage) — “Deduce the meanings of unfamiliar words from their context.”; **5Ww.06** (Stage 5, offset +2, coverage) — “Explore and use accurately words that have the same spelling but different meanings (homonyms), e.g. wave (hand gesture, hair curl, sea movement, etc.).”

Basis: Specialised vocabulary for a topic (3Wv.01) and deducing word meanings from context (3Rv.01) are covered at Stage 3. Words with the same spelling but different meanings are named at Stage 5 (5Ww.06, offset +2).

Differences: [staging] Polysemy/homonymy as named material sits at Stage 5 in 0058.

**WA3ELALA6** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that apostrophes signal missing letters in contractions, and apostrophes are used to show singular and plural possession. Ex: your/you're, its/it's, theirs/there's, whose/who's; the girl's hat vs the girls' hats.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Rg.03** (Stage 3, offset +0, coverage) — “Explore in texts, and understand, the use of apostrophes to mark omission of letters in shortened forms, e.g. can't, don't.”; **3Wg.02** (Stage 3, offset +0, coverage) — “Use apostrophes to mark omission of letters in shortened forms, e.g. can't, don't.”; **4Wg.03** (Stage 4, offset +1, coverage) — “Use apostrophes for singular and plural possession.”

Basis: Apostrophes for omission in shortened forms are covered at Stage 3 (3Rg.03, 3Wg.02). Apostrophes for singular and plural possession are named at Stage 4 (4Wg.03, offset +1).

Differences: [staging] Possessive apostrophes sit at Stage 4 in 0058.

**WA3ELAP1** — ELAP · Phonic and word knowledge · Standing: FUSED-EXEMPLAR (2 atom record(s): fused-exemplar 2)

> Understand how to apply knowledge of phoneme-grapheme relationships, syllables, and blending and segmenting to fluently read and write multisyllabic words with more complex letter patterns. Ex: <ch> machine, <squ> squash, <dge> edge, <shr> shrink; <oo>, <ui>, <ough>, <eigh>, <eo>, <oe>, <ou>; r-controlled <air>, <are>, <ear>, <ore>, <our>, <aw>, <augh>.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3Rw.03** (Stage 3, offset +0, coverage) — “Use effective strategies to read unfamiliar words, including using phonic knowledge, segmenting and contextual information.”; **3Ww.05** (Stage 3, offset +0, coverage) — “Use effective strategies, including spelling patterns, visual memory, mnemonics and segmenting, to spell some unfamiliar regular and exception words correctly (including for compound words).”

Basis: Effective strategies to read unfamiliar words including phonic knowledge and segmenting (3Rw.03) and spelling strategies including segmenting (3Ww.05) cover fluent reading and writing of multisyllabic words with complex patterns.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA3ELAP2** — ELAP · Phonic and word knowledge · Standing: FUSED-STATEMENT (1 atom record(s): fused-statement 1)

> Use phoneme-grapheme relationships and less common letter patterns to spell words. Ex: <y> as short [i] gym / long [i] cycle; [sh] as <s> sugar, <ss> tissue; final <le> table; final [r] author, dollar.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3Ww.01** (Stage 3, offset +0, coverage) — “Explore and use common ways in which consonant phonemes can be represented, e.g. jar, giraffe, age, bridge; cat, kitten, brick.”; **3Ww.05** (Stage 3, offset +0, coverage) — “Use effective strategies, including spelling patterns, visual memory, mnemonics and segmenting, to spell some unfamiliar regular and exception words correctly (including for compound words).”

Basis: Common ways consonant phonemes can be represented (3Ww.01) and spelling strategies including spelling patterns (3Ww.05) cover less common letter patterns for spelling.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA3ELAP3** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (1 atom record(s): separable 1)

> Recognise and know how to write most high-frequency words, including some homophones. Ex: there/their/they're; to/too/two; here/hear; our/hour; knight/night; mail/male; made/maid; sale/sail.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3Rw.04** (Stage 3, offset +0, coverage) — “Extend the range of common words recognised on sight, including homophones and near-homophones.”; **3Ww.04** (Stage 3, offset +0, coverage) — “Spell common homophones correctly to match their meaning, including to, two, too and right, write.”

Basis: Sight recognition including homophones (3Rw.04) and spelling common homophones correctly to match meaning (3Ww.04) cover high-frequency words including homophones.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA3ELAP4** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Understand how to apply knowledge of common base words, prefixes, suffixes and generalisations for adding a suffix to a base word to read and comprehend new multimorphemic words. Ex: uneventful = un + event + ful; happy/unhappy; <es> plurals; doubling final consonant before <ing> (hop, knit, sit).

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Ww.02** (Stage 3, offset +0, coverage) — “Use recognition of long and short vowel sounds and spelling rules to add -s, -ed and -ing to verbs, including omitting -e before -ing, and doubling consonants where necessary.”; **3Ww.03** (Stage 3, offset +0, coverage) — “Spell words with a range of common prefixes and suffixes, including re-, in-, -ment, -ness and -less.”; **5Rv.01** (Stage 5, offset +2, coverage) — “Deduce the meanings of unfamiliar words, including using context and knowledge of root words, prefixes and suffixes.”

Basis: Suffix-addition generalisations (3Ww.02) and spelling with prefixes and suffixes (3Ww.03) are covered at Stage 3. Using root words, prefixes and suffixes to deduce the meanings of new multimorphemic words is named at Stage 5 (5Rv.01, offset +2).

Differences: [staging] Morphology-for-comprehension sits at Stage 5 in 0058.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA3ELICO1** — ELICO · Literature and contexts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Discuss characters, events and settings in different contexts in literature by Aboriginal and Torres Strait Islander, wide-ranging Australian and world authors and illustrators. Ex: portrayals of mothers and fathers; settings in Aboriginal and Torres Strait Islander traditional oral narratives.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Ri.08** (Stage 3, offset +0, coverage) — “Explain how settings and characters are developed in a story.”

Basis: How settings and characters are developed in a story (3Ri.08) covers the literary material at Stage 3. The author-corpus specification is Australian-side content with no 0058 counterpart.

Differences: [no-fit] Author-corpus specification: no 0058 counterpart.

Dialect routing: AUSTRALIAN CONTENT — the specified author corpus is Australian; no international rendering applies.

**WA3ELIEN1** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Discuss connections between personal experiences and character experiences in literary texts and share personal preferences. Ex: a personal connection to a character.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Ri.12** (Stage 3, offset +0, coverage) — “Make inferences from texts, including about the feelings, thoughts and motives of story characters.”; **5Ra.02** (Stage 5, offset +2, coverage) — “Express personal responses to texts, including predictions, opinions and reflections.”

Basis: Inferences including characters' feelings, thoughts and motives (3Ri.12) are covered at Stage 3. Connections between personal experience and a text, and sharing personal preferences, are named at Stage 5 (5Ra.02, offset +2).

Differences: [staging] Personal-response reading sits at Stage 5 in 0058.

**WA3ELIEX1** — ELIEX · Examining literature · Standing: SEPARABLE (2 atom record(s): separable 2)

> Discuss how an author uses language and illustrations to portray characters and settings in texts, and explore how the settings and events influence the mood of the narrative. Ex: changing a setting and reflecting on events and mood.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Ri.08** (Stage 3, offset +0, coverage) — “Explain how settings and characters are developed in a story.”; **3Ri.02** (Stage 3, offset +0, coverage) — “Read and explore a range of fiction genres, poems and playscripts, including identifying the contribution of any visual elements or multimedia.”; **5Rv.05** (Stage 5, offset +2, coverage) — “Comment on a writer's choice of language, including how it conveys feeling and mood.”

Basis: How settings and characters are developed (3Ri.08) and the contribution of visual elements (3Ri.02) are covered at Stage 3. Language conveying feeling and mood is named at Stage 5 (5Rv.05, offset +2).

Differences: [staging] Mood-effect of language choices sits at Stage 5 in 0058.

**WA3ELIEX2** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Discuss the effects of some literary devices used to enhance meaning and shape the reader's reaction, such as rhythm and onomatopoeia in literary texts, including poetry and prose.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3Rv.07** (Stage 3, offset +0, coverage) — “Identify simple figurative language in texts, including sound effects and simple onomatopoeia.”

Basis: Simple figurative language in texts, including sound effects and simple onomatopoeia (3Rv.07), covers literary sound devices and their effects at Stage 3.

Differences: none recorded.

**WA3ELICR1** — ELICR · Creating literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Create and edit imaginative texts, using or adapting language features, characters, settings, plot structures and ideas encountered in literary texts. Ex: a script from familiar characters/settings; rewriting a poem as a story.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3Wc.01** (Stage 3, offset +0, coverage) — “Develop creative writing in a range of different genres of fiction and types of poems.”; **3Wc.03** (Stage 3, offset +0, coverage) — “Develop descriptions of settings and characters when writing stories.”; **3Wc.04** (Stage 3, offset +0, coverage) — “Write a simple playscript based on a given narrative.”

Basis: Creative writing across fiction genres and poem types (3Wc.01), descriptions of settings and characters (3Wc.03) and a playscript based on a given narrative (3Wc.04) cover creating imaginative texts from literary models at Stage 3.

Differences: none recorded.

**WA3ELYT1** — ELYT · Texts in context · Standing: SEPARABLE (1 atom record(s): separable 1)

> Recognise how texts can be created for similar purposes but different audiences. Ex: advertisements/infographics made differently for adults and children.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Ri.05** (Stage 3, offset +0, coverage) — “Identify, discuss and compare the purposes and features of different non-fiction text types, including how texts engage the reader.”; **3Wc.06** (Stage 3, offset +0, coverage) — “Develop writing of a range of text types for a specified audience, using appropriate content and language.”

Basis: Purposes and features of non-fiction text types including how texts engage the reader (3Ri.05) cover purpose at Stage 3. Texts differentiated by AUDIENCE in reading is not named in 0058; audience is carried on the production side (3Wc.06).

Differences: [no-fit] Audience differentiation in reading: no 0058 counterpart.

**WA3ELYI1** — ELYI · Interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use interaction skills to contribute to conversations and discussions to share information and ideas, recognising the value of others' contributions and responding through comments, recounts and summaries of information.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3SLg.03** (Stage 3, offset +0, coverage) — “Extend a discussion by contributing relevant comments.”; **3SLg.04** (Stage 3, offset +0, coverage) — “Take turns in a discussion, acknowledging what others have said.”

Basis: Extending a discussion with relevant comments (3SLg.03) and taking turns while acknowledging what others have said (3SLg.04) cover interaction skills for conversations and discussions at Stage 3.

Differences: none recorded.

**WA3ELYA1** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify the purpose and audience of some language features and/or images in imaginative, informative and persuasive texts. Ex: why a table/diagram is included; bright colours and a catchy jingle in an advertisement.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3Ri.02** (Stage 3, offset +0, coverage) — “Read and explore a range of fiction genres, poems and playscripts, including identifying the contribution of any visual elements or multimedia.”; **3Ri.05** (Stage 3, offset +0, coverage) — “Identify, discuss and compare the purposes and features of different non-fiction text types, including how texts engage the reader.”; **3Rv.04** (Stage 3, offset +0, coverage) — “Explore and comment on words in texts that make an impact on the reader, including noun phrases and adjectives.”

Basis: The contribution of visual elements or multimedia (3Ri.02), purposes and features of non-fiction types including how texts engage the reader (3Ri.05) and words that make an impact on the reader (3Rv.04) cover the purpose of language features and images at Stage 3.

Differences: none recorded.

**WA3ELYA2** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Read a range of texts combining phonic, semantic and grammatical knowledge to read accurately and fluently, re-reading and self-correcting when required. Ex: "The man rode on a house (horse)"; morphemic knowledge for base words/affixes; syllabification; tense to monitor meaning.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Rw.03** (Stage 3, offset +0, coverage) — “Use effective strategies to read unfamiliar words, including using phonic knowledge, segmenting and contextual information.”; **3Rg.01** (Stage 3, offset +0, coverage) — “Use knowledge of punctuation and grammar to read familiar texts with understanding.”

Basis: Effective strategies to read unfamiliar words including phonic knowledge, segmenting and contextual information (3Rw.03) and using punctuation and grammar to read with understanding (3Rg.01) cover accurate reading at Stage 3. Re-reading and self-correcting as named monitoring behaviours are not in 0058.

Differences: [no-fit] Self-correction as a named reading behaviour: no 0058 counterpart.

**WA3ELYA3** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use comprehension strategies, such as visualising, predicting, connecting, summarising, monitoring and questioning when listening, reading and viewing to build literal and inferred meaning, and begin to evaluate texts by drawing on a growing knowledge of context, text structures and language features. Ex: connections for inferences; evaluating whether an informative text's structure suits its purpose; key words to summarise; choosing books by genre.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **3Ri.07** (Stage 3, offset +0, coverage) — “Identify the main points or gist from reading a text.”; **3Ri.12** (Stage 3, offset +0, coverage) — “Make inferences from texts, including about the feelings, thoughts and motives of story characters.”; **3Ri.05** (Stage 3, offset +0, coverage) — “Identify, discuss and compare the purposes and features of different non-fiction text types, including how texts engage the reader.”

Basis: Main points or gist (3Ri.07), inferences including characters' feelings and motives (3Ri.12) and how texts engage the reader (3Ri.05) cover parts of the material at Stage 3. Visualising is not named in 0058; text evaluation is carried only in the engagement terms of 3Ri.05.

Differences: [no-fit] Visualising as a named comprehension strategy: no 0058 counterpart. [naming] WA's named strategy set vs 0058's individually named reading behaviours.

**WA3ELYC1** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, edit and publish imaginative, informative and persuasive written and multimodal texts, using visual features, appropriate form and layout, with ideas grouped in simple paragraphs, mostly correct tense, topic-specific vocabulary and correct spelling of most high-frequency and phonetically regular words.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3Wc.02** (Stage 3, offset +0, coverage) — “Plan and record main points and ideas before writing.”; **3Wc.05** (Stage 3, offset +0, coverage) — “Develop writing for a purpose using language and features appropriate for a range of text types.”; **3Wc.06** (Stage 3, offset +0, coverage) — “Develop writing of a range of text types for a specified audience, using appropriate content and language.”; **3Ws.02** (Stage 3, offset +0, coverage) — “Begin to organise similar ideas in paragraphs and sections.”; **3Wp.04** (Stage 3, offset +0, coverage) — “Evaluate own and others' writing, suggesting improvements for sense, accuracy and content.”

Basis: Planning and recording main points (3Wc.02), writing for a purpose across text types (3Wc.05), writing for a specified audience (3Wc.06), organising ideas in paragraphs and sections (3Ws.02) and evaluating writing (3Wp.04) cover plan-create-edit-publish at Stage 3.

Differences: none recorded.

**WA3ELYC2** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, rehearse and deliver short oral and/or multimodal presentations to inform, express opinions or tell stories, using a clear structure, details to elaborate ideas, topic-specific and precise vocabulary, visual features, and appropriate tone, pace, pitch and volume.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3SLp.05** (Stage 3, offset +0, coverage) — “Plan and deliver a presentation independently on a familiar subject in a familiar context.”; **3SLm.02** (Stage 3, offset +0, coverage) — “Select appropriate information, with appropriate detail, as needed.”; **3SLm.05** (Stage 3, offset +0, coverage) — “Show awareness of an audience, e.g. by adapting language and tone to engage them.”

Basis: Planning and delivering a presentation independently (3SLp.05), selecting appropriate information with appropriate detail (3SLm.02) and audience awareness (3SLm.05) cover structured oral presentations at Stage 3.

Differences: none recorded.

**WA3ELYC3** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Write words using joined letters that are clearly formed and consistent in size.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **3Wp.01** (Stage 3, offset +0, coverage) — “Begin to write legibly and fluently.”; **2Wp.02** (Stage 2, offset -1, coverage) — “Know how to join letters and which letters are best left unjoined.”

Basis: Beginning to write legibly and fluently (3Wp.01) with knowing how to join letters (2Wp.02, offset -1) covers joined, clearly formed letters at the WA Year 3 point.

Differences: [staging] 0058 introduces joining at Stage 2; WA introduces it at Year 3.

**WA3ELYC4** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use features of digital tools to create or add to texts for a purpose. Ex: a flowchart in an informative text; music added to a multimodal text to build mood.

Carry: **NOT CARRIED.**

Cambridge: **3Wp.03** (Stage 3, offset +0, nearest) — “Explore and use different ways of laying out and presenting texts to suit the purpose and audience (handwritten, printed and onscreen).”

Basis: Creating texts with digital tools is not an 0058 objective. Nearest: 3Wp.03 (ways of laying out and presenting texts — handwritten, printed and onscreen).

Differences: [no-fit] Digital-tool creation: no 0058 counterpart.

### Year 4

**WA4ELAI1** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explore language used to develop relationships in formal and informal situations. Ex: formal tone at an assembly; developing, maintaining and repairing peer interactions in group work.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4SLm.05** (Stage 4, offset +0, coverage) — “Show awareness of an audience, e.g. by adapting language and tone to engage them.”; **6SLm.01** (Stage 6, offset +2, coverage) — “Adapt pace and tone of speech appropriately in formal and informal contexts.”

Basis: Audience awareness — adapting language and tone to engage (4SLm.05) — is covered at Stage 4. Formal and informal contexts are named at Stage 6 (6SLm.01, offset +2).

Differences: [staging] Formality/register sits at Stage 6 in 0058.

**WA4ELAI2** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify the subjective language of opinion and feeling, and the objective language of factual reporting. Ex: I believe... / Many people may disagree but...; he has five cats -> he has too many cats; fact vs opinion labelling.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Ri.12** (Stage 4, offset +0, coverage) — “Begin to distinguish between fact and opinion in texts.”; **4Wc.10** (Stage 4, offset +0, coverage) — “Adopt a viewpoint in non-fiction writing that is appropriate for the purpose and audience.”

Basis: Beginning to distinguish between fact and opinion in texts (4Ri.12) and adopting a viewpoint in non-fiction writing appropriate to purpose and audience (4Wc.10) cover subjective and objective language at Stage 4.

Differences: [naming] WA 'subjective/objective language' vs 0058 'fact and opinion / viewpoint'.

**WA4ELAT1** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify how texts across learning areas are typically organised into stages and phases and use language features appropriate to purpose. Ex: narrative opening stage and phases (description, dialogue, action); phases in a review's analysis stage; report features (action verbs, linking verbs, tense, technical vocabulary); maps in a place description.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Rs.01** (Stage 4, offset +0, coverage) — “Explore and describe the main stages in a text from introduction to conclusion.”; **4Rs.02** (Stage 4, offset +0, coverage) — “Explore and recognise the key features of text structure in a range of different fiction and non-fiction texts, including poems and playscripts.”

Basis: The main stages in a text from introduction to conclusion (4Rs.01) and key features of text structure (4Rs.02) cover texts organised into stages with purpose-appropriate features.

Differences: [naming] WA 'stages and phases' vs 0058 'main stages / key features'; 'phases' within stages is WA metalanguage.

**WA4ELAT2** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify how text connectives, including temporal and conditional words, and topic word associations, are used to sequence and connect ideas. Ex: first, later, finally, next morning; however, though, on the other hand, even so; desert, sand, heat, nocturnal, water.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Rs.04** (Stage 4, offset +0, coverage) — “Explore and recognise how points are sequenced and linked to develop ideas within and between paragraphs.”; **4Rg.04** (Stage 4, offset +0, coverage) — “Explore in texts the use of different connectives in multi-clause sentences.”

Basis: How points are sequenced and linked within and between paragraphs (4Rs.04) and connectives in multi-clause sentences (4Rg.04) cover text connectives and word associations sequencing and connecting ideas.

Differences: [naming] WA 'text connectives / topic word associations' vs 0058 'sequenced and linked / connectives'.

**WA4ELAT3** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify text navigation features of print and digital texts that enhance readability, including headlines, drop-down menus, links, graphics and layout.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4Rs.03** (Stage 4, offset +0, coverage) — “Explore and recognise how ideas are organised in paragraphs and sections.”; **5Wp.03** (Stage 5, offset +1, coverage) — “Begin to choose appropriate ways to lay out and present texts to suit the purpose and audience (handwritten, printed and onscreen).”

Basis: Organisation of ideas in paragraphs and sections (4Rs.03) is the nearest structural coverage at Stage 4, and layout/presentation choices sit at Stage 5 (5Wp.03, offset +1). Navigation features that enhance readability (headlines, menus, links, graphics) are not named as reading material in 0058.

Differences: [no-fit] Text navigation features for readability (including digital menus and links): no 0058 counterpart.

**WA4ELALA1** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that complex sentences contain one independent clause and at least one dependent clause typically joined by a subordinating conjunction to create relationships, such as time and causality. Ex: The weavers promised to make the Emperor new clothes even though they had no intention of doing so; causality because/since/as/so that; time after/before/when/as long as/whenever/until.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Rg.04** (Stage 4, offset +0, coverage) — “Explore in texts the use of different connectives in multi-clause sentences.”; **4Wg.05** (Stage 4, offset +0, coverage) — “Write multi-clause sentences using a range of connectives.”

Basis: Connectives in multi-clause sentences (4Rg.04) and writing multi-clause sentences using a range of connectives (4Wg.05) cover the complex-sentence material, including connectives of time and cause (3Wg.05). 0058 formalises 'complex sentence / subordinate clause' terminology at Stages 5-6 (5Rg.02, 6Rg.02).

Differences: [naming] WA 'complex sentence / dependent clause / subordinating conjunction' vs 0058 'multi-clause sentences / connectives' at this stage.

**WA4ELALA2** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Investigate how quoted (direct) and reported (indirect) speech are used. Ex: 'Head for the exit!' yelled the teacher / The teacher directed them to head for the exit.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4Rg.03** (Stage 4, offset +0, coverage) — “Explore in texts, and understand, the standard layout and punctuation of direct speech.”; **5Rg.01** (Stage 5, offset +1, coverage) — “Explore in texts, and understand, grammar and punctuation differences between direct and reported speech.”

Basis: The standard layout and punctuation of direct speech are covered at Stage 4 (4Rg.03). The grammar and punctuation differences between direct and reported speech are named at Stage 5 (5Rg.01, offset +1).

Differences: [staging] Reported (indirect) speech sits at Stage 5 in 0058.

**WA4ELALA3** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how adverb groups/phrases and prepositional phrases work in different ways to provide circumstantial details. Ex: where, when, how.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Rg.07** (Stage 4, offset +0, coverage) — “Explore in texts examples of adverbs and adverbial phrases, including their purposes.”; **4Wg.10** (Stage 4, offset +0, coverage) — “Use adverbs and adverbial phrases appropriately.”; **3Rg.09** (Stage 3, offset -1, coverage) — “Explore the different purposes of prepositions.”; **3Wg.08** (Stage 3, offset -1, coverage) — “Use a range of prepositions accurately.”

Basis: Adverbs and adverbial phrases including their purposes (4Rg.07) and their use in writing (4Wg.10), with the purposes of prepositions (3Rg.09, offset -1) and a range of prepositions used accurately (3Wg.08, offset -1), cover circumstantial detail (where, when, how).

Differences: [naming] WA 'adverb groups/phrases and prepositional phrases as circumstantial detail' vs 0058 'adverbial phrases / prepositions'.

**WA4ELALA4** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand past, present and future tenses and their impact on meaning in a sentence. Ex: tense in narrative timing; timeless present in reports.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Rg.09** (Stage 4, offset +0, coverage) — “Explore and understand how past, present and future verb forms are used in texts.”; **4Wg.06** (Stage 4, offset +0, coverage) — “Use past, present and future verb forms accurately.”

Basis: How past, present and future verb forms are used in texts (4Rg.09) and using those forms accurately (4Wg.06) cover tense and its effect on meaning at Stage 4.

Differences: none recorded.

**WA4ELALA5** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explore the effect of choices when framing an image, placement of elements in the image and salience on composition of still and moving images in texts. Ex: enclosure vs openness; balance and alignment; salient features.

Carry: **NOT CARRIED.**

Cambridge: **4Ri.02** (Stage 4, offset +0, nearest) — “Read and explore a range of fiction genres, poems and playscripts, including identifying the contribution of any visual elements or multimedia.”

Basis: Image composition analysis (framing, placement of elements, salience) is Australian visual-literacy material not named in 0058. Nearest: 4Ri.02 (contribution of visual elements or multimedia).

Differences: [no-fit] Framing, placement and salience in image composition: no 0058 counterpart.

**WA4ELALA6** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Expand vocabulary by exploring a range of synonyms and antonyms, using words encountered in a range of sources.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4Rv.01** (Stage 4, offset +0, coverage) — “Use context to suggest synonyms for unfamiliar words.”; **4Rv.03** (Stage 4, offset +0, coverage) — “Identify and record interesting and significant words, and synonyms, from texts to inform own writing.”; **5Ww.04** (Stage 5, offset +1, coverage) — “Spell words with a wide range of common prefixes and suffixes, including understanding ways of creating opposites, e.g. un-, im-.”

Basis: Synonyms are covered at Stage 4 (4Rv.01 context synonyms; 4Rv.03 recording synonyms). Antonyms are named only as opposites created with prefixes at Stage 5 (5Ww.04, offset +1).

Differences: [staging] Antonyms/opposites sit at Stage 5 in 0058, and only in morphological form.

**WA4ELALA7** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that punctuation signals dialogue through quotation marks and that dialogue follows conventions for the use of capital letters, commas and boundary punctuation. Ex: 'Mrs Brown, please keep this for me,' asked Jane; 'It is mine,' said the king.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Rg.03** (Stage 4, offset +0, coverage) — “Explore in texts, and understand, the standard layout and punctuation of direct speech.”; **4Wg.04** (Stage 4, offset +0, coverage) — “Begin to use other punctuation alongside speech marks to punctuate direct speech.”

Basis: The standard layout and punctuation of direct speech (4Rg.03) and using other punctuation alongside speech marks (4Wg.04) cover dialogue punctuation conventions at Stage 4.

Differences: [naming] WA 'quotation marks' vs 0058 'speech marks'.

**WA4ELAP1** — ELAP · Phonic and word knowledge · Standing: FUSED-EXEMPLAR (2 atom record(s): fused-exemplar 2)

> Understand how to use and apply phonological and morphological knowledge to read and write multisyllabic words with more complex letter combinations, including a variety of vowel sounds and known prefixes and suffixes. Ex: <tch> pitching, <sc> scenery, <squ> squashing; <oo> foolish, <ui> fruitful, <ough> thoughtful/toughen, <eigh> neighbourly/sleight, <eo> geography, <ei> vein/either/leisure.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Rw.01** (Stage 4, offset +0, coverage) — “Use effective strategies to read unfamiliar words accurately and confidently, including using phonic, morphological and grammatical knowledge, segmenting and contextual information.”; **4Ww.03** (Stage 4, offset +0, coverage) — “Spell words with a range of common prefixes and suffixes, including trans-, pre-, -ion, -ation and -ous.”; **4Ww.08** (Stage 4, offset +0, coverage) — “Use effective strategies, including segmenting, spelling rules, visual memory and mnemonics, to spell a range of unfamiliar regular and exception words correctly.”

Basis: 4Rw.01 names phonic, morphological and grammatical knowledge with segmenting for reading unfamiliar words — near-verbatim coverage; prefixes/suffixes (4Ww.03) and spelling strategies (4Ww.08) cover the writing side.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA4ELAP2** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how to use knowledge of letter patterns, including double letters, spelling generalisations, morphological word families, common prefixes and suffixes, and word origins, to spell more complex words. Ex: scissors, rubber, yellow; dropping final <e> (writing, hoping); aqua family; prefixes dis/un/ex/mis/pre; suffixes ful/less/able/ous/ion/ic/ment.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4Ww.03** (Stage 4, offset +0, coverage) — “Spell words with a range of common prefixes and suffixes, including trans-, pre-, -ion, -ation and -ous.”; **4Ww.04** (Stage 4, offset +0, coverage) — “Explore and build words with related roots and meanings, e.g. medical, medicine; sign, signal, signature.”; **4Ww.07** (Stage 4, offset +0, coverage) — “Generate spelling rules from spelling patterns, and test them.”; **4Ww.08** (Stage 4, offset +0, coverage) — “Use effective strategies, including segmenting, spelling rules, visual memory and mnemonics, to spell a range of unfamiliar regular and exception words correctly.”; **6Rv.02** (Stage 6, offset +2, coverage) — “Explore word origins and derivations, including the use of words from other languages.”

Basis: Prefixes/suffixes (4Ww.03), related roots (4Ww.04), generating spelling rules from patterns (4Ww.07) and spelling strategies (4Ww.08) cover the Stage 4 spelling core. Word origins are named at Stage 6 (6Rv.02, offset +2).

Differences: [staging] Word origins/derivations sit at Stage 6 in 0058.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA4ELAP3** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Read and write high-frequency words, including homophones, and know how to use context to identify correct spelling. Ex: there/their/they're; were/where/wear/we're; quiet/quite; lose/loose; aloud/allowed.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Rw.03** (Stage 4, offset +0, coverage) — “Extend the range of common words recognised on sight, including homophones and near-homophones.”; **4Ww.05** (Stage 4, offset +0, coverage) — “Spell common homophones correctly to match their grammatical purpose, including they're, their, there.”

Basis: Sight recognition including homophones (4Rw.03) and spelling common homophones to match grammatical purpose (4Ww.05) cover the material at Stage 4.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA4ELICO1** — ELICO · Literature and contexts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Recognise similar storylines, ideas and relationships in different contexts in literary texts by Aboriginal and Torres Strait Islander, wide-ranging Australian and world authors. Ex: texts from different times/places representing everyday life; Aboriginal and Torres Strait Islander texts from different regions with similar storylines.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4Ri.16** (Stage 4, offset +0, coverage) — “Recognise, compare and contrast the themes and features of texts.”

Basis: Recognising, comparing and contrasting the themes and features of texts (4Ri.16) covers similar storylines and ideas across contexts at Stage 4. The author-corpus specification is Australian-side content with no 0058 counterpart.

Differences: [no-fit] Author-corpus specification: no 0058 counterpart.

Dialect routing: AUSTRALIAN CONTENT — the specified author corpus is Australian; no international rendering applies.

**WA4ELIEN1** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Describe the effects of text structures and language features in literary texts when responding to and sharing opinions. Ex: language shaping the reader's opinion of a character.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Rv.05** (Stage 4, offset +0, coverage) — “Explore and comment on how a writer's choice of words, including verbs, strengthens the impact on the reader, e.g. rushed instead of went.”; **4Rv.06** (Stage 4, offset +0, coverage) — “Explore and comment on how a writer's choice of words, including adjectives and adverbs, enhances the meaning (shades of meaning).”

Basis: How a writer's choice of words strengthens the impact on the reader (4Rv.05) and enhances meaning through shades of meaning (4Rv.06) cover describing the effects of language features in literary texts at Stage 4.

Differences: none recorded.

**WA4ELIEX1** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Discuss how authors and illustrators make stories engaging by the way they develop character, setting and plot tensions. Ex: points of plot tension; character development in a film scene.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4Ri.08** (Stage 4, offset +0, coverage) — “Explain how settings and characters are developed, identifying key words and phrases from the story.”; **6Ri.11** (Stage 6, offset +2, coverage) — “Comment on how a writer influences the reaction of readers, including how they present characters and settings, and evoke particular moods (e.g. suspense, anger, excitement).”

Basis: How settings and characters are developed, identifying key words and phrases (4Ri.08), is covered at Stage 4. Plot tension and suspense are named at Stage 6 (6Ri.11: how a writer influences readers' reactions, evoking moods including suspense — offset +2).

Differences: [staging] Tension/suspense as a writer's device sits at Stage 6 in 0058.

**WA4ELIEX2** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Examine the use of literary devices and deliberate word play in literary texts, including poetry to shape meaning.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4Rv.07** (Stage 4, offset +0, coverage) — “Identify and recognise meaning of figurative language in texts, including alliteration and similes, e.g. as ... as ...”; **4Rv.08** (Stage 4, offset +0, coverage) — “Comment on the impact of figurative language in texts, including alliteration and similes.”

Basis: Figurative language including alliteration and similes (4Rv.07) and the impact of figurative language (4Rv.08) are covered at Stage 4. Deliberate word play (puns) is not named in 0058.

Differences: [no-fit] Word play/puns as a named device: no 0058 counterpart.

**WA4ELICR1** — ELICR · Creating literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Create and edit literary texts by developing storylines, characters and settings. Ex: a description developing a known character (past, goals, motivations, personality).

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Wc.01** (Stage 4, offset +0, coverage) — “Develop creative writing in a range of different genres of fiction and types of poems.”; **4Wc.04** (Stage 4, offset +0, coverage) — “Develop descriptions of settings and characters to capture the reader's imagination.”

Basis: Creative writing across fiction genres and poem types (4Wc.01) and descriptions of settings and characters capturing the reader's imagination (4Wc.04) cover creating literary texts developing storylines, characters and settings at Stage 4.

Differences: none recorded.

**WA4ELYT1** — ELYT · Texts in context · Standing: SEPARABLE (1 atom record(s): separable 1)

> Compare texts from different times with similar purposes and audiences to identify similarities and differences in their depictions of events. Ex: advertisements past vs present; a historical vs current depiction of the same event.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4Ri.16** (Stage 4, offset +0, coverage) — “Recognise, compare and contrast the themes and features of texts.”; **5Ra.04** (Stage 5, offset +1, coverage) — “Begin to consider how readers might react differently to the same text, depending on where or when they are reading it.”

Basis: Recognising, comparing and contrasting the themes and features of texts (4Ri.16) covers text comparison at Stage 4. The different-times dimension is named only in reader-response terms at Stage 5 (5Ra.04, offset +1: how readers react differently depending on where or when they are reading). Comparing texts across historical periods is not an 0058 objective.

Differences: [staging] The when/where dimension of texts sits at Stage 5 in 0058, framed as reader response. [no-fit] Cross-era comparison of depictions of events: no direct 0058 counterpart.

**WA4ELYI1** — ELYI · Interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Listen for key points and information to carry out tasks and use interaction skills to contribute to discussions, acknowledging another opinion, linking a response to the topic, and sharing and extending ideas and information.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4SLg.03** (Stage 4, offset +0, coverage) — “Extend a discussion by contributing relevant comments and questions.”; **4SLg.04** (Stage 4, offset +0, coverage) — “Take turns in a discussion, making links with what others have said.”; **4SLs.01** (Stage 4, offset +0, coverage) — “Listen and respond appropriately, including asking and answering questions to develop ideas.”

Basis: Extending a discussion with comments and questions (4SLg.03), taking turns making links with what others have said (4SLg.04) and listening and responding including asking and answering questions (4SLs.01) cover the interaction skills at Stage 4.

Differences: none recorded.

**WA4ELYA1** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify the characteristic features used in imaginative, informative and persuasive texts to meet the purpose of the text. Ex: language creating imaginary worlds; a formal letter to the Principal; diagrams in informative texts.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Ri.03** (Stage 4, offset +0, coverage) — “Identify, discuss and compare different fiction genres and their typical characteristics.”; **4Ri.05** (Stage 4, offset +0, coverage) — “Identify, discuss and compare the purposes and features of different non-fiction text types, including how texts persuade the reader.”

Basis: Fiction genres and their typical characteristics (4Ri.03) and the purposes and features of non-fiction text types including persuasion (4Ri.05) cover characteristic features used to meet a text's purpose at Stage 4.

Differences: none recorded.

**WA4ELYA2** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Read different types of texts, integrating phonic, semantic and grammatical knowledge to read accurately and fluently, re-reading and self-correcting when needed. Ex: cohesive devices (pronoun association) to monitor meaning; adjusting reading rate; checking visuals.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4Rw.01** (Stage 4, offset +0, coverage) — “Use effective strategies to read unfamiliar words accurately and confidently, including using phonic, morphological and grammatical knowledge, segmenting and contextual information.”

Basis: 4Rw.01 covers reading unfamiliar words accurately and confidently using phonic, morphological and grammatical knowledge, segmenting and contextual information. Re-reading, self-correcting and adjusting reading rate as named monitoring behaviours are not in 0058.

Differences: [no-fit] Self-correction and reading-rate adjustment as named behaviours: no 0058 counterpart.

**WA4ELYA3** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use comprehension strategies, such as visualising, predicting, connecting, summarising, monitoring and questioning when listening, reading and viewing to build literal and inferred meaning to expand topic knowledge and ideas, and evaluate texts. Ex: connections to non-fiction; questions as evaluation; setting a purpose for reading; tables/diagrams; a reading journal; topic sentences, headings, captions for summarising.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4Ri.11** (Stage 4, offset +0, coverage) — “Make inferences from texts, including about story settings and characters.”; **4Ri.16** (Stage 4, offset +0, coverage) — “Recognise, compare and contrast the themes and features of texts.”

Basis: Inferences from texts (4Ri.11) and comparing and contrasting themes and features (4Ri.16) cover parts of the material at Stage 4. Visualising is not named in 0058.

Differences: [no-fit] Visualising as a named comprehension strategy: no 0058 counterpart. [naming] WA's named strategy set vs 0058's individually named reading behaviours.

**WA4ELYC1** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, edit and publish written and multimodal imaginative, informative and persuasive texts, using visual features, relevant ideas linked in paragraphs, complex sentences, appropriate tense, synonyms and antonyms, correct spelling of multisyllabic words and simple punctuation.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Wc.02** (Stage 4, offset +0, coverage) — “Explore and use different ways of planning to inform writing for particular purposes.”; **4Wc.08** (Stage 4, offset +0, coverage) — “Develop writing for a purpose using language and features appropriate for a range of text types.”; **4Wc.09** (Stage 4, offset +0, coverage) — “Develop writing of a range of text types for a specified audience, using appropriate content and language.”; **4Ws.02** (Stage 4, offset +0, coverage) — “Use paragraphs and sections consistently to organise ideas.”; **4Wp.04** (Stage 4, offset +0, coverage) — “Evaluate own and others' writing, suggesting improvements for sense, accuracy and content.”

Basis: Planning to inform writing (4Wc.02), writing for a purpose across text types (4Wc.08), writing for a specified audience (4Wc.09), paragraphs and sections used consistently (4Ws.02) and evaluating writing (4Wp.04) cover the material at Stage 4.

Differences: none recorded.

**WA4ELYC2** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, rehearse and deliver structured oral and/or multimodal presentations to report on a topic, tell a story, recount events or present an argument using subjective and objective language, complex sentences, visual features, tone, pace, pitch and volume.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4SLp.04** (Stage 4, offset +0, coverage) — “Plan and deliver a group presentation on a familiar subject, including to a wider audience.”; **4SLm.02** (Stage 4, offset +0, coverage) — “Sequence relevant information to aid the listener's understanding.”; **5SLp.03** (Stage 5, offset +1, coverage) — “Plan and deliver independent and group presentations confidently to a range of audiences, adapting presentations appropriately to the audience.”

Basis: Planning and delivering a group presentation including to a wider audience (4SLp.04) and sequencing information for the listener (4SLm.02) are covered at Stage 4. Independent presentations to a range of audiences, including presenting an argument, are developed at Stage 5 (5SLp.03, offset +1).

Differences: [staging] Independent and argument presentations sit at Stage 5 in 0058.

**WA4ELYC3** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Write words using clearly formed joined letters, with developing fluency and automaticity.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **4Wp.01** (Stage 4, offset +0, coverage) — “Write legibly, fluently and with increasing speed.”

Basis: Writing legibly, fluently and with increasing speed (4Wp.01) covers joined letters with developing fluency and automaticity at Stage 4.

Differences: none recorded.

**WA4ELYC4** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use features of digital tools to create or add to texts for a variety of purposes. Ex: a poster to advertise an event; recording a text with visual and audio effects.

Carry: **NOT CARRIED.**

Cambridge: **4Wp.03** (Stage 4, offset +0, nearest) — “Explore and use different ways of laying out and presenting texts to suit the purpose and audience (handwritten, printed and onscreen).”

Basis: Creating texts with digital tools is not an 0058 objective. Nearest: 4Wp.03 (ways of laying out and presenting texts — handwritten, printed and onscreen).

Differences: [no-fit] Digital-tool creation: no 0058 counterpart.

### Year 5

**WA5ELAI1** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that language is selected for social contexts and that it helps to signal social roles and relationships. Ex: formal speaking conventions in presentations/role-play, e.g. a politician in parliament.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5SLm.05** (Stage 5, offset +0, coverage) — “Show awareness of different audiences, e.g. by using the appropriate register.”; **5SLr.02** (Stage 5, offset +0, coverage) — “Comment on how and why communication varies in different contexts.”

Basis: Awareness of different audiences including using the appropriate register (5SLm.05) and how and why communication varies in different contexts (5SLr.02) cover language selected for social contexts at Stage 5.

Differences: none recorded.

**WA5ELAI2** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how to move beyond making bare assertions by taking account of differing ideas or opinions and authoritative sources. Ex: Many people may disagree; however...; tempering "it is the best film ever".

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Wc.08** (Stage 5, offset +0, coverage) — “When writing non-fiction texts, present and justify a consistent viewpoint.”; **5SLg.02** (Stage 5, offset +0, coverage) — “Show consideration of another point of view.”; **5Ri.17** (Stage 5, offset +0, coverage) — “Comment on how a viewpoint is expressed in fiction and non-fiction texts.”

Basis: Presenting and justifying a consistent viewpoint in non-fiction (5Wc.08), showing consideration of another point of view (5SLg.02) and how a viewpoint is expressed in texts (5Ri.17) cover moving beyond bare assertion at Stage 5.

Differences: none recorded.

**WA5ELAT1** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Compare how texts across learning areas are typically organised into characteristic stages and phases and use language features depending on purposes in texts. Ex: phases in an exposition's opening stage (appeal, problem, proposal); descriptive stages in reports (flora/fauna; diet/habitat); cause-effect conjunctions in explanations, reports, expositions.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Rs.01** (Stage 5, offset +0, coverage) — “Explore and describe the progression of ideas in a text; compare the progression in different texts.”; **5Rs.02** (Stage 5, offset +0, coverage) — “Explore and recognise the key features of text structure in a range of different fiction and non-fiction texts, including poems and playscripts.”

Basis: Progression of ideas compared across texts (5Rs.01) and key features of text structure across fiction and non-fiction (5Rs.02) cover comparing characteristic organisation and purpose-related features at Stage 5.

Differences: [naming] WA 'characteristic stages and phases' vs 0058 'key features of text structure / progression of ideas'.

**WA5ELAT2** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how texts can be made cohesive by using the starting point of a sentence or paragraph to give prominence to the message and to guide the reader through the text. Ex: Snakes are reptiles / Reptiles include snakes and lizards; topic sentences to summarise.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **5Rs.01** (Stage 5, offset +0, coverage) — “Explore and describe the progression of ideas in a text; compare the progression in different texts.”; **6Rs.03** (Stage 6, offset +1, coverage) — “Explore and recognise how ideas are organised and linked cohesively across a text, e.g. new chapters to manage flashbacks; use of however and on the other hand to introduce a new paragraph in a balanced argument.”

Basis: Progression of ideas in a text (5Rs.01) is covered at Stage 5, and ideas organised and linked cohesively across a text at Stage 6 (6Rs.03, offset +1). The sentence/paragraph starting point (theme) as the cohesion mechanism is Australian functional metalanguage not named in 0058.

Differences: [staging] Cross-text cohesion is named at Stage 6 in 0058. [naming] WA 'starting point of the sentence (theme) guiding the reader' has no 0058 counterpart term.

**WA5ELALA1** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that the structure of a complex sentence includes an independent clause and at least one dependent clause, and understand how writers can use this structure for effect. Ex: Lea was a great singer although she needed to practise; I get frightened whenever I hear loud noises.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Rg.02** (Stage 5, offset +0, coverage) — “Recognise different clauses within sentences and the connectives that link them.”; **5Wg.04** (Stage 5, offset +0, coverage) — “Understand how to create multi-clause sentences by combining simple sentences and reordering clauses; use simple, compound and complex sentences.”

Basis: Recognising different clauses within sentences and their connectives (5Rg.02) and creating multi-clause sentences — simple, compound and complex (5Wg.04) cover complex-sentence structure at Stage 5. The effect of a writer's sentence-structure choices is named at Stage 6 (6Rg.03).

Differences: none recorded.

**WA5ELALA2** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how noun groups can be expanded in a variety of ways to provide a fuller description of a person, place, thing or idea. Ex: the strange sea creature with the long black fur.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **2Rg.05** (Stage 2, offset -3, coverage) — “Explore in texts examples of nouns and noun phrases, including use of common adjectives and simple quantifiers (e.g. some, most, all).”; **6Rg.04** (Stage 6, offset +1, coverage) — “Explore how different relative pronouns are used in texts to introduce additional detail.”

Basis: Noun phrases with adjectives and quantifiers are Stage 2 material in 0058 (2Rg.05, offset -3). Expansion of description through relative clauses is named at Stage 6 (6Rg.04, offset +1). No Stage 5 objective names expanding noun groups for fuller description.

Differences: [staging] 0058 places noun-phrase formation at Stage 2 and relative-clause expansion at Stage 6; WA places expanded noun groups at Year 5. [naming] WA 'noun groups' vs 0058 'noun phrases'.

**WA5ELALA3** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explain how the sequence of images in print, digital and film texts has an effect on meaning. Ex: image sequences in infographics/short film; salience and reading paths in picture books.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **5Ri.02** (Stage 5, offset +0, coverage) — “Read and explore a range of fiction genres, poems and playscripts, including identifying the contribution of any visual elements or multimedia.”

Basis: Identifying the contribution of visual elements or multimedia (5Ri.02) covers images' contribution to meaning at Stage 5. The effect of image SEQUENCING (order of images across a text) is not named in 0058.

Differences: [no-fit] Image sequencing as a meaning device: no 0058 counterpart.

**WA5ELALA4** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how vocabulary is used to express greater precision of meaning, including through the use of specialist and technical terms, and explore the history of words.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **5Wv.01** (Stage 5, offset +0, coverage) — “Use specialised vocabulary accurately to match a familiar topic.”; **6Rv.02** (Stage 6, offset +1, coverage) — “Explore word origins and derivations, including the use of words from other languages.”

Basis: Specialised vocabulary used accurately (5Wv.01) covers specialist and technical terms for precision at Stage 5. The history of words is named as word origins and derivations at Stage 6 (6Rv.02, offset +1).

Differences: [staging] Word history/origins sit at Stage 6 in 0058.

**WA5ELALA5** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use commas to indicate prepositional phrases, and apostrophes where there is multiple possession. Ex: Later that same morning, Joe crept into the garden; the boys' jumpers.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Wg.01** (Stage 5, offset +0, coverage) — “Begin to use commas to separate clauses within sentences and clarify meaning in complex sentences.”; **5Wg.02** (Stage 5, offset +0, coverage) — “Use apostrophes accurately.”; **4Wg.03** (Stage 4, offset -1, coverage) — “Use apostrophes for singular and plural possession.”

Basis: Commas to separate clauses and clarify meaning (5Wg.01) and apostrophes used accurately (5Wg.02) cover the material at Stage 5, with plural possession grounded at Stage 4 (4Wg.03, offset -1).

Differences: none recorded.

**WA5ELAP1** — ELAP · Phonic and word knowledge · Standing: FUSED-EXEMPLAR (3 atom record(s): fused-exemplar 3)

> Use phonic, morphemic and vocabulary knowledge to read and spell words that share common letter patterns but have different pronunciations. Ex: <ough> cough/though/plough; <our> your/journey/hour; invite -> invitation ([t] to [sh]); sign/signature/signal; heteronyms graduate, read, wind, bow, record.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Ww.07** (Stage 5, offset +0, coverage) — “Spell words with less common letter strings which may be pronounced differently, e.g. pour, hour; piece, pie.”; **4Ww.06** (Stage 4, offset -1, coverage) — “Spell words with common letter strings but different pronunciations, e.g. tough, through, trough, plough.”

Basis: Less common letter strings pronounced differently (5Ww.07, at stage) and words with common letter strings but different pronunciations — tough, through, trough, plough (4Ww.06, offset -1) cover the material. Stage 5 carries no Rw strand: the framework states phonics should be secure by the end of Stage 4.

Differences: [staging] The closest reading-side statement sits at Stage 4; Stage 5 has no Rw objectives.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA5ELAP2** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (1 atom record(s): separable 1)

> Build and spell new words from knowledge of known words, base words, prefixes and suffixes, word origins, letter patterns and spelling generalisations. Ex: unhappiness, uncontrolled; <circum> = around (circumference).

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **5Ww.04** (Stage 5, offset +0, coverage) — “Spell words with a wide range of common prefixes and suffixes, including understanding ways of creating opposites, e.g. un-, im-.”; **5Ww.05** (Stage 5, offset +0, coverage) — “Explore and use spelling rules for suffixes that begin with vowels and suffixes that begin with consonants.”; **5Ww.09** (Stage 5, offset +0, coverage) — “Use effective strategies, including spelling rules and exceptions, and using known spellings to work out the spelling of related words, to spell a range of words correctly.”; **6Rv.02** (Stage 6, offset +1, coverage) — “Explore word origins and derivations, including the use of words from other languages.”

Basis: Spelling with a wide range of prefixes and suffixes (5Ww.04), suffix rules (5Ww.05) and using known spellings to work out related words (5Ww.09) cover the Stage 5 core. Word origins are named at Stage 6 (6Rv.02, offset +1). WA-side note: the container placed under this code by the first pour carries reading-fluency material, not this spine sentence — see the reconciliation note in the crosswalk document.

Differences: [staging] Word origins sit at Stage 6 in 0058.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: mismatch-rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA5ELAP3** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Explore less common plurals, and understand how a suffix changes the meaning or grammatical form of a word. Ex: child/children, ox/oxen, deer/deer, half/halves; happy/happiness; slow/slowly; beauty/beautiful; walks/is walking/walked.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **4Ww.02** (Stage 4, offset -1, coverage) — “Explore and use spelling patterns for pluralisation, including -s, -es, -y/-ies and -f/-ves.”; **5Ww.04** (Stage 5, offset +0, coverage) — “Spell words with a wide range of common prefixes and suffixes, including understanding ways of creating opposites, e.g. un-, im-.”; **6Wv.03** (Stage 6, offset +1, coverage) — “Transform meaning with prefixes and suffixes.”

Basis: Pluralisation patterns including -f/-ves (4Ww.02, offset -1) and prefix/suffix spelling including creating opposites (5Ww.04) are covered. Transforming meaning with prefixes and suffixes is named at Stage 6 (6Wv.03, offset +1).

Differences: [staging] Plural patterns sit at Stage 4 and suffix meaning-transformation at Stage 6 in 0058; the WA code places both at Year 5.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA5ELICO1** — ELICO · Literature and contexts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify aspects of literary texts that represent details or information about historical, social and cultural contexts in literature by Aboriginal and Torres Strait Islander, wide-ranging Australian and world authors. Ex: Australian bush ballads and historical context; words and images portraying a culture or community.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **5Ri.16** (Stage 5, offset +0, coverage) — “Recognise, compare and contrast the themes, features and language of texts.”; **5Ra.04** (Stage 5, offset +0, coverage) — “Begin to consider how readers might react differently to the same text, depending on where or when they are reading it.”

Basis: Comparing the themes, features and language of texts (5Ri.16) and how readers react differently depending on where or when they read (5Ra.04) cover parts of the material at Stage 5. The author-corpus specification, and representation of historical/social/cultural contexts as named material, are Australian-side with no direct 0058 counterpart.

Differences: [no-fit] Author-corpus specification and context-representation analysis: no direct 0058 counterpart.

Dialect routing: AUSTRALIAN CONTENT — the specified author corpus is Australian; no international rendering applies.

**WA5ELIEN1** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (2 atom record(s): separable 2)

> Present an opinion on a literary text using specific terms about literary devices, text structures and language features, and reflect on the viewpoints of others. Ex: reviewing with device/feature terms; discussing portrayals of characters or ideas.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Ra.02** (Stage 5, offset +0, coverage) — “Express personal responses to texts, including predictions, opinions and reflections.”; **5Ri.17** (Stage 5, offset +0, coverage) — “Comment on how a viewpoint is expressed in fiction and non-fiction texts.”

Basis: Personal responses to texts including opinions and reflections (5Ra.02) and how a viewpoint is expressed in fiction and non-fiction (5Ri.17) cover presenting an opinion on a literary text and reflecting on viewpoints at Stage 5.

Differences: none recorded.

**WA5ELIEX1** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Recognise that the point of view in a literary text influences how readers interpret and respond to events and characters. Ex: third person -> first person; the antagonist's point of view.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Ri.17** (Stage 5, offset +0, coverage) — “Comment on how a viewpoint is expressed in fiction and non-fiction texts.”; **4Ri.17** (Stage 4, offset -1, coverage) — “Identify the viewpoint from which a story is told.”

Basis: How a viewpoint is expressed in fiction and non-fiction texts (5Ri.17) and identifying the viewpoint from which a story is told (4Ri.17, offset -1) cover point of view and its influence on interpretation at Stage 5.

Differences: none recorded.

**WA5ELIEX2** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Examine the effects of imagery, including simile, metaphor and personification, and sound devices in literary texts, such as narratives, poetry and songs.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Rv.06** (Stage 5, offset +0, coverage) — “Identify figurative language in texts, including metaphors and personification.”; **5Rv.07** (Stage 5, offset +0, coverage) — “Begin to explain how figurative language creates imagery in texts and takes understanding beyond the literal.”

Basis: Figurative language including metaphors and personification (5Rv.06) and how figurative language creates imagery beyond the literal (5Rv.07) cover imagery and sound devices' effects at Stage 5.

Differences: none recorded.

**WA5ELICR1** — ELICR · Creating literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Create and edit literary texts, experimenting with figurative language, storylines, characters and settings from texts students have experienced. Ex: reimagining characters in new language/setting; a poem modelled on a poem's structure.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Wc.01** (Stage 5, offset +0, coverage) — “Develop creative writing in a range of different genres of fiction and types of poems.”; **5Wc.03** (Stage 5, offset +0, coverage) — “Write new scenes or characters into a story; rewrite events from the viewpoint of another character.”; **5Wv.04** (Stage 5, offset +0, coverage) — “Begin to use figurative language to evoke an imaginative response from the reader.”

Basis: Creative writing across fiction genres and poem types (5Wc.01), writing new scenes or characters into a story (5Wc.03) and beginning to use figurative language in writing (5Wv.04) cover creating literary texts experimenting with figurative language, storylines, characters and settings at Stage 5.

Differences: none recorded.

**WA5ELYT1** — ELYT · Texts in context · Standing: SEPARABLE (1 atom record(s): separable 1)

> Describe the ways in which a text reflects the time and place in which it was created. Ex: social norms in a historical movie/novel; speech patterns of another time/place; a character from another time vs contemporary people.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **5Ra.04** (Stage 5, offset +0, coverage) — “Begin to consider how readers might react differently to the same text, depending on where or when they are reading it.”

Basis: 5Ra.04 (how readers might react differently to the same text depending on where or when they are reading it) is the nearest coverage and is reader-side. Analysing how a text's content reflects the time and place of its creation is not named in 0058.

Differences: [no-fit] Text-as-product-of-its-context analysis: no direct 0058 counterpart; 0058 carries the when/where dimension only as reader response.

**WA5ELYI1** — ELYI · Interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use appropriate interaction skills, including paraphrasing and critical literacy questioning to clarify meaning, make connections to own experience, and present and justify an opinion or idea.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **5SLg.03** (Stage 5, offset +0, coverage) — “Extend a discussion by asking and answering questions to refine ideas.”; **5SLs.01** (Stage 5, offset +0, coverage) — “Listen, reflect on what is heard and give a reasoned response.”; **5SLg.02** (Stage 5, offset +0, coverage) — “Show consideration of another point of view.”

Basis: Extending a discussion by asking and answering questions to refine ideas (5SLg.03), listening and giving a reasoned response (5SLs.01) and considering another point of view (5SLg.02) are covered at Stage 5. Paraphrasing as a named interaction skill is not in 0058.

Differences: [no-fit] Paraphrasing as a named skill: no 0058 counterpart.

**WA5ELYA1** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explain characteristic features used in imaginative, informative and persuasive texts to meet the purpose of the text. Ex: figurative language in a poem; cute animal photographs in a rainforest persuasive text; sad music/slow motion in a documentary.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Ri.03** (Stage 5, offset +0, coverage) — “Identify, discuss and compare different fiction genres and their typical characteristics.”; **5Ri.05** (Stage 5, offset +0, coverage) — “Identify, discuss and compare the purposes and features of different non-fiction text types, including evaluating texts for purpose and clarity, and recognising use of personal and impersonal style.”

Basis: Fiction genres and their typical characteristics (5Ri.03) and the purposes and features of non-fiction text types including evaluating texts for purpose and clarity (5Ri.05) cover explaining characteristic features used to meet a text's purpose at Stage 5.

Differences: none recorded.

**WA5ELYA2** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Navigate and read texts for specific purposes, monitoring meaning using strategies, such as skimming, scanning and confirming. Ex: adjusting strategy to purpose; questions before reading; topic sentences and subheadings for efficient reading.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Ri.13** (Stage 5, offset +0, coverage) — “Use scanning and skimming appropriately depending on the type of information required.”; **5Ri.14** (Stage 5, offset +0, coverage) — “Locate and use relevant information from a single text or different texts.”

Basis: Using scanning and skimming appropriately depending on the information required (5Ri.13) and locating and using relevant information (5Ri.14) cover reading for specific purposes with strategy adjustment at Stage 5.

Differences: none recorded.

**WA5ELYA3** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use comprehension strategies, such as visualising, predicting, connecting, summarising, monitoring and questioning when listening, reading and viewing to build literal and inferred meaning to evaluate information and ideas. Ex: connections between literary texts; literal and inferential research questions; crosschecking within and across texts; determining importance when summarising.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **5Ri.09** (Stage 5, offset +0, coverage) — “Explore implicit meanings in a range of texts.”; **5Ri.11** (Stage 5, offset +0, coverage) — “Make inferences from texts, including about the relationships between story characters.”; **5Ri.12** (Stage 5, offset +0, coverage) — “Distinguish between fact and opinion in a range of texts.”

Basis: Implicit meanings (5Ri.09), inferences including character relationships (5Ri.11) and distinguishing fact from opinion (5Ri.12) cover parts of the material at Stage 5. Visualising is not named in 0058.

Differences: [no-fit] Visualising as a named comprehension strategy: no 0058 counterpart. [naming] WA's named strategy set vs 0058's individually named reading behaviours.

**WA5ELYC1** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, edit and publish written and multimodal texts whose purposes may be imaginative, informative and persuasive, developing ideas using visual features, text structure appropriate to the topic and purpose, text connectives, expanded noun groups, specialist and technical vocabulary, and punctuation, including dialogue punctuation.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Wc.02** (Stage 5, offset +0, coverage) — “Use effective planning to inform the content and structure of writing, e.g. paragraphs or sections.”; **5Wc.06** (Stage 5, offset +0, coverage) — “Develop writing for a purpose using language and features appropriate for a range of text types.”; **5Wc.07** (Stage 5, offset +0, coverage) — “Develop writing of a range of text types for a specified audience, using appropriate content and language.”; **5Ws.02** (Stage 5, offset +0, coverage) — “Organise ideas in paragraphs and sections to achieve an appropriate effect.”; **5Wp.04** (Stage 5, offset +0, coverage) — “Evaluate own and others' writing, suggesting improvements for sense, accuracy and content, including to enhance the effect.”

Basis: Planning informing content and structure (5Wc.02), writing for a purpose across text types (5Wc.06), writing for a specified audience (5Wc.07), organising ideas in paragraphs and sections (5Ws.02) and evaluating writing (5Wp.04) cover the material at Stage 5.

Differences: none recorded.

**WA5ELYC2** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, rehearse and deliver spoken and multimodal presentations that include relevant, elaborated ideas, sequencing ideas and using complex sentences, specialist and technical vocabulary, pitch, tone, pace, volume, and visual and digital features.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5SLp.03** (Stage 5, offset +0, coverage) — “Plan and deliver independent and group presentations confidently to a range of audiences, adapting presentations appropriately to the audience.”; **5SLm.02** (Stage 5, offset +0, coverage) — “Structure relevant information in a way that supports the purpose and aids the listener's understanding.”

Basis: Planning and delivering independent and group presentations confidently to a range of audiences (5SLp.03) and structuring information to support the purpose (5SLm.02) cover spoken and multimodal presentations at Stage 5.

Differences: none recorded.

**WA5ELYC3** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Develop a handwriting style that is becoming legible, fluent and automatic.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Wp.01** (Stage 5, offset +0, coverage) — “Write legibly and fluently for different purposes, including choosing the writing implement that is best suited for a task.”

Basis: Writing legibly and fluently for different purposes (5Wp.01) covers a handwriting style becoming legible, fluent and automatic at Stage 5.

Differences: none recorded.

**WA5ELYC4** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use features of digital tools to create or add to texts for a purpose and audience. Ex: editing an image for a children's picture book; slideshow features to enhance a presentation.

Carry: **NOT CARRIED.**

Cambridge: **5Wp.03** (Stage 5, offset +0, nearest) — “Begin to choose appropriate ways to lay out and present texts to suit the purpose and audience (handwritten, printed and onscreen).”

Basis: Creating texts with digital tools is not an 0058 objective. Nearest: 5Wp.03 (choosing ways to lay out and present texts — handwritten, printed and onscreen).

Differences: [no-fit] Digital-tool creation: no 0058 counterpart.

### Year 6

**WA6ELAI1** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that language varies as levels of formality and social distance increase. Ex: speech across communities/groups and how formality changes between them.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6SLm.01** (Stage 6, offset +0, coverage) — “Adapt pace and tone of speech appropriately in formal and informal contexts.”; **6SLm.05** (Stage 6, offset +0, coverage) — “Show awareness of different audiences, e.g. by using the appropriate register.”; **6SLr.02** (Stage 6, offset +0, coverage) — “Begin to explain variations in communication, including register.”

Basis: Adapting pace and tone in formal and informal contexts (6SLm.01), appropriate register (6SLm.05) and explaining variations in communication including register (6SLr.02) cover language varying with formality and social distance at Stage 6.

Differences: none recorded.

**WA6ELAI2** — ELAI · Language for interacting with others · Standing: SEPARABLE (2 atom record(s): separable 2)

> Understand the uses of objective and subjective language, and identify bias. Ex: feature articles, newspaper reports, advertisements, debates.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **6Ri.12** (Stage 6, offset +0, coverage) — “Distinguish between fact and opinion in a range of texts.”; **6Ri.16** (Stage 6, offset +0, coverage) — “Comment on how different viewpoints are expressed in fiction and non-fiction texts.”

Basis: Distinguishing fact from opinion (6Ri.12) and how different viewpoints are expressed (6Ri.16) are covered at Stage 6. 'Bias' as a named concept is not used in 0058.

Differences: [naming] WA 'bias / subjective and objective language' vs 0058 'fact and opinion / viewpoint'.

**WA6ELAT1** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explain how texts across learning areas are typically organised into characteristic stages and phases depending on purposes, recognising how authors often adapt text structures and language features. Ex: online recipes adding shopping hints, health advice, food history; adapting a persuasive text's features for different audiences.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Rs.01** (Stage 6, offset +0, coverage) — “Explore and describe the progression of ideas in a text, including the handling of time (e.g. to manage flashbacks, or events which are presented out of chronological order).”; **6Rs.02** (Stage 6, offset +0, coverage) — “Explore and recognise the key features of text structure in a range of different fiction and non-fiction texts, including poems and playscripts.”

Basis: Progression of ideas including handling of time (6Rs.01) and key features of text structure across text types (6Rs.02) cover explaining characteristic organisation by purpose at Stage 6, including authors departing from chronological order.

Differences: [naming] WA 'characteristic stages and phases' vs 0058 'key features of text structure'.

**WA6ELAT2** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that cohesion can be created by the intentional use of repetition, and the use of word associations. Ex: I love everything about the beach. I love the sea...; I walked the length of the track. I trudged wearily, shuffling and limping along.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **6Rs.03** (Stage 6, offset +0, coverage) — “Explore and recognise how ideas are organised and linked cohesively across a text, e.g. new chapters to manage flashbacks; use of however and on the other hand to introduce a new paragraph in a balanced argument.”

Basis: Ideas organised and linked cohesively across a text (6Rs.03) covers cohesion at Stage 6 in general terms; its published examples are chapter structure and connectives (however, on the other hand). Repetition and word associations as named cohesive devices are not in 0058.

Differences: [no-fit] Repetition and word association as named cohesion devices: no 0058 counterpart.

**WA6ELALA1** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how embedded clauses can expand the variety of complex sentences to elaborate, extend and explain ideas. Ex: The weavers, who were well-known tricksters, promised to make the Emperor new clothes...; If we are to save the numbat, a highly endangered Western Australian marsupial, we must act...

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Rg.02** (Stage 6, offset +0, coverage) — “Identify the main clause and other clauses (subordinate clauses) in a complex sentence.”; **6Rg.04** (Stage 6, offset +0, coverage) — “Explore how different relative pronouns are used in texts to introduce additional detail.”; **6Wg.07** (Stage 6, offset +0, coverage) — “Use relative pronouns to introduce additional detail.”

Basis: Main clause and subordinate clauses in a complex sentence (6Rg.02) and relative pronouns introducing additional detail (6Rg.04, 6Wg.07) cover embedded clauses expanding complex sentences at Stage 6.

Differences: none recorded.

**WA6ELALA2** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how ideas can be expanded and sharpened through careful choice of verbs, elaborated tenses and a range of adverb groups. Ex: slice thinly, fold carefully into quarters; she arrives next week; he walked under the bridge.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **6Rg.08** (Stage 6, offset +0, coverage) — “Explore and discuss grammatical features in a range of texts, e.g. verb forms, sentence types, use of different word classes.”; **6Wv.04** (Stage 6, offset +0, coverage) — “Choose and use vocabulary carefully to develop imaginative detail.”

Basis: Grammatical features in texts including verb forms and word classes (6Rg.08) and choosing vocabulary carefully to develop detail (6Wv.04) cover parts of the material. No 0058 objective names elaborated tense and adverb groups together as a device for expanding and sharpening ideas.

Differences: [naming] WA 'elaborated tenses / adverb groups' as an expansion device has no single 0058 counterpart; the material is distributed across grammar and vocabulary objectives.

**WA6ELALA3** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify and explain how images, figures, tables, diagrams, maps and graphs contribute to meaning. Ex: survey results in a Geography report.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **6Ri.02** (Stage 6, offset +0, coverage) — “Read and explore a range of fiction genres, poems and playscripts, including identifying the contribution of any visual elements or multimedia.”; **6Ri.05** (Stage 6, offset +0, coverage) — “Identify, discuss and compare the purposes and features of different non-fiction text types, including balanced written arguments.”; **2Ri.09** (Stage 2, offset -4, coverage) — “Find information from simple visual sources, including tables and labelled diagrams.”

Basis: The contribution of visual elements (6Ri.02) and the purposes and features of non-fiction text types (6Ri.05) cover images and displays contributing to meaning at Stage 6 in general terms. Tables and labelled diagrams as information sources are named at Stage 2 (2Ri.09, offset -4); no Stage 6 objective names data displays (tables, graphs, maps) specifically.

Differences: [staging] Data-display reading is named at Stage 2 in 0058 and not revisited at Stage 6.

**WA6ELALA4** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify authors' use of vivid, emotive vocabulary, such as metaphors, similes, personification, idioms, imagery and hyperbole.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Rv.04** (Stage 6, offset +0, coverage) — “Comment on a writer's choice of language, demonstrating some awareness of the impact on the reader.”; **6Rv.05** (Stage 6, offset +0, coverage) — “Explore commonly used figurative expressions, e.g. as cool as a cucumber, crying crocodile tears.”; **5Rv.06** (Stage 5, offset -1, coverage) — “Identify figurative language in texts, including metaphors and personification.”

Basis: Commenting on a writer's choice of language and its impact (6Rv.04), commonly used figurative expressions (6Rv.05) and figurative language including metaphors and personification (5Rv.06, offset -1) cover vivid and emotive vocabulary at Stage 6.

Differences: none recorded.

**WA6ELALA5** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how to use a comma for lists, to separate a dependent clause from an independent clause, and in dialogue. Ex: As it was likely to rain, Jane packed her umbrella; 'From now on,' warned the giant, 'you will need to follow the path.'

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Wg.01** (Stage 6, offset +0, coverage) — “Use commas, dashes and brackets parenthetically.”; **6Wg.02** (Stage 6, offset +0, coverage) — “Punctuate direct and reported speech accurately.”; **6Wg.03** (Stage 6, offset +0, coverage) — “Use punctuation effectively to clarify meaning in complex sentences.”

Basis: Commas used parenthetically (6Wg.01), direct and reported speech punctuation (6Wg.02) and punctuation clarifying meaning in complex sentences (6Wg.03) cover the material at Stage 6; list commas are grounded at Stage 2 (2Wg.02).

Differences: none recorded.

**WA6ELAP1** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Use phonic knowledge of common and less common grapheme-phoneme relationships to read and write increasingly complex words. Ex: pneumonia, asthma, conscience, cyclic, variable, phenomena, insulator, irreversible.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Ww.01** (Stage 6, offset +0, coverage) — “Explore and use different ways of representing consonants, e.g. -ck, -k, -ke, -que or -ch for /k/; -ch or -tch for the affricate; j-, g- or -dge for the voiced affricate.”; **6Ww.05** (Stage 6, offset +0, coverage) — “Explore a range of spelling rules and exceptions.”; **6Ww.06** (Stage 6, offset +0, coverage) — “Use effective strategies to spell a wide range of words correctly.”

Basis: Different ways of representing consonants (6Ww.01), a range of spelling rules and exceptions (6Ww.05) and effective strategies for a wide range of words (6Ww.06) cover the material. Reading application rests on the framework's position that phonics is secure by the end of Stage 4 (no Rw strand at Stages 5-6).

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: same-number); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA6ELAP2** — ELAP · Phonic and word knowledge · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use knowledge of known words, word origins, including some Latin and Greek roots, base words, prefixes, suffixes, letter patterns and spelling generalisations to spell new words, including technical words. Ex: democracy — demo (people) + kratia (rule); bound base <ped> (pedestrian, pedicure); one/only/once/alone.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Rv.02** (Stage 6, offset +0, coverage) — “Explore word origins and derivations, including the use of words from other languages.”; **6Ww.03** (Stage 6, offset +0, coverage) — “Further develop understanding of how to add prefixes and suffixes to root words, and when the root word changes.”; **6Ww.06** (Stage 6, offset +0, coverage) — “Use effective strategies to spell a wide range of words correctly.”

Basis: Word origins and derivations including words from other languages (6Rv.02), prefixes/suffixes with root changes (6Ww.03) and spelling strategies (6Ww.06) cover the material at Stage 6. WA-side note: the container placed under this code by the first pour carries reading-fluency material, not this spine sentence — see the reconciliation note in the crosswalk document.

Differences: none recorded.

WA-side note: Container text re-anchored in the 13 Dec 2026 phonics re-anchor (kind: mismatch-rung); the re-anchored text stands in local desk files and has not been re-placed into the bank volumes.

**WA6ELICO1** — ELICO · Literature and contexts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify responses to characters and events drawn from historical, social or cultural contexts in literary texts by Aboriginal and Torres Strait Islander, wide-ranging Australian and world authors. Ex: attitudes shaped by current events/values, now and then; stereotypes (e.g. male/female roles from another time or culture).

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **6Ra.02** (Stage 6, offset +0, coverage) — “Express personal responses to texts, including preferences in terms of language, style and themes.”; **6Ra.04** (Stage 6, offset +0, coverage) — “Comment on how readers might react differently to the same text, depending on where or when they are reading it.”

Basis: Personal responses to texts (6Ra.02) and how readers react differently depending on where or when they read (6Ra.04) cover the response material at Stage 6. The author-corpus specification is Australian-side content with no 0058 counterpart.

Differences: [no-fit] Author-corpus specification: no 0058 counterpart.

Dialect routing: AUSTRALIAN CONTENT — the specified author corpus is Australian; no international rendering applies.

**WA6ELIEN1** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify similarities and differences in literary texts on similar topics, themes or plots. Ex: a written text and its film adaptation.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **5Ri.16** (Stage 5, offset -1, coverage) — “Recognise, compare and contrast the themes, features and language of texts.”

Basis: Recognising, comparing and contrasting the themes, features and language of texts (5Ri.16, offset -1) covers similarities and differences in literary texts on similar topics, themes or plots at the WA Year 6 point.

Differences: [staging] The comparison objective sits at Stage 5 in 0058, one stage before the WA Year 6 placement.

**WA6ELIEX1** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify and explain characteristics that define an author's individual style. Ex: two texts by the same author/illustrator — sentence structure, use of colour.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **6Ri.17** (Stage 6, offset +0, coverage) — “Distinguish between texts with a writer's voice and texts with a narrator's voice.”; **6Rv.04** (Stage 6, offset +0, coverage) — “Comment on a writer's choice of language, demonstrating some awareness of the impact on the reader.”

Basis: Texts with a writer's voice versus a narrator's voice (6Ri.17) and a writer's choice of language and its impact (6Rv.04) are the nearest coverage at Stage 6. An author's individual style examined comparatively across their works is not an 0058 objective.

Differences: [no-fit] Authorial style as a comparative examined construct: no direct 0058 counterpart.

**WA6ELIEX2** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explain the way authors use sound and imagery to create meaning and effect in literary texts, including poetry.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Rv.06** (Stage 6, offset +0, coverage) — “Begin to explain how figurative language creates imagery in texts and takes understanding beyond the literal.”; **6Rv.05** (Stage 6, offset +0, coverage) — “Explore commonly used figurative expressions, e.g. as cool as a cucumber, crying crocodile tears.”

Basis: How figurative language creates imagery beyond the literal (6Rv.06) and commonly used figurative expressions (6Rv.05) cover sound and imagery creating meaning and effect at Stage 6.

Differences: none recorded.

**WA6ELICR1** — ELICR · Creating literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Create and edit literary texts that adapt plot structure, characters, settings and/or ideas from texts students have experienced, and experiment with literary devices. Ex: a hybrid text (knowledge from another learning area + literary devices); editing for devices that enhance plot, characters, setting, ideas.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Wc.01** (Stage 6, offset +0, coverage) — “Develop creative writing in a range of different genres of fiction and types of poems.”; **6Wc.03** (Stage 6, offset +0, coverage) — “When writing stories, develop descriptions of settings, characters and action that engage and entertain the reader.”

Basis: Creative writing across fiction genres and poem types (6Wc.01) and story descriptions of settings, characters and action that engage the reader (6Wc.03) cover creating literary texts adapting plot, characters and settings at Stage 6.

Differences: none recorded.

**WA6ELYT1** — ELYT · Texts in context · Standing: SEPARABLE (1 atom record(s): separable 1)

> Examine texts, including media texts, that represent ideas and events, and identify how they reflect the context in which they were created. Ex: current vs past newspaper articles on historical events; stereotypes from another time or place.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **6Ra.04** (Stage 6, offset +0, coverage) — “Comment on how readers might react differently to the same text, depending on where or when they are reading it.”

Basis: 6Ra.04 (how readers might react differently depending on where or when they are reading) is the nearest coverage and is reader-side. Examining how media and other texts reflect their creation context, including stereotypes from another time or place, is not named in 0058.

Differences: [no-fit] Creation-context examination of texts (including media texts and period stereotypes): no direct 0058 counterpart.

**WA6ELYI1** — ELYI · Interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use interaction skills and awareness of formality when paraphrasing, questioning, clarifying and interrogating ideas, developing and supporting arguments, and sharing and evaluating information, experiences and opinions.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **6SLg.03** (Stage 6, offset +0, coverage) — “Extend a discussion by building on own and other's ideas.”; **6SLs.01** (Stage 6, offset +0, coverage) — “Listen, reflect on what is heard and give a reasoned response with reference to at least one specific point made by the speaker.”; **6SLm.05** (Stage 6, offset +0, coverage) — “Show awareness of different audiences, e.g. by using the appropriate register.”

Basis: Extending a discussion by building on ideas (6SLg.03), a reasoned response referencing the speaker's points (6SLs.01) and appropriate register (6SLm.05) are covered at Stage 6. Paraphrasing as a named interaction skill is not in 0058.

Differences: [no-fit] Paraphrasing as a named skill: no 0058 counterpart.

**WA6ELYA1** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse how text structures and language features work together to meet the purpose of a text and engage and influence audiences. Ex: comparing texts on one topic and evaluating effectiveness; author choices to engage/influence a target audience.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Ri.11** (Stage 6, offset +0, coverage) — “Comment on how a writer influences the reaction of readers, including how they present characters and settings, and evoke particular moods (e.g. suspense, anger, excitement).”; **6Ri.05** (Stage 6, offset +0, coverage) — “Identify, discuss and compare the purposes and features of different non-fiction text types, including balanced written arguments.”

Basis: Commenting on how a writer influences the reaction of readers, including presenting characters and settings and evoking moods (6Ri.11), with the purposes and features of non-fiction text types (6Ri.05), covers analysing how structure and language features meet a text's purpose and influence audiences at Stage 6.

Differences: none recorded.

**WA6ELYA2** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Select, navigate and read texts for a range of purposes, monitoring meaning and evaluating the use of structural features, such as a table of contents, glossary, chapters, headings and subheadings. Ex: a reading journal; ranking websites by suitability.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Ri.13** (Stage 6, offset +0, coverage) — “Locate and use relevant information from one or more points in a text, or from different texts, confidently and efficiently.”; **6Rs.02** (Stage 6, offset +0, coverage) — “Explore and recognise the key features of text structure in a range of different fiction and non-fiction texts, including poems and playscripts.”

Basis: Locating and using relevant information from one or more points in a text, or from different texts, confidently and efficiently (6Ri.13) and the key features of text structure (6Rs.02) cover selecting, navigating and reading texts for a range of purposes at Stage 6.

Differences: none recorded.

**WA6ELYA3** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use comprehension strategies, such as visualising, predicting, connecting, summarising, monitoring and questioning when listening, reading and viewing to build literal and inferred meaning, and to connect and compare content from a variety of sources. Ex: monitoring truth/accuracy by connecting to other texts; comparing across texts to create a summary.

Carry: **CARRIED IN PART** — verified part below; differences itemised.

Cambridge: **6Ri.10** (Stage 6, offset +0, coverage) — “Make a range of plausible inferences from texts.”; **6Ri.13** (Stage 6, offset +0, coverage) — “Locate and use relevant information from one or more points in a text, or from different texts, confidently and efficiently.”; **6Ri.16** (Stage 6, offset +0, coverage) — “Comment on how different viewpoints are expressed in fiction and non-fiction texts.”

Basis: A range of plausible inferences (6Ri.10), information drawn from different texts (6Ri.13) and how different viewpoints are expressed (6Ri.16) cover parts of the material at Stage 6. Visualising is not named in 0058.

Differences: [no-fit] Visualising as a named comprehension strategy: no 0058 counterpart. [naming] WA's named strategy set vs 0058's individually named reading behaviours.

**WA6ELYC1** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, edit and publish written and multimodal texts whose purposes may be imaginative, informative and persuasive, using paragraphs, a variety of complex sentences, expanded verb groups, tense, topic-specific and vivid vocabulary, punctuation, spelling and visual features.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Wc.02** (Stage 6, offset +0, coverage) — “Use effective planning to inform the content and structure of extended writing, e.g. chapters.”; **6Wc.06** (Stage 6, offset +0, coverage) — “Develop writing for a purpose using language and features appropriate for a range of text types.”; **6Ws.02** (Stage 6, offset +0, coverage) — “Use paragraphs, sections and chapters to organise ideas and support overall cohesion of a text.”; **6Wg.04** (Stage 6, offset +0, coverage) — “Use a variety of simple, compound and complex sentences chosen for effect.”

Basis: Planning for extended writing (6Wc.02), writing for a purpose across text types (6Wc.06), paragraphs, sections and chapters organising ideas (6Ws.02) and a variety of sentence types chosen for effect (6Wg.04) cover the material at Stage 6.

Differences: none recorded.

**WA6ELYC2** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, rehearse and deliver spoken and multimodal presentations that include information, arguments and details that develop a theme or idea, organising ideas using precise topic-specific and technical vocabulary, pitch, tone, pace, volume, and visual and digital features.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6SLp.03** (Stage 6, offset +0, coverage) — “Plan and deliver independent and group presentations confidently to a range of audiences, adapting presentations appropriately to the audience.”; **6SLm.02** (Stage 6, offset +0, coverage) — “Structure information to aid the listener's understanding of the main and subsidiary points.”

Basis: Planning and delivering independent and group presentations confidently to a range of audiences (6SLp.03) and structuring information into main and subsidiary points (6SLm.02) cover spoken and multimodal presentations at Stage 6.

Differences: none recorded.

**WA6ELYC3** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Develop a handwriting style that is legible, fluent and automatic and varies according to purpose and audience.

Carry: **CARRIED — Cambridge-verified.**

Cambridge: **6Wp.01** (Stage 6, offset +0, coverage) — “Develop a personal handwriting style to write legibly, fluently and with appropriate speed.”

Basis: Developing a personal handwriting style to write legibly, fluently and with appropriate speed (6Wp.01) is near-verbatim coverage of the WA sentence.

Differences: none recorded.

**WA6ELYC4** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Select and use features of digital tools to create or add to texts for a purpose and audience. Ex: an informative presentation built with a range of digital features.

Carry: **NOT CARRIED.**

Cambridge: **6Wp.03** (Stage 6, offset +0, nearest) — “Begin to choose appropriate ways to lay out and present texts to suit the purpose and audience (handwritten, printed and onscreen).”

Basis: Creating texts with digital tools is not an 0058 objective. Nearest: 6Wp.03 (choosing ways to lay out and present texts — handwritten, printed and onscreen).

Differences: [no-fit] Digital-tool creation: no 0058 counterpart.

### Year 7

**WA7ELAI1** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how language expresses and creates personal and social identities. Ex: dialogue that reveals character, e.g. in a comic.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELAI2** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Recognise language used to evaluate texts, including visual and multimodal texts, and how evaluations of a text can be substantiated by reference to the text and other sources. Ex: shock, fear, anger, happiness, concern; rigorous, biased, trustworthy, consistent, accurate — metalanguage for validity of evidence and reliability of sources.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELAT1** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify and describe how text structures and language features vary in texts according to purpose. Ex: review structure (context -> summary -> judgement); a health awareness poster's persuasive structure and features.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELAT2** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand that the cohesion of texts relies on devices that signal structure and guide readers, such as overviews and initial and concluding paragraphs. Ex: cohesion in a news article; foreshadowing through topic sentences, sentence openers, connectives.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELALA1** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how complex and compound-complex sentences can be used to elaborate, extend and explain ideas. Ex: When dinosaurs roamed the earth, weather patterns shifted significantly and as a result vegetation was depleted; a simple sentence can express sophisticated ideas.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELALA2** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how consistency of tense through verbs and verb groups achieves clarity in sentences. Ex: tense maintained across compound, complex and compound-complex sentences.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELALA3** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse how techniques, such as vectors, angle and/or framing in visual and multimodal texts can be used to create a perspective. Ex: two advertisements for one product aimed at different audiences.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELALA4** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Investigate the role of vocabulary in building specialist and technical knowledge, including terms that have both everyday and technical meanings. Ex: graphic novel terms — gutter, bleed, panel, splash, transitions, emanata.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELALA5** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand and use punctuation, including colons and brackets to support meaning. Ex: adding information to sentences through punctuation forms.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELAW1** — ELAW · Word knowledge · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how to use spelling rules and word origins; for example, Greek and Latin roots, base words, suffixes, prefixes and spelling patterns to learn new words and how to spell them. Ex: change final y to i before a suffix (cried, crying); <anti> antidote/antibiotic, <pre> presume/prepare; drought, bough, plough.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELICO1** — ELICO · Literature and contexts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify and explore ideas, perspectives, characters, events and/or issues in literary texts drawn from historical, social and/or cultural contexts by Aboriginal and Torres Strait Islander, wide-ranging Australian and world authors and creators. Ex: perspectives on the Australian landscape (bush, city, sea) in poems.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELIEN1** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Form an opinion about characters, settings and events in texts, identifying areas of agreement and difference with others' opinions and justifying a response. Ex: class discussion of a favourite character or event.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELIEN2** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explain the ways that literary devices and language features, such as dialogue, and visual and audio features are used to create character, and to influence emotions and opinions in different types of texts. Ex: protagonist/antagonist constructed through dialogue, music, costuming, lighting, framing, camera angles and movement; the same character in a comic book and a film.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELIEN3** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Discuss the aesthetic and social value of literary texts using relevant and appropriate metalanguage. Ex: social values in fairytales/fables; visually appealing picture book covers.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELIEX1** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify and explain the ways that characters, settings and events combine to create meaning in narratives. Ex: traditional stories from Asia; oral mode and visual elements.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELIEX2** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify and explain how literary devices create layers of meaning in texts, including poetry. Ex: imagery in poems and songs by Aboriginal and Torres Strait Islander authors; simile, metaphor, onomatopoeia, alliteration.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELICR1** — ELICR · Creating literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Create and edit literary texts that experiment with language features and literary devices encountered in texts. Ex: a prequel/sequel as a scripted monologue; epistolary form, flashback, multiple narrators.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELYT1** — ELYT · Texts in context · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explain the effect of current technology on reading, creating and responding to texts, including media texts. Ex: social media and vlogs; picture books adapted to short films, animations, audiobooks.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELYI1** — ELYI · Interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use interaction skills when discussing and presenting ideas and information, including evaluations of the features of spoken texts. Ex: a clarifying question on a peer's presentation; vocabulary and sentence structures fitted to purpose and audience.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELYA1** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse the ways in which language features shape meaning and vary according to purpose and audience. Ex: the likely target audience for a television show.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELYA2** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explain how ideas are organised through the use of text structures, such as taxonomies, cause and effect, extended metaphors and chronology. Ex: cause and effect in persuasive texts; an extended metaphor carrying a speech's key idea.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELYA3** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use comprehension strategies, such as visualising, predicting, connecting, summarising, monitoring, questioning and inferring, to analyse and summarise information and ideas when listening, reading and viewing. Ex: key ideas of paragraphs/chapters; formal vs informal speeches compared.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELYC1** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, edit and publish written and multimodal texts, selecting subject matter, and using text structures, language features, literary devices and visual features as appropriate to convey information, ideas and opinions in ways that may be imaginative, reflective, informative, persuasive and/or analytical.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELYC2** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, rehearse and deliver spoken and multimodal presentations for purpose and audience in ways that may be imaginative, reflective, informative, persuasive and/or analytical, by selecting text structures, language features, literary devices and visual features, and using features of voice, including volume, tone, pitch and pace.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELYC3** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Consolidate a personal handwriting style that is legible, fluent and automatic and supports writing for extended periods.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA7ELYC4** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Select and use features of digital tools to create texts for different purposes and audiences. Ex: a multimodal book trailer for a specific audience; an audiobook extract with narration, sound effects and music.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 7 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

### Year 8

**WA8ELAI1** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Recognise how language shapes relationships and roles. Ex: language names informing relationships to Country/Place — the AIATSIS Map of Indigenous Australia. (This is the description the Part 1 course unpacks with its focus questions.)

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELAI2** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how layers of meaning can be created within a text by using literary devices, such as simile and metaphor to evaluate. Ex: irony, hyperbole, parody, understatement — rhetorical devices revealing dark/serious aspects humorously.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELAT1** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explain how text structures and language features vary depending on their purpose, recognising that some texts are hybrids that combine different genres or elements of different genres. Ex: verse novels; mockumentaries.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELAT2** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how cohesion in texts is improved by strengthening the internal structure of paragraphs with examples, quotations and substantiation of claims. Ex: an analytical essay paragraph with quotes and examples; statistics and facts in a persuasive speech.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELALA1** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Examine a variety of clause structures, including embedded clauses, that add information and expand ideas in sentences. Ex: French fries, which are a fattening and unhealthy snack / which are a delicious treat, are made from potatoes.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELALA2** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand the effect of nominalisation in texts. Ex: nominalisation in informative texts — impact on content and tone; achieve -> achievement, act -> action.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELALA3** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Investigate how visual and multimodal texts use intertextual references to enhance and layer meaning. Ex: intertextual references in picture books.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELALA4** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify and use vocabulary typical of academic texts. Ex: evidence, consequence, contradiction, acknowledgement.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELALA5** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand and use punctuation conventions, including semicolons and dashes, to extend ideas and support meaning. Ex: dialogue in drama (interruptions, asides, pauses); I love that film; the graphics were incredible.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELAW1** — ELAW · Word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Apply learnt word knowledge to spell new words and apply strategies to maintain accuracy. Ex: spelling generalisations, base words, affixes; circum -> circumstance, circumference; proofreading, checking an authority, spell check.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELICO1** — ELICO · Literature and contexts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explain the ways that ideas and perspectives may represent the values of individuals and groups in literary texts drawn from historical, social and cultural contexts by Aboriginal and Torres Strait Islander, wide-ranging Australian and world authors and creators. Ex: film/TV by Aboriginal and Torres Strait Islander creators — ways of being, knowing, thinking and doing; short stories by migrant Australian authors.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELIEN1** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Share opinions about the language features, literary devices and text structures that contribute to the styles of literary texts. Ex: music and lighting in a film's style.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELIEN2** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Explain how language and/or visual and audio features in texts position listeners, readers and viewers to respond and form perspectives. Ex: an online class blog/forum on how a short story positions the reader.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELIEX1** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify intertextual references in literary texts and explain how the references enable new understanding of the aesthetic quality of the text. Ex: allusion in a poem.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELIEX2** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse how language features, such as sentence patterns create tone, and literary devices, such as imagery create meaning and effect. Ex: Aboriginal and Torres Strait Islander authors' words setting tone about Country/Place; sensory imagery drawing the reader in.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELICR1** — ELICR · Creating literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Create and edit literary texts that experiment with language features and literary devices for particular purposes and effects. Ex: a two-character script built on dialogue choices; editing imagery and word choices and reflecting on the effect.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELYT1** — ELYT · Texts in context · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify how texts relate to contexts. Ex: famous advertisements/posters and their context; a popular song and its historical context.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELYI1** — ELYI · Interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use interaction skills for identified purposes and situations, including when supporting or challenging the stated or implied meanings of spoken texts in presentations or discussions. Ex: panel discussion protocols on a social issue; active listening — body language, rephrasing, open questions.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELYA1** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (2 atom record(s): separable 2)

> Analyse and evaluate the ways that language features vary according to the purpose and audience of the text, and the ways that sources and quotations are used in a text. Ex: sources and quotations strengthening a persuasive text for its audience.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELYA2** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse how authors and creators use text structures to organise ideas and develop and shape meaning. Ex: an infographic's organisation; a webpage's visual hierarchy.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELYA3** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use comprehension strategies, such as visualising, predicting, connecting, summarising, monitoring, questioning and inferring, to interpret and evaluate ideas when listening, reading and viewing. Ex: graphic organisers and a reading journal; evaluating image selection/composition in a news feature.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELYC1** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, edit and publish written and multimodal texts, organising and expanding ideas, and selecting text structures, language features, literary devices and visual features for purposes and audiences in ways that may be imaginative, reflective, informative, persuasive and/or analytical.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELYC2** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, rehearse and deliver spoken and multimodal presentations for purpose and audience, selecting language features, literary devices, visual features and features of voice to suit formal or informal situations, and organising and developing ideas in texts in ways that may be imaginative, reflective, informative, persuasive and/or analytical.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELYC3** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Consolidate a personal handwriting style that is legible, fluent and automatic and supports writing for extended periods in relevant required contexts.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA8ELYC4** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Select and vary features of digital tools to create texts for different purposes and audiences. Ex: a mock sponsored social media post; a vlog in a platform's style.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 8 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

### Year 9

**WA9ELAI1** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Recognise how language empowers relationships and roles. Ex: communities students belong to; slang of teenage groups reinforcing membership. (The Part 1 course's worked example unpacks this description: empowers / relationships / roles, with focus questions on formal vs informal language, titles and forms of address.)

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELAI2** — ELAI · Language for interacting with others · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how evaluation can be expressed directly and indirectly using devices, such as allusion, evocative vocabulary and metaphor. Ex: advertisements' figurative language and evocative vocabulary; direct evaluative language in product reviews.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELAT1** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Examine how authors and creators adapt text structures and language features by experimenting with spoken, written, visual and multimodal elements and their combination. Ex: linear vs non-linear narrative structures in short stories; interactive graphic novels.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELAT2** — ELAT · Text structure, organisation and features · Standing: SEPARABLE (1 atom record(s): separable 1)

> Investigate a range of cohesive devices that condense information in texts, including nominalisation, and devices that link, expand and develop ideas, including text connectives. Ex: initially, moreover, consequently in an argument.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELALA1** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Identify how authors vary sentence structures creatively for effects, such as intentionally using a dependent clause on its own or a sentence fragment. Ex: His friend, who had left home the previous year, suddenly returned; If you see what I mean; Breathtaking!

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELALA2** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand how abstract nouns and nominalisation can be used to summarise ideas in texts. Ex: the previous argument, the prologue in academic/technical texts; analytical paragraphs with and without nominalisation compared.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELALA3** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse how symbols in visual and multimodal texts augment meaning. Ex: seasons, weather and colours in film; symbols differing across groups and cultures.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELALA4** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse how vocabulary choices contribute to style, mood and tone. Ex: 'Sit down,' she whispered / 'Sit down!' she screamed / 'Sit down?' she argued — dialogue tags altering tone.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELALA5** — ELALA · Language for expressing and developing ideas · Standing: SEPARABLE (1 atom record(s): separable 1)

> Understand and use punctuation conventions for referencing and citing others for formal and informal purposes. Ex: accurate references in formal writing; direct quotation vs reporting sources; a reference list in a slideshow.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELAW1** — ELAW · Word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Use word knowledge to maintain conventional spelling, and recognise that spelling can be varied for particular effects. Ex: neologisms — selfie, Paralympics; dropped letters representing a character's speech.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELICO1** — ELICO · Literature and contexts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse the representations of people and places in literary texts drawn from historical, social and cultural contexts by Aboriginal and Torres Strait Islander, wide-ranging Australian and world authors and creators. Ex: values associated with family in short stories across cultures and times; picture books and graphic novels by Aboriginal and Torres Strait Islander creators representing places.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELIEN1** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Present a personal response to a literary text comparing initial impressions and subsequent analysis of the whole text. Ex: a reading journal recording evolving responses to a novel.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELIEN2** — ELIEN · Engaging with and responding to literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse how features of literary texts influence readers' preference for texts. Ex: a survey of why readers prefer texts (characterisation, setting, plot, themes, figurative language); language crafted for young children in picture books.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELIEX1** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse texts and evaluate the aesthetic qualities and appeal of an author's and creator's literary style. Ex: poems by one author compared for style; two film versions of one story.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELIEX2** — ELIEX · Examining literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse the effect of text structures, language features and literary devices, such as extended metaphor, metonymy, allegory, symbolism and intertextual references. Ex: devices influencing emotional response in a play; metonymy in song lyrics and poetry.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELICR1** — ELICR · Creating literature · Standing: SEPARABLE (1 atom record(s): separable 1)

> Create and edit literary texts, which may be hybrid, that experiment with text structures, language features and literary devices for purposes and audiences. Ex: a print short story made into a short film; a coming-of-age/science-fiction hybrid.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELYT1** — ELYT · Texts in context · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse how representations of people, places, events and concepts relate to contexts. Ex: a public figure across news media and biographies; advertisements from different time periods representing individuals/groups.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELYI1** — ELYI · Interacting with others · Standing: SEPARABLE (2 atom record(s): separable 2)

> Listen to spoken texts that have different purposes and audiences, analysing how language features position listeners to respond in particular ways, and use interaction skills to present and discuss opinions regarding these texts. Ex: a tutorial analysing a famous speech; dialogue strategies — speaking clearly and at appropriate length, questions about stated and implied ideas, restating and summarising.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELYA1** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse and evaluate how language features are used to represent a perspective of an issue, event, situation, individual or group. Ex: a documentary representing a perspective on a contentious issue.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELYA2** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Analyse the use of text structures within paragraphs and extended texts, and evaluate their impact on ideas and meaning. Ex: comparison, contrast, juxtaposition, changed chronological order, expansion and compression of time in non-fiction.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELYA3** — ELYA · Analysing, interpreting and evaluating · Standing: SEPARABLE (1 atom record(s): separable 1)

> Use comprehension strategies, such as visualising, predicting, connecting, summarising, monitoring, questioning and inferring, to compare and contrast ideas and opinions in and between texts when listening, reading and viewing. Ex: a news event across spoken, print and online sources — summarising qualities, identifying opinions, analysing evidence.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELYC1** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, edit and publish written and multimodal texts, organising, expanding and developing ideas, and selecting text structures, language features, literary devices and multimodal features for purposes and audiences in ways that may be imaginative, reflective, informative, persuasive, analytical and/or critical.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELYC2** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Plan, create, rehearse and deliver spoken and multimodal presentations for purpose and audience, using language features, literary devices and features of voice, such as volume, tone, pitch and pace, and organising, expanding and developing ideas in ways that may be imaginative, reflective, informative, persuasive, analytical and/or critical.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELYC3** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Consolidate a personal handwriting style that is legible, fluent and automatic and supports writing for extended periods in relevant required contexts.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA9ELYC4** — ELYC · Creating texts · Standing: SEPARABLE (1 atom record(s): separable 1)

> Select and experiment with features of digital tools to create texts for a range of purposes and audiences. Ex: an advertising campaign (print + audio/visual commercial); an interactive graphic novel or picture book with words, audio and visuals.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 9 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

### Year 10

**WA10ELAI1** — ELAI · Language for interacting with others · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Understand how language can have inclusive and exclusive social effects, and can empower or disempower people. Ex: writing an open letter that uses language to empower a social group; discussing disempowering language, e.g. gendered words manpower or housewife.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELAI2** — ELAI · Language for interacting with others · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Understand that language used to evaluate, implicitly or explicitly, reveals an individual's values. Ex: connotations of elder, senior citizen, geriatric, old timer.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELAT1** — ELAT · Text structure, organisation and features · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Analyse text structures and language features and evaluate their effectiveness in achieving their purpose. Ex: evaluating visual, audio and written features in television and online news/current affairs.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELAT2** — ELAT · Text structure, organisation and features · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Understand how paragraph structure can be varied to create cohesion, and paragraphs and visual features can be integrated for different purposes. Ex: graphic novels; writing a feature article integrating graphics/images.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELALA1** — ELALA · Language for expressing and developing ideas · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Analyse and evaluate the effectiveness of particular sentence structures to express and craft ideas. Ex: sentence beginning with a coordinating conjunction for stylistic effect.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELALA2** — ELALA · Language for expressing and developing ideas · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Analyse how meaning and style are achieved through syntax. Ex: logical relations built by combining main with subordinate clauses (cause, result, manner, concession, condition).

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELALA3** — ELALA · Language for expressing and developing ideas · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Evaluate the features of visual and multimodal texts, and the effects of those choices on representations. Ex: light and dark in drama television.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELALA4** — ELALA · Language for expressing and developing ideas · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Use an expanded technical and academic vocabulary for precision when writing academic texts. Ex: enjambment, end-stop, caesura in an analytical essay on rhythm in poetry.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELALA5** — ELALA · Language for expressing and developing ideas · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Understand how authors use and experiment with punctuation. Ex: ellipses for tentativeness in speech; punctuation representing emotion.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELAW1** — ELAW · Word knowledge · Standing: SEPARABLE (2 atom record(s): separable 2)

> Use word knowledge to maintain conventional spelling and to manipulate standard spelling for particular effects. Ex: 'sensational spelling', e.g. kwik-e-mart.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

**WA10ELICO1** — ELICO · Literature and contexts · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Analyse representations of individuals, groups and places and evaluate how they relate to contexts in literary texts by Aboriginal and Torres Strait Islander, wide-ranging Australian and world authors and creators. Ex: how Aboriginal and Torres Strait Islander authors modernise traditional stories; how a creator's context influences representation.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELIEN1** — ELIEN · Engaging with and responding to literature · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Reflect on and extend others' interpretations of and responses to literary texts. Ex: director's notes arguing an interpretation of a play from close analysis and research.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELIEN2** — ELIEN · Engaging with and responding to literature · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Analyse how the aesthetic qualities associated with text structures, language features, literary devices and visual features, and the context in which these texts are experienced, influence audience response. Ex: classic film then vs now.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELIEN3** — ELIEN · Engaging with and responding to literature · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Evaluate the social, moral or ethical perspectives represented in literary texts. Ex: ethical perspectives on a significant issue in a novel; a documentary's moral perspective vs the viewer's stance.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELIEX1** — ELIEX · Examining literature · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Analyse how text structure, language features, literary devices and intertextual connections shape interpretations of texts. Ex: satire.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELIEX2** — ELIEX · Examining literature · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Compare and evaluate how 'voice' as a literary device is used in different types of texts, such as poetry, novels and film, to evoke emotional responses. Ex: the 'voice' of protest in poems and songs.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELIEX3** — ELIEX · Examining literature · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Analyse and evaluate the aesthetic qualities of texts. Ex: the two parts of the glossary definition of aesthetic.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELICR1** — ELICR · Creating literature · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Create and edit literary texts with a sustained 'voice', selecting and adapting text structures, literary devices, and language, auditory and visual features for purposes and audiences. Ex: a suite of short texts on one key idea in different voices; an autobiographical digital story.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELYT1** — ELYT · Texts in context · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Analyse and evaluate how people, places, events and concepts are represented in texts and relate to contexts. Ex: stereotypes about Australia in popular media.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELYI1** — ELYI · Interacting with others · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Listen to spoken texts and explain the purposes and effects of text structures and language features, and use interaction skills to discuss and present an opinion about these texts. Ex: opinions about a podcast or radio interview in group discussion.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELYA1** — ELYA · Analysing, interpreting and evaluating · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Analyse and evaluate how language features are used to implicitly or explicitly represent values, beliefs and attitudes. Ex: social or political cartoons.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELYA2** — ELYA · Analysing, interpreting and evaluating · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Analyse and evaluate how authors and creators use text structures to organise ideas and achieve a purpose. Ex: organisation of ideas in a documentary.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELYA3** — ELYA · Analysing, interpreting and evaluating · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Integrate comprehension strategies, such as visualising, predicting, connecting, summarising, monitoring, questioning and inferring, to analyse and interpret complex and abstract ideas when listening, reading and viewing. Ex: abstract concepts in advertising; a speech about the meaning of success.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELYC1** — ELYC · Creating texts · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Plan, create, edit and publish written and multimodal texts, organising, expanding and developing ideas through experimenting with text structures, language features, literary devices and multimodal features for specific purposes and audiences in ways that may be imaginative, reflective, informative, persuasive, analytical and/or critical.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELYC2** — ELYC · Creating texts · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Plan, create, rehearse and deliver spoken and multimodal presentations by experimenting with rhetorical devices, and the organisation and development of ideas, to engage audiences for different purposes in ways that may be imaginative, reflective, informative, persuasive, analytical and/or critical.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELYC3** — ELYC · Creating texts · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Consolidate a personal handwriting style that is legible, fluent and automatic and supports writing for extended periods in relevant required contexts.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

**WA10ELYC4** — ELYC · Creating texts · Standing: NO CATALOGUE RECORD (no atom records in the catalogue for this code)

> Select, adapt and experiment with features of digital tools to create texts for a range of purposes and audiences. Ex: two short radio/podcast interviews on one topic for two audiences; a playlist inspired by a written text with a rationale.

Carry: **NOT CARRIED.**

Cambridge: no objective cited (see basis).

Basis: Outside the verified framework's span: Cambridge Primary English 0058 ends at Stage 6. The Cambridge counterpart for this year is Lower Secondary English, which is not harvested or verified in this estate; under the standing code-verification rule no Lower Secondary code may be cited. The WA body remains the scaffold of record for this year on the Australian side; no Cambridge position is claimed.

Differences: [span] Year 10 is beyond Cambridge Primary 0058 (Stages 1-6); the Lower Secondary counterpart is unverified in this estate.

WA-side note: Year 10 index code with no catalogue atom record; the Year 10 index stands at 6 served / 18 fragment / 3 holes (bank census, 13 Dec 2026).

---

## 6. Catalogue layer — 326 atom records

Each atom inherits the carry state of its parent code's row, with its own standing (separation) carried on the atom record. Three disposition classes do not inherit:

- **Standard-neutral (30 atoms):** the IELTS intake atoms under the five INT-IELTS parents. By the distillation record they are standard-neutral; their correspondences live in the separate IELTS mapping register, not in this crosswalk. Not counted as no-fits.
- **Out of span (21 atoms):** the sentence components S.1–S.21 (Skills Bank Master stock, Grade 10 / senior levels) — outside the span of Cambridge Primary 0058. Component-level correspondence belongs to a secondary crosswalk not yet built.
- **Out of span (82 atoms):** the Years 7–9 remedial atoms and the 2 WA10ELAW1 atoms, inheriting their codes' span rows.

**Divided parts judged on their own statements (10 atoms).** Where a code divides into parts whose narrower statements split across the row's verdict — the butcher-method rule: parts are crosswalked where they actually divide — the atom carries its own state instead of inheriting the row's:

| Atom | Parent row | Atom carry state | Why it splits |
|---|---|---|---|
| WA1ELAP4(a) | WA1ELAP4 — PARTIAL | CARRIED IN PART | The letter-represents-more-than-one-sound part is covered at Stage 2 (2Rw.01, offset +1). |
| WA1ELAP4(b) | WA1ELAP4 — PARTIAL | NOT CARRIED | The syllable-must-contain-a-vowel part has no 0058 counterpart. |
| WA2ELAP1(a) | WA2ELAP1 — PARTIAL | NOT CARRIED | The oral-manipulation part (deletion/substitution in spoken words) has no 0058 counterpart. |
| WA2ELAP1(b) | WA2ELAP1 — PARTIAL | CARRIED — verified (2Rw.05) | The reading part is covered at Stage 2. |
| WA2ELAP1(c) | WA2ELAP1 — PARTIAL | CARRIED — verified (2Ww.08) | The writing part is covered at Stage 2. |
| WA3ELAP4(a) | WA3ELAP4 — PARTIAL | CARRIED IN PART | Reading multimorphemic words for meaning is Stage 5 material (5Rv.01, offset +2). |
| WA3ELAP4(b) | WA3ELAP4 — PARTIAL | CARRIED — verified (3Ww.02) | Suffix-addition spelling rules are covered at Stage 3. |
| WA3ELIEX1(a) | WA3ELIEX1 — PARTIAL | CARRIED — verified (3Ri.08, 3Ri.02) | Author portrayal of characters/settings is covered at Stage 3. |
| WA3ELIEX1(b) | WA3ELIEX1 — PARTIAL | CARRIED IN PART | The mood part is Stage 5 material (5Rv.05, offset +2). |
| WA5ELAP1(c) | WA5ELAP1 — CARRIED | CARRIED IN PART | Heteronym pronunciation selection is covered only in part (5Ww.06, 5Ww.07); the selection act is not named in 0058. |

All 326 atom records, with statements, objectives and `gap_elements`, are in the structured data file.

## 7. Container layer — 256 files, population 254 by code

Containers roll up mechanically from their code's row (a container's carry state is its code's). Two reconciliations stand on the face of the record:

1. **Files vs population.** 256 container files stand on disk; the containers manifest counts a population of 254. The difference is exactly two files: the `-rung-spelling` variant files standing under **WA5ELAP1** and **WA6ELAP1** (phonics re-anchor rung variants) — second files under codes the manifest counts once. Both inherit their codes' CARRIED state.
2. **WA5ELAP2 / WA6ELAP2 — two bodies under one code.** The spine sentences crosswalked in §5 for these codes are the morphology statements. The texts standing in their containers are the **reading-fluency bodies** built 13 December 2026 and placed by the first pour. Fluency as such is not named as an objective in 0058; the fluency bodies' nearest objectives are **5SLp.01 / 6SLp.01** (read aloud with accuracy, and increasing confidence and style). The lane packet specified these two codes as *excluded* from the crosswalk (their texts were then unplaced); the pour has since placed them, so this build crosswalks the spine codes normally and flags the divergence here and on the container records. Reconciling the two bodies under one code is tranche T-S4 territory and is named, not settled, here.

The five senior-examination containers are the IELTS intake parents — STANDARD_NEUTRAL, as in §6. The three Year 10 containers (WA10ELAW1, WA10ELYC3, WA10ELYC4, all DRAFT) roll up to their codes' out-of-span rows.

## 8. Simulated crossover — what the data supports

The structured data is built so a per-learner simulation can be computed from it without further desk judgement:

1. **Input:** a learner's attainment set — atom IDs from the student living file (the record that travels with the learner).
2. **Join:** attainment set → `atom_records` on `atom_id`. Each atom record carries `carry_state`, `cambridge_objectives` (verified coverage only), `nearest_objectives` (orientation for not-carried atoms) and `gap_elements` (the discrete elements still to close).
3. **Output, per learner:**
   - **Cambridge position (verified):** the union of `cambridge_objectives` over attained CARRIED_VERIFIED atoms — objectives the learner can be shown as holding, in Cambridge terms.
   - **Scaffold position:** attained CARRIED_PARTIAL atoms — the objective is partially evidenced; the atom's `gap_elements` are the learner's personal closing list.
   - **WA-only attainment:** attained NOT_CARRIED atoms — real attainment on the Australian side for which no Cambridge position is claimed; the nearest objective is shown for orientation.
   - **Out-of-span attainment:** attained Years 7–10 / senior atoms — no Cambridge position is claimable until the Lower Secondary span is verified (§10).
   - IELTS intake atoms are excluded from Cambridge positioning by design (standard-neutral).
4. **What is NOT in this tranche:** the attainment side itself (which atoms a given learner has attained) lives in the living file, and the renderer that presents a simulation to a learner, parent or receiving school is living-file/product work. The crosswalk supplies the complete, verified mapping layer those consume. Years 7–10 simulation is blocked on the missing span. The WA side itself is verified (§4, refreshed 15 December 2026).

## 9. Reconciliations

**The held lane packet (gate G8).** A consignment packet for this same crosswalk was prepared for the Gemini lane (`briefs/a11-ts1-crosswalk-packet-gemini-lane.md`, vendor-handover goal) and is **HELD, not fired**: gate G8 is not cleared — the three lane handshake returns are still outstanding — and it fires only when the Gemini handshake return is collected, graded and committed. This desk build proceeded regardless, on the owner's order that the work move. Conformance with the packet's §3 specification, so the two reconcile if the lane return lands: one row per each of the 273 spine atoms/codes ✓ · fields `scsa_code` ✓ · `family` ✓ · `cambridge_objectives` (real 0058 codes only; NO COVER ↔ this build's NOT CARRIED, with the nearest objective named) ✓ · `cambridge_stage` ✓ · `dialect_routing` ✓ · `standing` carried over ✓ · rows grouped by family (the structured data carries `family` on every row; this document groups by year, the data sorts either way) ✓ · closing summary count (rows returned 273; NO COVER rows 117, of which 14 in-span and 103 out-of-span; unplaceable atoms named — none: every atom resolves) ✓. Two packet items are answered differently on newer facts, both flagged on the face of this document: the packet's exclusion of WA5ELAP2/WA6ELAP2 (§7.2 — the pour placed their texts after the packet was written) and the packet's expectation that Years 11–12 stock be crosswalked as far as it exists (the senior stock beyond the catalogue — the 5,554 stock-run atoms — holds no catalogue records and is outside this tranche's inventoried stock; the thinness is named in §10).

**Naming.** The build register's Part 4 defines T-S1 as the crosswalk *specification*; the controller and the packet call the crosswalk itself A11 (tranche T-S1). This deliverable is filed as **A11 / T-S1** and carries the specification in §2, satisfying both readings.

## 10. Named gaps and what stands next

- **GAP — the missing span (the bridge's chief gap).** Years 7–10 (103 codes) cannot be crosswalked until a Cambridge Lower Secondary English framework is harvested and verified the same way (existence + published text). Until then those rows stand as NOT CARRIED — out of span, and Years 7–10 crossover simulation is blocked. **PLANNED:** a Lower Secondary verification pass in the A3 pattern.
- **RESOLVED — WA-side fidelity (a GAP at build, closed the same day).** The WA sentence-defect repair proved the spine sentences 273 of 273 against the held SCSA scope-and-sequence PDF (ledger `docs/sentence-defect-repair-ledger-2026-12-15.md`, commit `780a87d`); §4 and every row now carry that proven position, and both text corrections (WA1ELYC1, WA10ELIEN2) are carried in §5 and the structured data.
- **GAP — Years 11–12 thinness.** The catalogue holds only a handful of senior records beyond Grade 10 (sentence components S.1–S.21, WA10ELAW1 atoms); the senior book's 5,554 stock-run atoms hold no catalogue records (bank census §2.3) and are outside this tranche. A per-year 11–12 split is a named gap in the register and remains one.
- **GAP — WA0 (pre-primary).** No stock exists; nothing to crosswalk. Named in the controller config and left named.
- **Findings for the Cambridge build (not gaps in this tranche):** the no-fit elements in §4 are the places where the Australian body is *richer* than 0058 (oral phonology at entry, the comprehension-strategy set, visual-literacy techniques, digital creation) — when the Cambridge-side build is assembled, these are the known holes the scaffold does not cover, listed in advance.

## Validation record

- **Verification base size:** PASS — 581 objectives; per-stage counts 90/99/102/106/92/92 match the A3 verification document exactly.
- **Base provenance:** PASS — base re-harvested from the published framework document itself (Cambridge Primary English 0058 Curriculum Framework v2.1, published September 2020, v2.1 June 2025) after the A3 comparison base was found nowhere in the estate; every code A3 assigned (79 distinct) exists in the base.
- **Judged-row completeness:** PASS — the 170 judged rows equal the Years 1-6 spine code set exactly (set equality asserted in the build).
- **Code existence:** PASS — every Cambridge code cited anywhere in this crosswalk exists in the 581-objective base (asserted in the build); no code was assigned by pattern, sequence or plausibility.
- **Row accounting:** PASS — 273 spine rows = 170 judged (Years 1-6) + 103 out-of-span (Years 7-10); verdicts sum to the row total.
- **Atom accounting:** PASS — 326 atom records; every atom parent resolves to a spine code, a sentence component (S.1-S.21) or an IELTS intake parent (INT-IELTS-*).
- **Container accounting:** PASS — 256 container files enumerated on disk; every file resolves to a spine code or an IELTS intake parent; 0 unresolved.

*Filed 15 December 2026. No lesson content was written for this tranche; no Knowledge Bank bodies, student material or voice material are in this repository or were used in this build. The repository remains PRIVATE.*

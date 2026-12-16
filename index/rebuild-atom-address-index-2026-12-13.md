# Skills Bank — Atom Address Index (Phase 1 completion)

**Assembled:** 13 Dec 2026 — builder pass (a separate checker follows). Built by script: `hidden_files/tools/atom_address_index_build.py` (rules stated in its header; re-running it regenerates both outputs).

## Purpose

The bank is a database for a running program (Mike, 13 Dec 02:45). This index is the programmatic address layer over every catalogued atom: one record per atom carrying `{id, parent, level, family, mode, mode_basis, separation, catalogue_source}`, so module selection is a **lookup** on (level, family, mode, separation) — not a search through catalogue prose. It is the input the placement law runs on: a module is selected by addressing the atoms it needs at a rung, in a family, in a mode, and the index returns exactly those records. The machine-readable form is `rebuild-atom-address-index-2026-12-13.json` (same date, same folder); this file is its face.

## Sources and reconciliation

| Catalogue source | Expected | Indexed | Mode basis |
|---|---:|---:|---|
| `rebuild-atom-catalogue-2026-12-13.md` | 273 | 273 | DERIVED |
| `rebuild-atom-catalogue-sentence-components-2026-12-13.json` | 21 | 21 | RECORDED |
| `rebuild-atom-catalogue-elaw10-appendix-2026-12-13.md` | 2 | 2 | RECORDED |
| `ielts-distillation-2026-12-13.md` | 30 | 30 | RECORDED |
| **Total** | **326** | **326** | — |

Reconciliation: 273 + 21 + 2 + 30 = **326**. The total reconciles exactly.

## The derivation rule for the 273 (stated on the face)

The remedial catalogue (`rebuild-atom-catalogue-2026-12-13.md`) carries no Address line. For its 273 records: **id** and **parent** come from the heading / parent line; **level** is the rung — `Year N`, N = the year digit(s) in the WA code; **family** is the letter block in the WA code; **separation** is the separation flag on the parent line; **mode is DERIVED** — never a record field of that catalogue — from the record's Characteristics Mode + Voice line, mapped onto the controlled vocabulary {voice-carried, voice-capture, response-voice, written-artefact} by the first matching branch:

1. **response-voice** — the Voice line begins *“the capture is an explanation or response”*.
2. **voice-carried** — the Voice line begins *“voice carries the capture”* AND the Characteristics Mode is *print-receptive (reading)* (read-aloud: print in, voice out).
3. **voice-capture** — the Voice line states the performance / interaction / spoken presentation is itself spoken and voice ingestion is its native capture.
4. **written-artefact** — the Voice line states a written / created / digital / handwriting / spelling artefact stands, or that voice carries nothing here.

Every one of the 273 index records carries `mode_basis: DERIVED`. The other 53 records (21 sentence components, WA10ELAW1(a)/(b), 30 IELTS-distilled) carry explicit Address/mode fields in their sources and are taken as recorded: `mode_basis: RECORDED`. Recorded modes outside the controlled vocabulary (e.g. the IELTS `aural-receptive`, `print-receptive`, `print-productive`, `oral-productive`, `cross-mode` and the ELAW `text-based (…)` modes) are preserved verbatim — the vocabulary governs the derivation, not the recorded sources.

**Normalisation, stated:** separation values are normalised to hyphen form in the index (`FUSED-EXEMPLAR`, `FUSED-STATEMENT`) — the sources mix hyphen and en-dash spellings of the same flag, and a programmatic lookup needs one spelling. No other recorded value is altered.

## Counts

### By family

| Family | Records |
|---|---:|
| ELAI | 19 |
| ELALA | 48 |
| ELAP | 44 |
| ELAT | 22 |
| ELAW | 7 |
| ELICO | 9 |
| ELICR | 9 |
| ELIEN | 14 |
| ELIEX | 20 |
| ELYA | 28 |
| ELYC | 36 |
| ELYI | 10 |
| ELYT | 9 |
| EXAM | 5 |
| LIST | 6 |
| READ | 7 |
| SENTENCE-COMPONENTS | 21 |
| SPEAK | 6 |
| WRIT | 6 |
| **Total** | **326** |

### By mode, with RECORDED / DERIVED split

| Mode | RECORDED | DERIVED | Total |
|---|---:|---:|---:|
| aural-receptive | 6 | 0 | 6 |
| cross-mode | 5 | 0 | 5 |
| oral-productive | 6 | 0 | 6 |
| print-productive | 6 | 0 | 6 |
| print-receptive | 7 | 0 | 7 |
| response-voice | 0 | 169 | 169 |
| text-based (reading judgement and written production) | 1 | 0 | 1 |
| text-based (written spelling production) | 1 | 0 | 1 |
| voice-capture | 1 | 24 | 25 |
| voice-carried | 1 | 13 | 14 |
| written-artefact | 19 | 67 | 86 |
| **Total** | **53** | **273** | **326** |

### By level

| Level | Records |
|---|---:|
| Year 1 | 37 |
| Year 2 | 36 |
| Year 3 | 32 |
| Year 4 | 31 |
| Year 5 | 30 |
| Year 6 | 27 |
| Year 7 | 26 |
| Year 8 | 27 |
| Year 9 | 27 |
| Grade 10 | 15 |
| Grade 10 and senior | 1 |
| Year 10 | 2 |
| Grades 11–12 | 3 |
| Years 11–12 | 1 |
| Year 12 | 1 |
| senior-examination | 30 |
| **Total** | **326** |

Levels are as recorded for the RECORDED sources (hence `Grade 10`, `Years 11–12`, `senior-examination` etc.) and `Year N` (the WA rung) for the 273 derived records.

### By separation (normalised spelling)

| Separation | Records |
|---|---:|
| FUSED-EXEMPLAR | 13 |
| FUSED-STATEMENT | 1 |
| SEPARABLE | 312 |
| **Total** | **326** |

## Worked lookup — the foundation set, answered from the index

Standing query: *the Year-1 voice-carried atoms — the foundation set.* Answered two ways, because the word is used two ways in the held documents, and the index keeps them apart:

**Strict lookup** — `level = "Year 1" AND mode = "voice-carried"`: the index returns **2** records: WA1ELAP3(a) · WA1ELAP6(a). These are the read-aloud atoms only. On this strict reading the query does **not** return the foundation set, and the index does not pretend it does.

**Umbrella lookup** — `level = "Year 1" AND mode != "written-artefact"` (i.e. mode in {voice-carried, voice-capture, response-voice} — every atom whose Voice line has voice carrying its capture, the foundation design's rule R2 filter): the index returns **27 of 37** Year-1 records (6 voice-capture · 2 voice-carried · 19 response-voice; 10 written-artefact held above).

Umbrella result, in index order: WA1ELAP1 · WA1ELAP2(a) · WA1ELAP2(b) · WA1ELAP2(c) · WA1ELAP3(a) · WA1ELAP6(a) · WA1ELALA1 · WA1ELALA2 · WA1ELALA3 · WA1ELALA4 · WA1ELALA5 · WA1ELAT1 · WA1ELAT2 · WA1ELAT3 · WA1ELYA1 · WA1ELYA2 · WA1ELYA3 · WA1ELYC2 · WA1ELAI1 · WA1ELAI2 · WA1ELIEN1 · WA1ELICO1 · WA1ELYI1 · WA1ELYT1 · WA1ELIEX1 · WA1ELIEX2(a) · WA1ELIEX2(b).

**Tie to the foundation design** (`foundation-interface-khmer-english-DESIGN-2026-12-13.md` §4): the design's foundation set is **27 of the 37 Year-1 atoms**. The umbrella lookup's 27 IDs are **set-identical** to the 27 IDs named in the design's §4 foundation table (verified by this script's set comparison — no ID in either set is missing from the other). The correspondence is exact at the level of the set.

**Non-correspondence in the subclass labels, named honestly:** the design's §4 class names and the index's controlled vocabulary divide the same 27 differently in wording. The design's *Spoken-native* 6 = the index's **voice-capture** 6; the design's *Voice-capture* 2 (read-aloud) = the index's **voice-carried** 2; the design's *Response-voice* 19 = the index's **response-voice** 19. Counts and IDs correspond; two subclass labels are swapped between the two documents. Anyone querying by the design's subclass words alone will mis-select — query by the index vocabulary, or by the umbrella rule.

**Forward-path corroboration:** the same umbrella lookup at Year 2 returns **26** records — the design's counted forward rung is likewise 26 voice-carried atoms (27 + 26 = the 53-atom visible path).

## Parse failures

**None.** Every expected record in all four sources parsed: 273 / 273 remedial records (heading, parent line, Characteristics Mode, Voice line and separation flag all present, every Voice line matching a derivation branch), 21 / 21 sentence components, 2 / 2 ELAW appendix Address lines, 30 / 30 IELTS Address lines. No duplicate IDs across the index.

## State

- REAL: 326 of 326 records indexed in the JSON; counts above are computed from the indexed records by the builder script, not carried from the source catalogues' own count lines.
- The 273 remedial modes are DERIVED (labelled as such in every record); the 53 other modes are RECORDED verbatim.
- OWED: the separate checker pass over this index (named in the commission; not this pass).

*Address index — desk work, 13 Dec 2026. No monolith was touched; nothing was sent.*

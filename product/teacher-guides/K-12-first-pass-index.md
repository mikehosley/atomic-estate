# K–12 First-Pass Teacher Guide Build

**Branch:** `product/atomic-masterclass-draft-v1`  
**Scope:** Kindergarten through Grade 12  
**Status:** First-pass grade guides committed. This is not a claim that all K–12 lessons are complete or classroom-ready.

## Grade-by-grade disposition

| Grade | Curriculum/source lane | First-pass result | Boundary |
|---|---|---|---|
| K | Kindergarten pathway | Operational guide shell | No Kindergarten preamble exists by design; Cambridge Stage 1 is not relabelled as K. |
| 1 | Cambridge Primary English 0058 Stage 1 | Atom-driven guide | Candidate ELAP scripts referenced by handover but source file not retrieved or crosswalked. |
| 2 | Cambridge Primary English 0058 Stage 2 | Atom-driven guide | Actual lesson preambles and handouts not located. |
| 3 | Cambridge Primary English 0058 Stage 3 | Atom-driven guide | Actual lesson preambles and handouts not located. |
| 4 | Cambridge Primary English 0058 Stage 4 | Atom-driven guide | Actual lesson preambles and handouts not located. |
| 5 | Cambridge Primary English 0058 Stage 5 | Atom-driven guide | Actual lesson preambles and handouts not located. |
| 6 | Cambridge Primary English 0058 Stage 6 | Atom-driven guide | Actual lesson preambles and Grade 6→7 transition framework not located. |
| 7 | Secondary | Diagnostic-first provisional guide | Governing curriculum and preambles not verified. |
| 8 | Secondary | Diagnostic-first provisional guide | Governing curriculum and preambles not verified. |
| 9 | Secondary | Diagnostic-first provisional guide | Governing curriculum and preambles not verified. |
| 10 | WA/SCSA Year 10 English | 94 Semester 1 preambles inspected; 84 Semester 2 preambles reported | Unit 3 Lessons 3.1–3.5 absent from the Semester 1 preamble set. Semester 2 canonical source is not readable here; status report says 84 lesson bodies verified and 0/84 daily handouts. |
| 11 | Senior EAL/D ATAR Units 1–2 | Integrated-course provisional guide | Complete Grade 11 preamble corpus not verified. |
| 12 | Senior EAL/D ATAR Units 3–4 | 20 draft preambles extracted | M12-L11–L20 and M13-L06–L15; lesson bodies not written. |

## What is actually built

- One first-pass teacher-guide file for every grade K–12.
- Grade 10 Semester 1 preamble extraction manifest: 94 inspected blocks across Units 1, 2 and 4 plus Unit 3 Lessons 3.6–3.25.
- Grade 10 Semester 2: 84/84 preambles and lesson bodies are reported by the 25 November status reconciliation; the canonical document was not independently read in this pass, and daily handouts are reported 0/84.
- Grade 12 M12 Block 2 extraction JSON: 10 entries, M12-L11–L20.
- Grade 12 M13 Block 4 extraction JSON: 10 entries, M13-L06–L15.
- The K–6 canonical Cambridge Atom bank remains the source of skill-level foundations; the grade guides do not invent lesson titles where preambles are absent.
- The reporting safeguards in the classroom-event contract remain in force: attendance, participation, work production, review and demonstrated learning are separate events.

## Production rules carried forward

1. Skip a blocked grade without pretending it is complete; continue with the next grade where evidence exists.
2. Preserve Cambridge K–6 Stage mappings and Atom dependencies; never relabel a stage.
3. Keep Grades 7–9 unaligned until their governing framework is identified.
4. Keep Grade 10 as its own WA/SCSA course.
5. Preserve Grade 11/12 integrated senior-course continuity without merging the grades' delivery context.
6. Treat a preamble extraction as a teacher-guide scaffold, not a completed lesson body.
7. Keep rights, text identity, verification and handout-release gaps explicit.
8. Do not infer attainment from synthetic test events or task completion.

## Immediate next production order

1. Manufacture lesson entries from available Grade 10 Semester 1 preambles, one lesson at a time; resolve the missing Unit 3 opening lessons. Do not recreate Semester 2 bodies reported complete; audit the 84 source entries when the canonical document is readable, then prioritize the 84 missing handouts.
2. Continue Grade 12 from the next available preamble blocks, preserving source order and draft status.
3. Retrieve the Grade 1 `PREAMBLES.md` and crosswalk the twelve candidate ELAP scripts to Cambridge Stage 1.
4. Retrieve actual Grade 2–6 preambles and match them to the canonical Atom bank.
5. Identify the Grade 7–9 curriculum authority and Grade 11 source packet before writing lesson-level content.

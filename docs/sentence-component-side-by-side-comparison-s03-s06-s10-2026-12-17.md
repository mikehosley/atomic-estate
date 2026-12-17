# Side-by-side comparison: S03 / S06 / S10
**Date:** 17 December 2026  
**Status:** READ-ONLY COMPARISON; NO SPLIT, NO RIGHTS CLEARANCE, NO CLASSROOM RELEASE  
**Branch:** `product/atomic-masterclass-draft-v1`  
**Comparison inputs:** Immutable source Atoms on the feature branch; Gmail exports of the 25 November 2026 Skills Bank Master, chunks 1–3 of 5. The Master exports are dated copies, not independently verified live canonical Google Docs.

## 1. Integrity and scope

| Record | Parent | Immutable source Git blob SHA-1 | Master export |
|---|---|---|---|
| S03 | S.3 | `5ea584d3c54cf85613516a32f1437bc1f0b38582` | Chunk 1 |
| S06 | S.6 | `322823554870f6e488a43e75c33710dc101d0763` | Chunk 2 |
| S10 | S.10 | `0b1a6b5b9a6525a6b39965aa0ccf387d529d512b` | Chunk 3 |

All three Atom records were fetched from the branch and their blob hashes match the recorded source values. This comparison is read-only: no Atom, manifest, index, or assembly file was changed. All three remain quarantined.

**Authority limitation:** The publisher correspondence says the live Google Docs remain canonical and that the 25 November chunks are dated copies for supply. No live Google Doc URL or live-document read-back was available in the connected sources checked for this pass. Therefore every Master comparison below is explicitly against the dated export, not a claim that it is the latest canonical text.

## 2. Classification rules

- **Pure Skill Substrate:** A single-concept, example-free rule or performance criterion that can stand independently and can be assessed.
- **Exemplar Metadata:** A reference to a real named text, speech, song, quotation, creator, edition, locator, and rights evidence. Protected source text is not copied into a replacement atom.
- **Instructional Scaffolding:** Diagnostics, worked teaching examples, invented practice texts/speakers, learner prompts, tiered drills, self-checks, and routing/loop metadata.

Some items have mixed status: the structural move belongs in the skill substrate, while its concrete source material belongs in exemplar metadata and its teaching sequence belongs in scaffolding.

## 3. S03 — Verbatim Quote Embedding

### Core comparison

| Dimension | Immutable Atom S03 | 25 Nov Master export | Classification / finding |
|---|---|---|---|
| Core rule | Select 4–8 exact verbatim words; integrate them into the writer's own grammatical sentence with a lead-in; do not drop a whole-sentence quote beside the point. | Same 4–8-word rule and grammatical integration rule. | **Pure Skill Substrate.** Strong agreement. Retain exactness, word-count constraint, integration, and grammaticality as separate observable criteria. |
| Diagnostic | Code ERR-QT is recorded; Atom does not state the detailed trigger. | Standalone quote drops, paraphrases falsely put in quotation marks, or quotes exceeding 12 words that disrupt syntax. | **Instructional Scaffolding / assessment metadata.** Threshold mismatch: 4–8 is the target; “exceeding 12” is a diagnostic trigger, leaving 9–12-word quotations unclassified. Resolve explicitly; do not silently normalize. |
| Master worked repair | Atom points to two verified lines in the held Australian set text, pp. 9 and 31, but does not reproduce them. | Worked repair uses a named Kirrali passage and a short quotation with p. 31 locator. | Structural demonstration = **scaffolding**; named Kirrali text and exact quotation/page = **Exemplar Metadata**, rights `NOT_ASSESSED`. |
| Remedial tier | Atom says three lanes exist but gives no tasks. | Five invented practice lines; learner selects 4–8 exact consecutive words and writes a grammatical sentence. | **Instructional Scaffolding.** Practice lines are explicitly invented; they can be retained as authored practice content after pedagogical review, not misfiled as literary exemplars. |
| Remedial self-check | Not present in Atom. | Count 4–8 quoted words and check the sentence is complete and grammatical. | **Instructional Scaffolding**, with directly observable criteria. |
| Reinforcement tier | Atom says three lanes exist but gives no tasks. | Six sentence frames using short quotations; includes a frame naming Kirrali alongside a line that is otherwise presented as practice material. | **Instructional Scaffolding**, but provenance ambiguity: the “Kirrali” frame may make invented practice wording appear to be a quotation from the studied work. Must relabel the fictional speaker/character or use a clearly sourced line. |
| Reinforcement self-check | Not present in Atom. | Read sentence without quotation marks; check 4–8 exact words and grammatical fit. | **Instructional Scaffolding.** Useful check, but “sentence without quotation marks” alone does not prove the quote is syntactically integrated; preserve the exact-word check too. |
| Forward tier | Atom says forward requires two verified lines from held set text and hands to S04. | Paragraph task requires both named Kirrali quotations (pp. 9 and 31) woven into a 3–4 sentence analysis. | Skill criterion = **Pure Skill Substrate**; exact literary lines and page references = **Exemplar Metadata**; paragraph task = **Instructional Scaffolding**. Rights and edition remain unresolved. |
| Forward self-check | Not present in Atom. | Checks each quotation is 4–8 words, embedded, accurately referenced, and grammatical when read aloud. | **Instructional Scaffolding / assessment criteria.** |
| Loop wiring | Atom says forward hands to S04; lessons are described only as 3.x/4.x routing in source. | Lists lessons routing to S.3, lesson handoffs, and result-specific progression deficient → reinforcement → forward → S.4-remedial. | **Instructional Scaffolding / system metadata.** Compare with current lesson graph before use. |
| Programme-specific rule | Atom explicitly says the 4–8 Word Rule is the programme's own construction. | Master repeats it as the rule. | **Pure Skill Substrate provenance.** Preserve attribution as programme-authored, distinct from rights in the source quotation. |

### S03 issues to resolve

1. **Diagnostic gap:** Master's “over 12 words” trigger does not cover 9–12-word quotations, although the target rule is 4–8. Define whether the diagnostic should detect every out-of-range quote (under 4 or over 8), and separately detect quote drops, false quotation of paraphrase, and syntax disruption.
2. **Practice-source ambiguity:** One reinforcement frame names Kirrali while its line appears among practice material. Do not imply an invented line is a verified literary quotation.
3. **Canonical correction history:** The separate S03 workbook email draft was explicitly “not yet placed.” Its reinforcement correction applies to that alternative draft, not automatically to the Master. The publisher said S.1–S.12 tiered sets already exist in the Master and the separate Drills workbook was not supplied because it duplicated the Master. Do not merge the draft correction into the Master without canonical review.
4. **Rights:** The two forward quotations are identified by page locators but the exact work title, edition and rights basis are still not established from the records reviewed.

## 4. S06 — Rhetorical Appeals and Audience Positioning

### Core comparison

| Dimension | Immutable Atom S06 | 25 Nov Master export | Classification / finding |
|---|---|---|---|
| Core rule | Connect an appeal/device to an audience shift using a causal “because” explanation; do this for one audience, then compare two differently positioned audiences. | Connect device identification to audience positioning using a frame with an appeal/device, a verb such as compels/prompts/forces/inclines, audience response, and because-reason. | **Pure Skill Substrate.** Strong agreement on causal audience effect; two-audience contrast is a required upper-level criterion. |
| Terminology | Atom calls compels/prompts/forces/inclines a “modal verb set.” | Master calls them “high-utility modal verbs.” | **Terminology defect.** These are lexical verbs, not modal auxiliary verbs in English grammar. Correct the grammatical label in instructional metadata without changing the intended verb choices. |
| Diagnostic | No ERR code; diagnostic not fully reproduced in Atom. | Identifies device-label-only responses that fail to explain the audience's cognitive shift. | **Instructional Scaffolding / assessment metadata.** Aligns with the core skill. |
| Headline worked example | Atom identifies an Australian political exemplar involving a named Australian speaker and a political figure's legacy. | Pearson speech to Whitlam; worked repair links legislative reforms to logos and recognition of Whitlam's constitutional legacy. | Structural causal frame = **Pure Skill Substrate**; Pearson/Whitlam speech and historical claims = **Exemplar Metadata**, rights/source verification pending. |
| Remedial tier | Atom says three lanes exist. | Six invented speaker/speech scenarios; learners complete a causal positioning sentence and use each selected verb at least once. | **Instructional Scaffolding.** Invented speakers and situations, not real exemplars. |
| Remedial self-check | Not present in Atom. | Requires appeal, audience effect, chosen verb, and because-reason. | **Instructional Scaffolding / assessment criteria.** |
| Reinforcement tier | Atom records ethos/pathos/logos and the verb repertoire. | Six intentionally mismatched device/appeal/effect sentences for correction. | **Instructional Scaffolding.** Check answer key carefully; several items conflict with the tier's own classification rule (see issues below). |
| Reinforcement self-check | Not present in Atom. | Distinguishes facts/numbers/records (logos), lived story/feeling (pathos), and experience/character (ethos); checks causal sentence frame. | **Instructional Scaffolding**, but current key/rule needs correction. |
| Forward tier | Atom requires comparing two audiences positioned differently by the same appeal. | Paragraph task about an invented headteacher speech to parents and students; asks for different audience effects and reasons. | **Pure Skill Substrate** criterion operationalised by **Instructional Scaffolding**. |
| Forward worked example | Atom does not include full text. | Two-audience example about cheaper bus fares. It reads “builds logos that compels daily riders”. | **Instructional Scaffolding**, with a grammatical defect: “logos that compels” has an agreement error. Rewrite the construction before reuse. |
| Loop wiring | Atom says forward bridges to S07 and hands to S07-remedial. | Lists lesson routes and deficient → reinforcement → forward → S.7-remedial. | **Instructional Scaffolding / system metadata.** Reconcile lesson route lists against the actual graph. |

### S06 issues to resolve

1. **Grammar terminology:** compels, prompts, forces and inclines are lexical verbs, not modal auxiliaries. Keep the verb repertoire; fix the label.
2. **Forward worked-example agreement:** “logos that compels” is ungrammatical. The clause needs a plural verb (“logos that compel”) or a singular head (“a logos appeal that compels”).
3. **Reinforcement answer-key contradictions:** The tier's own self-check says experience/character supports ethos and lived story/feeling supports pathos. Yet the six deliberately wrong sentences include:
   - the lighthouse keeper's thirty years of experience labelled logos (should be ethos);
   - smoke in a school hallway labelled ethos (the sensory/emotional appeal is pathos);
   - the river rising to the doorstep labelled logos (the lived story is pathos).
   These are not validly repaired by the stated general key if the intended answer differs. Review every item and the expected repair before using the tier.
4. **Rights:** The Pearson–Whitlam worked repair is a real-source exemplar. Exact speech title/date/transcript or recording, stable locator, and rights basis remain unverified. Invented drill scenarios should remain clearly labelled as invented.

## 5. S10 — Comparative Synthesis Connectors

### Core comparison

| Dimension | Immutable Atom S10 | 25 Nov Master export | Classification / finding |
|---|---|---|---|
| Core rule | Use precise comparative connectors to hold two texts in one synthesised argument, not two adjacent summaries; explicitly cross-genre and two-sided. | Use five named connectors to bind cross-genre analyses; develop from joining ideas to cross-genre synthesis and opposing-side argument. | **Pure Skill Substrate.** Strong agreement; retain both synthesis and argumentative pivot as observable criteria. |
| Connector repertoire | Conversely; In sharp contrast; Parallel to this; Similarly; Re-framing this perspective. | Same five connectors. | **Pure Skill Substrate.** Preserve the exact repertoire unless canonical source review authorises a change. |
| Diagnostic | Atom does not state a detailed trigger. | Abrupt paragraph switching without comparative transition words or structural synthesis links. | **Instructional Scaffolding / assessment metadata.** |
| Headline worked example | Atom names a held Kirrali prose text and Archie Roach song. | Contrasts Harrison's prose treatment of personal identity with Roach's lyrical refrain and collective historical return. | Structural comparison = **Pure Skill Substrate**; prose work, song, recording/lyrics, creators and edition = **Exemplar Metadata**, rights pending. |
| Remedial tier | Atom says three lanes exist. | Five sentence-pair joins using the supplied connector; examples explicitly refer to invented works/texts. | **Instructional Scaffolding.** Invented text prompts; no real literary exemplar required. |
| Remedial self-check | Not present in Atom. | Checks connector use, preservation of both ideas, and whether relation/agreement/disagreement is clear. | **Instructional Scaffolding / assessment criteria.** |
| Reinforcement tier | Atom's statement requires two texts held in one argument. | 5–6 sentence comparison of two invented cross-genre texts; must explain what each genre contributes and make a reasoned judgement. | **Pure Skill Substrate** expressed through **Instructional Scaffolding**. |
| Reinforcement self-check | Not present in Atom. | Requires two different connectors, genre-specific analysis, and a reasoned closing judgement. | **Instructional Scaffolding / assessment criteria.** |
| Forward tier | Atom says the forward lane hands to S11-remedial. | 6–8 sentence argument weighing two invented texts on opposite sides; includes a required re-framing pivot and evidence-based judgement. | **Pure Skill Substrate** extended to opposing positions; **Instructional Scaffolding** supplies the scenario and sequence. |
| Forward self-check | Not present in Atom. | Checks at least three connectors, fair presentation of both sides, and judgement based on evidence. | **Instructional Scaffolding / assessment criteria.** |
| Loop wiring | Atom says S15-forward and S16-forward hand into S.10-reinforcement; S10-forward hands to S11-remedial. | Master says no built handout or manuscript lesson references S.10 and no lesson handoffs exist yet. | **Instructional Scaffolding / system metadata.** Material contradiction / progression gap requiring graph reconciliation. |

### S10 issues to resolve

1. **Routing discrepancy:** The Atom records incoming handoffs from S15/S16 and an outgoing handoff to S11. The Master export reports no built handout or manuscript lesson references S.10 and no lesson handoffs. These may refer to different graph layers (skills-bank links vs built lesson references), but must be reconciled explicitly; do not overwrite either claim.
2. **Protocol/task scale mismatch:** The headline five-minute drill protocol describes four disconnected paragraph pairings, while the remedial tier has five sentence pairs and reinforcement/forward require full paragraphs. Clarify whether the five-minute protocol is a separate micro-drill or a stale summary of the tiered sequence.
3. **Rights:** The named Harrison/Kirrali prose source and Archie Roach song/recording/lyric version are not fully identified. Do not copy protected prose or lyrics into the new repository objects.

## 6. Cross-record extraction map

| Content type | S03 | S06 | S10 | Destination if approved |
|---|---|---|---|---|
| Single-concept structural rule | Exact 4–8-word quote integration, lead-in, grammaticality | Device/appeal → audience effect → causal because; compare two audiences | Comparative connectors → synthesis of two texts/positions | Example-free core skill atom |
| Programme-specific repertoire | 4–8 Word Rule | Ethos/pathos/logos; compels/prompts/forces/inclines (label corrected) | Five named connectors | Skill atom, with provenance |
| Named real works/speech/song | Kirrali set text, pp. 9 and 31 | Pearson speech to Whitlam / legislative legacy | Harrison/Kirrali prose + Archie Roach song | Exemplar metadata only; no rights clearance implied |
| Invented drill scenarios/texts | Remedial/reinforcement invented lines; ambiguous Kirrali-labelled frame | Invented speakers and scenarios across tiers | Invented text pairs and scenarios across tiers | Instructional scaffolding, explicitly labelled synthetic |
| Worked examples | Some real Kirrali quotes; some invented lines | Pearson/Whitlam model plus invented tier examples | Harrison/Roach model plus invented tier examples | Real-source reference → exemplar metadata; invented demonstrations → scaffolding |
| Diagnostics and self-checks | ERR-QT; count, exactness, grammar | Device/effect causal check; appeal matching | Transition, synthesis, genre and evidence checks | Assessment/scaffolding layer |
| Tier progression | Five-item remedial → six-frame reinforcement → two-source paragraph forward | Six-item remedial → six repairs → two-audience paragraph | Five joins → cross-genre paragraph → opposing-side argument | Instructional scaffolding; preserve tier identity and criteria |
| Routing / lesson links | 3.x/4.x lesson lists; S.3 → S.4 | 3.x/4.x lesson lists; S.6 → S.7 | Master reports no built lesson routes; Atom records S15/S16 incoming and S11 outgoing | Curriculum graph / routing metadata, after reconciliation |

## 7. Comparison conclusions

### What can be separated conceptually

- **S03:** The 4–8-word quotation-integration rule is structurally independent of the Kirrali lines. The exact lines and their page locators belong in exemplar metadata. The invented remedial and reinforcement practice content belongs in scaffolding.
- **S06:** The causal audience-positioning structure is independent of the Pearson/Whitlam worked exemplar. Invented speaker drills belong in scaffolding. The two-audience comparison is not optional decoration; it is a required higher-tier performance criterion.
- **S10:** The connector-and-synthesis structure is independent of the Harrison/Roach exemplar. Invented cross-genre and opposing-side tasks belong in scaffolding. The progression from sentence joining to cross-genre synthesis to argument weighing should remain explicit.

### What is not yet approved

- No replacement skill atom has been drafted or created.
- No exemplar metadata object has been created.
- No rights status has been promoted beyond `NOT_ASSESSED`.
- No tier, worked example, diagnostic, self-check, or routing instruction has been silently rewritten.
- No live-canonical equivalence has been established.
- No assessment validity claim has been made from the drills alone.

## 8. Required next gates

1. Obtain a live Google Docs read-back or publisher confirmation that the 25 November re-cut is still controlling for S03/S06/S10.
2. Reconcile every discrepancy listed above with the source owner; log accepted corrections separately from original text.
3. Identify exact editions and rights evidence for Kirrali, Pearson/Whitlam, and Harrison/Roach materials. A bibliographic citation is not a rights grant.
4. Check the existing assessment probes/marking criteria for each written-artefact outcome; the recovered drills and self-checks are not automatically validated assessment instruments.
5. Only after those gates, draft candidate example-free skill atoms and linked exemplar metadata for review. Keep all original IDs quarantined during this work.
6. Test candidate structures with the real inventory validator and common assembly entry point. Do not lift quarantine merely because JSON/schema validation passes; instructional and rights review must also pass.

**Final disposition:** This comparison supports a credible three-way separation model—skill substrate, exemplar metadata, instructional scaffolding—but also identifies substantive defects and routing discrepancies. The three immutable source Atoms remain unchanged and quarantined. This document is a review artifact, not a split or release decision.

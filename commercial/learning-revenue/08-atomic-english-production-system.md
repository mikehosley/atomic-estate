# Atomic English Production System — Reference Architecture

**Status:** Target operating architecture. This specification describes the system to build; it does not claim that every pipeline stage, integration or production control is already implemented.

## 1. Strategic purpose

Atomic Estate is not merely a collection of English lessons or a YouTube channel. It is a structured knowledge asset and a repeatable publishing system.

The core production question is:

**How do we turn a verified, rights-cleared learning objective into many useful, audience-appropriate products without losing accuracy, provenance, quality or control?**

The answer is a traceable manufacturing pipeline. One source of truth feeds multiple outputs. Products are assembled from approved components; they are not improvised independently by each channel or vendor.

## 2. The asset layers

| Layer | Function | Required integrity |
|---|---|---|
| Source and evidence | Authoritative curriculum, research, public-domain works, licensed sources and internal authored material | Provenance, version, permitted use |
| Atoms | Smallest teachable knowledge or skill units | Stable ID, definition, scope, source trail, status |
| Skills Bank | Canonical catalogue of atoms and their relationships | One record of truth; no duplicate identities |
| Blocks | Load-bearing teachable units composed from atoms | Explicit construction manifest and sequence |
| Containers | Organised bodies of blocks by family, grade, semester or programme | Manifest, inclusion rules, version |
| Curriculum crosswalks | Addressing against named standards and frameworks | Code-level evidence and verification state |
| Lesson specifications | Objectives, prerequisites, teaching sequence, practice and evidence | Traceability to approved source components |
| Product assemblies | Learner, teacher, school, publisher and media packages | Versioned assembly recipe and rights scope |
| Distribution assets | Video, web, print, interactive, LMS and partner deliverables | Output validation, metadata and release record |

An output must never become a new untraceable source of truth. Corrections flow back to the canonical layer, then affected products are rebuilt.

## 3. The manufacturing pipeline

1. **Intake** — receive a curriculum requirement, editorial brief, market need or production request.
2. **Resolve** — identify the exact framework, grade/age band, audience, learning outcome and canonical records.
3. **Provenance check** — confirm source, version, rights standing and evidence.
4. **Eligibility gate** — reject quarantined, incomplete, duplicate, malformed or unverified components unless the output explicitly labels the limitation and is approved for that purpose.
5. **Instructional design** — assemble a lesson specification from approved atoms, blocks and containers; declare prerequisites and intended evidence.
6. **Differentiation** — generate level, language, accessibility, remediation, extension and delivery variants without changing the underlying learning claim.
7. **Product assembly** — render teacher guide, student handout, practice, assessment, worked examples, substitute handoff, video script, captions, slides and digital package from the same approved specification.
8. **Independent QA** — validate curriculum alignment, factual accuracy, pedagogical sequence, age fit, accessibility, rights, safeguarding and output integrity.
9. **Release packaging** — create immutable version, manifest, checksums, source references, rights profile and audience metadata.
10. **Distribution** — publish only to approved channels, storefronts, institutions or partners.
11. **Feedback and correction** — collect aggregate usage, teacher feedback, defects and market evidence; revise canonical components through controlled change.
12. **Rebuild and retire** — identify all affected outputs when a source component changes; rebuild, supersede or withdraw them with a recorded reason.

No stage should silently promote a draft, generated output or unverified mapping to verified status.

## 4. One source, many products

A canonical lesson specification can support multiple output families:

- **Learner:** explanation, worked example, guided practice, independent practice, revision, diagnostic and extension.
- **Teacher:** preamble, lesson run sheet, minute-by-minute options, handout, answer guidance, differentiation, assessment rubric and reflection.
- **Substitute:** cold-start instructions, OCR/handout opening, five-minute orientation, teacher preamble, classroom contingencies and completion record.
- **Family:** plain-language learning objective, what the learner practised, evidence of work and suggested support—without exposing other students or making unsupported attainment claims.
- **School/admin:** attendance, lesson delivery, completion, curriculum coverage, exception and operational reports with role-appropriate access.
- **Media:** video lesson, short explainer, audio, captions, visual sequence, quiz and playlist-ready episode.
- **Publisher/partner:** licensed manuscript, print-ready files, digital packages, translation source kit and distribution metadata.
- **Professional learning:** teacher masterclass, implementation guide, case study and quality calibration.

These are different products, not merely different file formats. Each needs a clear user, purpose, evidence standard, rights profile and release test.

## 5. Audience and product dimensions

Every production request must declare the dimensions that materially change the output:

- learner age and grade / stage;
- prior knowledge and prerequisite profile;
- proficiency or support level;
- curriculum / jurisdiction / examination framework;
- language and locale;
- learner, teacher, substitute, parent, administrator or institutional audience;
- delivery mode: classroom, independent, print, video, web, LMS or blended;
- accessibility requirements;
- intended duration and lesson calendar;
- assessment purpose and permitted inference;
- safeguarding and audience classification.

Do not assume one grade, one curriculum, one language or one media format can represent all users.

## 6. Production contracts and data model

Every output should have a machine-readable production manifest with at least:

- `production_id`, `product_id`, `version`, `status`;
- canonical atom, block, container and lesson IDs;
- curriculum framework, code, mapping status and evidence;
- intended audience, age band, grade, language and locale;
- learning outcomes, prerequisites and assessment evidence;
- source references and rights/permission identifiers;
- assembly recipe, template and generator versions;
- human reviewer IDs/roles and approval timestamps;
- accessibility, safeguarding and privacy decisions;
- output files, hashes, destinations and publication status;
- supersedes/superseded-by relationships and correction history.

The manifest must support deterministic rebuilds. If the same inputs and approved generator version are used, the system should produce equivalent outputs or explain why not.

## 7. Quality gates

A product cannot be released merely because it is polished or fluent.

**Knowledge gate:** atom definitions, source and relationships are sound.

**Curriculum gate:** claims match the named framework and mapping status; no implied alignment beyond evidence.

**Instruction gate:** prerequisite order, modelling, guided practice, independent practice and checks for understanding are coherent.

**Development gate:** language, cognitive load, examples and expectations suit the declared audience.

**Assessment gate:** assessment measures the stated objective; results are not over-interpreted.

**Rights gate:** every source and asset has documented permitted use for the output and destination.

**Safeguarding/privacy gate:** child-facing design, data minimisation, consent/authority and publication settings are correct.

**Accessibility gate:** captions, readable layout, alternative text and other required accommodations are checked.

**Technical gate:** schema, links, files, hashes, render, mobile and print output validate.

**Release gate:** named accountable approver accepts the exact immutable version.

## 8. Automation boundaries

Automate repeatable, testable work:
- ID resolution and dependency traversal;
- schema and manifest validation;
- duplicate and quarantine checks;
- curriculum crosswalk lookups;
- template rendering and export;
- caption timing checks and file integrity;
- version diffs, rebuild impact and release packaging;
- analytics aggregation and operational reports.

Keep accountable human review for:
- educational correctness and developmental appropriateness;
- disputed source interpretation;
- curriculum claims where evidence is ambiguous;
- rights and consent decisions;
- safeguarding and child-directed classification;
- material corrections, incidents and final release approval.

AI may draft, transform, classify or check. It must not self-certify its own output or silently change canonical records. Every AI-produced artifact is versioned, source-linked and reviewable.

## 9. Factory operating model

Separate the reusable factory from individual audience-facing imprints:

- **Knowledge operations:** canonical bank, provenance, curriculum mapping and change control.
- **Instructional design:** lesson architecture, sequence and assessment.
- **Production engineering:** deterministic assembly, rendering, validation and release.
- **Editorial studios:** subject-, audience- and language-specific creative production.
- **Rights and compliance:** grants, licences, assets, permissions and platform obligations.
- **Distribution operations:** channel portfolio, storefronts, LMS, institutional delivery and partners.
- **Research and measurement:** learning usefulness, teacher adoption, product performance and defect analysis.

One person may hold multiple roles at early scale, but the responsibilities and approval boundaries remain explicit.

## 10. Build sequence

**Foundation:** canonical IDs, schemas, provenance, rights statuses, curriculum status and dependency graph.

**Manufacturing:** one verified lesson through deterministic teacher, learner and media assembly; automated validation and immutable release package.

**Portfolio:** multiple channel/product charters mapped to distinct audiences and content supply.

**Distribution:** owned web/catalogue, video platforms, direct storefront, institutional delivery, print and publisher/partner licensing.

**Scale:** localisation, multiple curricula, API/LMS integrations, partner pipelines, analytics and scheduled rebuilds.

The build sequence is staged; the target architecture is not limited to the first pilot.

## 11. Non-negotiable operating truths

- The atomised corpus is the source asset; YouTube is a destination.
- One approved source may support many products, but each product must retain traceability.
- A channel is an audience proposition, not a storage folder.
- Channel count is determined by audience and operating evidence, not by an arbitrary minimum.
- No product is more authoritative than its underlying source records.
- A generated output is not verified because it looks professional.
- No rights, permissions, curriculum coverage, learning outcome or customer demand may be invented.
- Real learner data is not a growth asset; minimise collection and protect it.
- The system must make gaps visible rather than smoothing them over.

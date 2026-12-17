# AE2-ENG-CHARTER-001
## Engagement Knowledge Base Silo Charter

**Charter ID:** AE2-ENG-CHARTER-001  
**Version:** 1.0.0  
**Status:** Approved for implementation; controlled release  
**Effective date:** 2026-12-17  
**Parent authority:** AE2-GOV-001 v1.0.0  
**Owning domain:** Atomic Estate 2.0 — Engagement Knowledge Base  
**Canonical repository path:** `v2/engagement/governance/AE2-ENG-CHARTER-001.md`

---

## 1. Purpose

This charter establishes the authority, boundaries, operating rules, evidence standards, records, and change controls for the Atomic Estate 2.0 Engagement Knowledge Base (the **Engagement Silo**).

The Engagement Silo is a governed, accretive knowledge system for discovering, acquiring, classifying, testing, measuring, refining, and reusing methods that improve audience engagement and participation.

It is an evidence-producing engineering capability, not a collection of tips, a content-marketing repository, or an authority on curriculum and learning outcomes.

## 2. Authority and precedence

1. AE2-GOV-001 v1.0.0 is the estate-wide governing authority and remains binding.
2. This charter is subordinate to AE2-GOV-001. It specializes that authority for the Engagement Silo; it does not amend, replace, or reinterpret estate-wide governance.
3. Applicable law, rights-holder terms, privacy obligations, and security requirements remain controlling.
4. Schemas, registries, operating procedures, workflows, and validators implement this charter. They cannot silently weaken it.
5. In a conflict, the higher authority prevails. The conflict must be recorded and the affected operation must fail closed until resolved.
6. The eight governance disciplines of AE2-GOV-001 apply to this silo: end-to-end traceability; immutable audit trail; separation of duties; configuration control; fail-closed quality gates; exception management; operational monitoring; and data protection.
7. The exact canonical text of AE2-GOV-001 must be linked in the estate governance register. Until that source is present and machine-verifiably identified in this repository, the Engagement Silo's crosswalk to its detailed clauses is provisional. No claim of full clause-level compliance may be made from this charter alone.

## 3. Mission and intended capability

The silo shall build and maintain reusable, evidence-graded knowledge for:

- Audience discovery, identification, segmentation, and context.
- Audience onboarding, orientation, readiness, and expectation-setting.
- Attention, comprehension, participation, motivation, persistence, and retention.
- Classroom and face-to-face learning engagement.
- Online learning and interactive exercises.
- Video and YouTube engagement, including production and audience-retention practices.
- Audio, spoken instruction, and voice-supported learning experiences.
- Textbooks, written instruction, and other publishing formats.
- Transfer and adaptation of methods across audiences and media.

The knowledge base must improve through a traceable cycle:

**Acquire → assess → formulate → test → measure → review → revise → reuse or retire.**

Accumulation means that prior evidence, failed attempts, limitations, and lineage remain available. It does not mean that every added method is accepted as effective.

## 4. Scope and exclusions

### 4.1 In scope

The silo owns:
- Engagement-method definitions and version histories.
- Audience and context classifications used by engagement methods.
- Onboarding models and their evaluation.
- Research-source records and evidence assessments.
- Experiment plans, result records, analysis, and decisions.
- Engagement-specific metrics, instruments, and measurement protocols.
- Adaptation records showing how a method changes across contexts or media.
- Engagement-specific quality gates, validation code, registries, and monitoring.
- Documented failures, null results, adverse effects, and retirement decisions.

### 4.2 Out of scope

The silo does not own or alter:
- Curriculum standards, curriculum mappings, or instructional authority.
- Atomic skills/objectives definitions or objective-outcome attainment judgements.
- OCR source-of-truth records or canonical content adjudication.
- Phonics lexicons, phoneme/grapheme authority, pronunciation standards, or voice-processing decisions.
- Voiceprints, voice models, raw learner audio, or voice security domains.
- Assessment answer keys, grading authority, or learner academic records.
- Publishing release authority outside engagement-specific artifacts.
- Estate-wide governance, security policy, or audit infrastructure.

The Engagement Silo may consume typed, version-pinned references to these domains under their published interfaces. It may not write to them or treat engagement signals as evidence of their correctness.

## 5. Core principles

### 5.1 Evidence before claims
Every method must distinguish what is hypothesized, externally reported, locally observed, tested, and independently replicated. A method's presence in the repository is not evidence of effectiveness.

### 5.2 Traceable provenance
Every source and method must have a stable identity, origin, acquisition record, version, and attributable history. External claims must be traceable to their sources.

### 5.3 Preserve negative evidence
Failed, inconclusive, harmful, and null experiments are retained. Results are never erased to improve apparent performance. Corrections are new, attributable records.

### 5.4 Separate engagement from learning
Exposure, impressions, clicks, views, watch time, attendance, and participation are not equivalent to knowledge acquisition, comprehension, retention, or transfer. These dimensions must be measured and reported separately.

### 5.5 Context-bound conclusions
No method is universally effective by default. Conclusions must specify audience, starting point, setting, medium, delivery conditions, and known limits.

### 5.6 Adaptation requires evidence
A method transferred to a new audience or medium becomes a traceable adaptation. Its source version, changes, rationale, and new test requirements must be recorded. Transferability is a hypothesis until tested.

### 5.7 Privacy and least privilege
Collect only data necessary for the declared evaluation. Keep identifiable learner data and raw media outside this public repository in separately governed stores. Use aggregate or appropriately pseudonymized measures and opaque evidence references.

### 5.8 Reproducibility
An experiment must pin the method version, instruments, protocol, relevant configuration, analysis procedure, and observation window. A result that cannot be reconstructed is not a validated result.

## 6. Required knowledge records

The following records are mandatory where applicable. Their schemas are normative implementation contracts.

### 6.1 Source record
Each acquired source records:
- Permanent source ID and source type.
- Full citation and stable URI or retrieval locator.
- Author, publisher, publication date, and acquisition date where available.
- Rights/licence status and permitted use.
- Source content hash or a clearly identified hash of the acquired artifact.
- Evidence type, relevance, limitations, and assessment notes.
- Reviewer and review date.

Do not copy substantial protected source content into the repository. Record metadata, permitted extracts, and original synthesis.

### 6.2 Method record
Each method records:
- Permanent method ID and semantic version.
- Title, lifecycle status, creation date, and attributable history.
- Source provenance and source-version references.
- Evidence type, evidence quality, confidence, and basis for the judgement.
- Intended audience segments, starting point, exclusions, and accessibility considerations.
- Contexts and media in which the method is intended to operate.
- Problem statement and falsifiable hypothesis.
- Proposed mechanism and expected result.
- Operational steps, required resources, and adaptation rules.
- Measurement dimensions, baseline requirement, and design guidance.
- Limitations, failure conditions, risks, and known counter-indications.
- Relationships to other methods, experiments, and source records.

### 6.3 Onboarding record
Each onboarding model records:
- Intended audience segment and entry assumptions.
- Audience needs, readiness, prior knowledge, and relevant barriers.
- Objectives, expectations, and success criteria communicated to the audience.
- Confidence, relevance, accessibility, and participation supports.
- First meaningful action or experience.
- Sequence and timing of onboarding steps.
- Measures of orientation, readiness, participation, and subsequent outcomes.
- Failure conditions, feedback loops, and revision history.

Onboarding must be evaluated as a sequence of audience experiences, not solely by a completion click.

### 6.4 Experiment record
Each experiment records:
- Permanent experiment ID and linked method ID/version.
- Question, hypothesis, audience segment, context, medium, and setting.
- Planned sample, actual sample, denominator, and recruitment/selection method.
- Baseline, comparison design, instruments, and observation period.
- Assignment method or explicit quasi-experimental design.
- Relevant confounders and how they will be handled.
- Missing-data and exclusion rules.
- Predefined outcomes, analysis procedure, and decision criteria.
- Result references, deviations, limitations, and adverse effects.
- Review decision and resulting method lifecycle action.

An experiment plan and an experiment result are distinct states. Planned experiments must not be represented as completed tests.

### 6.5 Result and audit records
Results are append-only. A result must identify the experiment and protocol version to which it belongs. Corrections, re-analysis, or later follow-up are new linked records; they do not replace the original result.

Audit events must integrate with the estate's approved audit mechanism. Where the canonical mechanism is not yet available to this silo, local records must preserve actor, UTC timestamp, action, object identity/version, input/output hashes where applicable, configuration, decision, and prior-event linkage. A local mechanism must not be represented as the estate's authoritative audit ledger.

## 7. Evidence classification and lifecycle

### 7.1 Evidence classes

At minimum, distinguish:
- **External research:** published empirical research or systematic synthesis.
- **Platform guidance:** documentation or analytics guidance from a platform provider.
- **Expert guidance:** informed professional advice without equivalent empirical validation.
- **Practice report:** practitioner account or case description.
- **Local experiment:** controlled or quasi-experimental test in the silo's declared context.
- **Unverified claim:** assertion not yet adequately substantiated.

Evidence quality and confidence are separate judgements. Each judgement requires a written basis. Platform documentation may explain how a metric is calculated; it does not establish that a method improves learning.

### 7.2 Method lifecycle

Allowed lifecycle states:

`proposed → under_evaluation → tested → validated`

A method may also transition to `superseded` or `retired`.

- **Proposed:** sufficiently specified to review; not yet tested locally.
- **Under evaluation:** source, design, risks, or feasibility are being examined.
- **Tested:** at least one documented local test has been completed; this status does not imply success.
- **Validated:** evidence meets a documented validation threshold for a specified audience and context. Replication or a justified equivalent evidence basis, confidence assessment, limitations, and an attributable approval decision are required.
- **Superseded:** replaced by a new method/version; prior records remain discoverable.
- **Retired:** no longer recommended or maintained for use; rationale and known risks remain recorded.

No automatic promotion is permitted. A validator may check required fields and evidence links, but it cannot independently declare pedagogical effectiveness.

## 8. Measurement framework

Maintain distinct outcome dimensions:

1. Initial attention.
2. Sustained engagement.
3. Participation and interaction.
4. Completion.
5. Retention and persistence.
6. Knowledge acquisition.
7. Retrieval and comprehension.
8. Application and transfer.

Each experiment must select only relevant dimensions and define operational measures for them.

Rules:
- Report counts and denominators alongside rates.
- State sample size, observation period, missing data, and exclusions.
- Preserve baseline and comparison information.
- Distinguish descriptive association from causal evidence.
- Record audience mix, context, delivery conditions, and material confounders.
- Do not infer learning from attention or engagement metrics.
- Do not infer long-term retention from immediate post-tests.
- Do not infer transfer from success on the practiced task alone.
- Treat platform analytics as behavioral telemetry, not direct measures of learning.

## 9. Research acquisition and method development

Research acquisition shall be systematic and attributable. Priority domains include:
- Audience segmentation and audience research.
- Onboarding, orientation, and user experience.
- Learning science and cognitive psychology.
- Motivation, self-efficacy, and participation barriers.
- Instructional design and formative assessment.
- Active learning, retrieval practice, spacing, feedback, and peer learning.
- Narrative structure, storytelling, and explanation.
- Documentary and educational video production.
- YouTube audience retention and platform analytics.
- Human-computer interaction and interactive learning.

For each candidate source:
1. Assess relevance to a defined audience problem.
2. Assess source authority, method, sample, and limitations.
3. Extract a concise original method specification rather than copying the source.
4. State the mechanism as a hypothesis where causal support is absent.
5. Define a practical test and measurable outcome.
6. Record conflicts with other evidence.
7. Preserve a clear distinction between external evidence and local results.

A source's popularity, search ranking, or professional reputation alone is not sufficient evidence of effectiveness.

## 10. Experimentation and scale-up

Testing shall proceed progressively when representative records and data are available:

1. **Atomic record tests:** identity, schema, provenance, references, versioning, and privacy.
2. **Small-batch tests:** registry integrity, lifecycle transitions, result linkage, and exception handling.
3. **Representative context tests:** classroom, online, video, audio, or written delivery as applicable.
4. **Cross-context tests:** controlled adaptations with separate evidence for each audience and medium.
5. **Scale tests:** throughput, data quality, monitoring, exception load, reproducibility, and operational resilience.

Do not delay useful small-scale tests merely because the full corpus is incomplete. Do not scale a method whose identity, provenance, privacy, measurement, or result records fail required gates.

Scale testing must report, where applicable:
- Number of records and experiments processed.
- Validation throughput and latency.
- Missing or invalid references.
- False acceptance and false rejection.
- Defects detected by gate.
- Exception queue size and age.
- Rework and correction rate.
- Ability to reconstruct lineage and reproduce results.
- Privacy/security incidents and containment results.

## 11. Quality gates and exception handling

The silo shall implement automated checks for:
- Stable identity and unique IDs.
- Schema and controlled vocabulary compliance.
- Source provenance and rights status.
- Version and lineage consistency.
- Method/experiment/onboarding cross-references.
- Lifecycle transition validity.
- Measurement completeness and denominator reporting.
- Separation of engagement and learning-outcome claims.
- Privacy restrictions and prohibited data.
- Append-only result and history behavior.
- Configuration pinning and reproducibility metadata.

Missing evidence, broken lineage, unresolved rights, prohibited data, or invalid state transitions must fail closed.

Exceptions must have a unique ID, severity, affected object, description, owner, containment action, rationale, approval authority, expiry/review date, and resolution evidence. No exception may waive a legal, privacy, security, or higher-level governance requirement. Review-only waivers, if permitted by AE2-GOV-001, must follow its authorization and audit rules. Blocker or quarantine conditions cannot be silently waived.

## 12. Separation of duties and security boundaries

The Engagement Silo is independent from curriculum/objective-outcomes and voice-processing workstreams.

It may exchange controlled evidence packages and typed references with those domains, but:
- It must not share credentials, secrets, unrestricted write access, or execution privileges.
- It must not execute imported scripts or artifacts merely because they are referenced.
- It must validate identity, provenance, hashes, permissions, and declared data class at each boundary.
- It must not accept a partner domain's assertion as a substitute for its own required validation.
- Compromise or failure in one domain must not create unrestricted lateral access to another.
- Human review and approval roles must be separated from authorship and automated validation where the governing control requires it.

Engagement metrics may inform instructional design discussions. They cannot certify curriculum alignment, phonics accuracy, voice quality, or learner attainment.

## 13. Data protection and repository rules

The public Git repository must not contain:
- Student names, contact details, IDs, or directly identifying records.
- Raw student work or learner dossiers.
- Raw learner audio/video or voiceprints.
- Authentication tokens, API keys, passwords, or private credentials.
- Sensitive personal data or unredacted incident material.

Use aggregate or pseudonymous measures only where re-identification risk is controlled. Keep raw evidence in the appropriate restricted system and reference it using opaque identifiers. Apply retention, deletion, access, and consent rules in the authoritative data-protection policy.

A basic denylist scanner is only a preliminary control. It is not proof of comprehensive privacy or data-loss prevention.

## 14. Roles and decision rights

- **Charter owner / silo accountable owner:** approves scope, priorities, and charter revisions; authorizes lifecycle policy and validation thresholds.
- **Research curator:** acquires sources, records provenance, and prepares evidence assessments.
- **Method author:** drafts method records and proposed adaptations.
- **Experiment owner:** preregisters and operates a test, maintains protocol fidelity, and records deviations.
- **Analyst/reviewer:** examines data quality, analysis, limitations, and conclusions independently of the experiment owner where practicable.
- **Validator:** operates deterministic structural and policy checks; cannot self-approve substantive effectiveness.
- **Release approver:** authorizes controlled releases under applicable estate governance, distinct from creator and validator where required.

One person may perform multiple roles only where the parent governance permits it and the record makes the role combination explicit. No local role assignment overrides estate-wide separation-of-duties requirements.

## 15. Monitoring and reporting

The silo shall maintain a current view of:
- Method counts by lifecycle state and evidence class.
- Source acquisition and rights-review status.
- Planned, active, completed, and inconclusive experiments.
- Results by audience, context, medium, and measurement dimension.
- Methods with replicated evidence versus single-context evidence.
- Failed methods, adverse effects, and unresolved limitations.
- Open exceptions, gate failures, and privacy/security findings.
- Data quality, validation performance, and scale-test results.

Reports must not collapse distinct outcomes into a single engagement score unless the composite is explicitly defined, justified, and accompanied by its component measures.

## 16. Change control and release

1. Every charter, schema, validator, method, experiment protocol, and configuration change is version-controlled.
2. Existing records and results are not overwritten to conceal history. Use a new version or append-only linked record.
3. Changes to schemas or lifecycle rules require migration notes, compatibility assessment, tests, and a recorded rationale.
4. Changes affecting interfaces to other silos require review by the owning domain.
5. Changes affecting estate-wide controls require review against AE2-GOV-001 and the appropriate estate authority.
6. A release must identify its source commit, configuration, validation results, known exceptions, and rollback target where applicable.
7. Development branches must remain isolated until approved through the estate's release process. This charter does not authorize merging to the estate's main branch.

## 17. Acceptance criteria for the Engagement Silo

The silo is not considered operationally mature until it can demonstrate:

- A complete, validated charter-to-schema-to-validator mapping.
- Unique and stable identities for all registered methods, sources, onboarding records, experiments, and results.
- Traceable source provenance and rights status.
- Enforced lifecycle transitions and preserved history.
- Append-only experiment result handling with reproducible references.
- Distinct engagement and learning-outcome measurement.
- Working onboarding and method records for representative audiences.
- Representative experiments in at least classroom and video/online contexts, with results honestly reported as positive, negative, or inconclusive.
- Controlled adaptation records for cross-medium reuse.
- Automated privacy and governance checks, with limitations documented.
- Progressive scale-test results and exception monitoring.
- A verified interface boundary to the estate audit and governance systems.

A passing structural test demonstrates contract integrity only. It does not demonstrate that an engagement method works.

## 18. Initial implementation directives

Upon approval, the Engagement Silo implementation shall:

1. Maintain this charter at the canonical path above.
2. Add a machine-readable charter metadata record and a governance crosswalk to the eight parent disciplines.
3. Map every charter requirement to one or more schemas, validators, tests, or explicit human controls.
4. Record unresolved dependencies rather than inventing estate-wide authority.
5. Expand research acquisition in prioritized batches, with evidence grading.
6. Complete lifecycle, result immutability, audit-linkage, and privacy tests.
7. Exercise representative classroom, online, and video scenarios as soon as meaningful data exists.
8. Report actual test outcomes and remaining gaps; never report planned tests as completed.

## 19. Approval and revision history

| Version | Date | Event | Authority / rationale |
|---|---|---|---|
| 1.0.0 | 2026-12-17 | Initial charter approved for implementation | Project owner approved creation of a subordinate Engagement Silo charter. Parent authority remains AE2-GOV-001 v1.0.0. |

**Approval boundary:** This charter is approved as the Engagement Silo's implementation charter. Its authority remains subordinate to AE2-GOV-001 and all applicable estate-wide controls. Clause-level conformance to the parent charter remains subject to verification against the canonical parent document.

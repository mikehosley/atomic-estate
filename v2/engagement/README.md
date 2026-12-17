# Engagement Knowledge Base — AE2

**Status:** Development; isolated branch  
**Authority:** Engagement silo owns engagement methods and engagement evidence only. It does not own curriculum standards, voice-processing records, or objective learning-outcome judgements.

## Governing charter

The silo is governed by [AE2-ENG-CHARTER-001 v1.0.0](governance/AE2-ENG-CHARTER-001.md), subordinate to AE2-GOV-001. The charter defines scope, authority, evidence rules, lifecycle, measurement, experimentation, security boundaries, and acceptance criteria.

## Operating model

The silo is an evidence-producing system, not a tips library:

1. Acquire a source with provenance and rights status.
2. Extract a candidate method without copying source material beyond permitted use.
3. Assign a permanent method identity and version.
4. Record audience, context, mechanism, implementation and falsifiable hypothesis.
5. Pre-register baseline, measures, sample and observation window.
6. Run a bounded experiment; retain raw aggregate evidence references and immutable result records.
7. Review evidence quality, limitations and failure conditions.
8. Change lifecycle status through an attributable decision; never overwrite prior versions or results.
9. Reuse only through a controlled adaptation record that pins the source method version and records changed conditions.

## Directory contract

- `schemas/`: strict record contracts.
- `methods/`: versioned method records.
- `onboarding/`: audience-entry and orientation records.
- `experiments/`: pre-registered tests and append-only results.
- `registries/`: discoverability indexes; not the source of truth.
- `research/`: source acquisition and evidence assessments.
- `tools/`: deterministic validation.

## Method lifecycle

`proposed → under_evaluation → tested → validated`

Terminal or non-active transitions: `superseded`, `retired`.  
A method can be `tested` without being `validated`. Validation requires replicated or otherwise sufficiently strong evidence, an explicit confidence judgement, context boundaries, and a recorded decision. Supersession and retirement preserve the prior record.

## Measurement model

Keep separate dimensions: initial_attention, sustained_engagement, participation, completion, retention, knowledge_acquisition, retrieval_comprehension, application_transfer. A view, click, impression or watch-time value is an exposure/attention signal, never a learning outcome.

Each experiment identifies its audience segment, delivery context, medium, sample size, period, baseline, comparison design, instruments, missing-data handling and limitations. Where random assignment is impractical, document the quasi-experimental design and confounders. Report denominators, not percentages alone.

## Onboarding

Onboarding is the interface between audience intelligence and engagement. Every onboarding record specifies the intended segment, entry assumptions, objectives, expectations, readiness check, participation barriers, confidence/relevance supports, first meaningful action, success criteria and a feedback loop. Its effectiveness is evaluated as a sequence, not merely a completion click.

## Governance boundary

Engagement records may reference curriculum, voice, objective-outcome, substrate and audit entities by typed opaque IDs. They may not mutate those systems. Student-identifiable data, raw student work, and raw voice/video are prohibited in this public repository. Store only aggregate or pseudonymous metrics and opaque pointers to separately governed evidence stores. Rights status must be cleared before external content is ingested beyond metadata.

## Initial test rule

Small-batch validation begins when representative records exist. Expand only after schema, identity, provenance, lifecycle, privacy and measurement checks pass. A structural pass does not imply pedagogical effectiveness.

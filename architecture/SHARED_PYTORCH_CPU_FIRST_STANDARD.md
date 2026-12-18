# Shared PyTorch Engineering Standard — CPU-First Production Intelligence

**Status:** Adopted engineering standard  
**Effective:** 2026-12-18  
**Applies to:** Atomic Estate Substrate Miner, YouTube Production Studio, and Atomic Estate Curriculum Factories  
**Decision:** PyTorch-first intelligence services; CPU-native execution; GPU-independent deployment.

## 1. Decision

All three production systems use one shared, reusable PyTorch intelligence layer for machine-learning workloads. CPU execution is the supported baseline and must be sufficient for routine development, CI, acquisition, processing, and production. No GPU, CUDA runtime, vendor accelerator, or paid GPU service may be a mandatory dependency.

PyTorch is the common ML framework, not a mandate to implement every operation as a neural network. Deterministic and specialist tools remain preferred where they are simpler, faster, more reliable, or more auditable.

## 2. System responsibilities

| System | PyTorch-assisted workloads | Deterministic / specialist workloads |
|---|---|---|
| Substrate Miner | subject and topic classification; semantic embeddings; document/layout understanding; extraction assistance; duplicate/near-duplicate candidate detection; source triage | crawling, API harvesting, archive handling, OCR execution, parsing, hashing, rights checks, manifests, provenance |
| YouTube Production Studio | source and asset classification; transcript/topic analysis; semantic retrieval; script and storyboard assistance; media-asset matching; production QA triage | downloading where permitted, transcoding, editing/rendering, audio/video muxing, file management, rights clearance, checksums, delivery manifests |
| Curriculum Factories | curriculum/subject classification; mathematical and diagram recognition assistance; concept similarity; atomization suggestions; prerequisite candidate discovery; assessment/item classification | standards ingestion, exact code matching, arithmetic and mathematical correctness checks, DAG validation, schema checks, progression rules, learner-safety gates, publication controls |

## 3. Runtime profile

- The reference profile is CPU-only PyTorch. Install the CPU distribution in production and CI; do not install CUDA packages or require accelerator drivers.
- Keep inference services usable on ordinary developer laptops and modest cloud CPU instances.
- Use inference mode for inference, batch inputs, cap batch size, and expose configurable thread counts.
- Avoid loading duplicate model copies in separate workers where a shared process/service can safely reuse them.
- Use quantization or smaller distilled models when quality tests show acceptable performance and measurable resource savings.
- Make model choice, batch size, thread count, memory ceiling, and timeouts configuration-driven.
- GPU acceleration may be evaluated later as an optional optimization, but it must never change the output contract or become a deployment prerequisite.

## 4. Shared service contract

Each ML capability must be exposed behind a versioned, replaceable interface. Callers submit a typed request and receive:
- the input artifact identifier and content hash;
- task name and schema version;
- model name, model version, weights/source reference, and runtime version;
- structured result, confidence/calibration information where applicable, and warnings;
- processing timestamp, resource/latency metrics, and trace/correlation identifier.

Persist model outputs as evidence or proposals, not as silent changes to canonical records. A model must not invent source provenance, copyright status, curriculum requirements, mathematical truth, atom identity, or learner mastery.

## 5. Governance and fail-closed boundaries

- Preserve source provenance, rights status, SHA-256 integrity, and acquisition coverage independently of model predictions.
- Model confidence is not proof. Low-confidence, out-of-distribution, conflicting, or high-impact results route to review or quarantine.
- Mathematical correctness, learner safety, progression integrity, IP/rights integrity, and publication authorization remain deterministic or human-approved gates; ML cannot waive them.
- No model may create a new Atom identity. Atom-only identity remains authoritative; all relationships use canonical Atom IDs.
- Keep learner PII and learner audio outside public source/acquisition corpora and behind the applicable privacy boundary.
- Log model and ruleset versions so a result can be reproduced or invalidated.

## 6. Testing and CI

- CI must run on CPU without network access to model hubs and without downloading large model weights.
- Unit tests use deterministic fixtures, tiny local test models, or mocked model interfaces.
- Add contract tests for request/response schemas, model metadata, error handling, timeout behavior, and confidence routing.
- Add golden-set evaluation tests for each production capability before promoting a model.
- Benchmark CPU latency and peak memory on representative batches; set budgets per workload rather than one global threshold.
- Test that absence of CUDA and GPU libraries does not break import, startup, tests, or production workflows.
- Pin compatible PyTorch and model dependency versions in each deployable environment; upgrade through reviewed compatibility and quality tests.

## 7. Rollout sequence

1. Establish this document as the shared architectural contract.
2. Implement a small shared CPU inference package/service with task adapters and model registry.
3. Integrate the Substrate Miner first: classification, embeddings, and duplicate-candidate detection.
4. Reuse the same interfaces in YouTube Production Studio for source, transcript, and asset intelligence.
5. Reuse them in Curriculum Factories for classification, recognition assistance, and prerequisite candidates.
6. Add workload-specific golden sets, CPU resource budgets, and audit evidence before enabling automated actions.

## 8. Acceptance criteria

A system conforms when:
- its standard development and production path runs CPU-only;
- no GPU/CUDA dependency is required or installed;
- PyTorch is the shared framework for its ML workloads;
- non-ML operations use fit-for-purpose deterministic tools;
- model outputs are versioned, traceable, confidence-aware, and reviewable;
- canonical rights, provenance, Atom identity, correctness, safety, and publication gates cannot be bypassed by model output;
- CI verifies CPU-only operation without fetching production model weights.

## 9. Scope note

This standard is adopted across all three named systems immediately. Repository-specific implementation must be recorded in each system's own repository. At adoption time, the connected GitHub workspace exposes the Atomic Estate repository; the YouTube Production Studio repository was not discoverable in the connected repository set, so its repository-level integration remains to be committed when that repository is connected or identified.

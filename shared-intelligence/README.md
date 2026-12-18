# Shared Intelligence Runtime

This package is the common CPU-first PyTorch runtime for the Substrate Miner, YouTube Production Studio, and Atomic Estate Curriculum Factories.

## Contract

- CPU is the required and fully supported execution target.
- CUDA/GPU is not required, provisioned, or installed in the standard environment.
- PyTorch is used for ML inference; crawling, parsing, OCR orchestration, hashing, media rendering, schema validation, and graph checks remain specialist/deterministic operations.
- Model outputs are versioned evidence or proposals, never silent edits to canonical source, Atom, curriculum, rights, or learner records.

## Installation

Use the CPU-only PyTorch wheel/index appropriate to the deployment platform, then install this package:

```bash
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch
python -m pip install -e .
```

Do not add CUDA runtime packages to the standard lockfile or container image.

## Runtime

The runtime fixes the device to CPU, configures bounded intra-op threads, exposes an inference context, and provides a small metadata record for reproducibility. Each factory supplies its own task adapters, model weights, evaluation sets, and resource budgets.

## Integration order

1. Substrate Miner: source classification, embeddings, duplicate candidates.
2. YouTube Production Studio: source/transcript/asset intelligence.
3. Curriculum Factories: curriculum classification, recognition assistance, prerequisite candidates.

Each integration must add task-specific golden tests and confidence/review routing before enabling automated actions.

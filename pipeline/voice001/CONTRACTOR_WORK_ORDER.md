# VOICE-001 Contractor Work Order — GPT-SoVITS v2

**This document authorizes quotation and preparation only. It does not authorize paid compute, training, or dataset transfer.**

## Scope
Fine-tune and evaluate the authorized English voice dataset using GPT-SoVITS v2 at upstream commit `6d51ffceafbf240145619af4c92408a6e54b7924`. Validate the actual supplied archive; handoff expectations are 30 source recordings, 170 WAV segments, approximately 17.92 minutes.

## Required sequence
1. Quote labor, GPU model/VRAM, hourly rate, estimated hours, storage, egress, taxes, and maximum total cost.
2. Identify operator(s), storage region, data access path, and deletion process; accept data-handling terms before receiving files.
3. Hash archive and manifest before processing; validate segment count, uniqueness, transcripts, and WAV readability.
4. Supply Python/PyTorch/torchaudio/CUDA/driver/GPU versions, exact package metadata, `pip check`, and `pip freeze`.
5. Run real CUDA tensor matmul and VRAM smoke test at batch 1. Escalate to 2 then 4 only if prior test passes. Stop on OOM or instability.
6. Submit exact training config and cost estimate for approval before training.
7. Retain every checkpoint. Deliver logs, configs, hashes, evaluation, candidate samples, selection rationale, and reproducible inference instructions.
8. Confirm deletion of private data after agreed handoff/retention window.

## Data restrictions
Use data only for VOICE-001. No reuse, publication, model sharing, resale, subcontracting, or onward transfer without written approval. Do not upload audio, transcripts, weights, or credentials to public repositories/model hubs. Identify all upstream code and pretrained-weight licenses and any limits on deliverable assignment. No claim of exclusive ownership may override third-party license terms.

## Stop conditions
Stop on dataset integrity failure, unapproved runtime/config changes, CUDA failure, OOM, unexpected charges, credential exposure, or access by an unapproved party.

## Owner approval required
Named contractor, data terms, training config, and a written USD spend ceiling must all be approved before paid work or training begins. No spend ceiling is set here.

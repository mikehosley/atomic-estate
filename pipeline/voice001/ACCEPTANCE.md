# VOICE-001 Acceptance Gates

- [ ] Private archive and manifest SHA-256 recorded before/after transfer.
- [ ] 170 unique segment IDs and WAV paths validated, or owner-approved variance documented.
- [ ] Every WAV readable/non-empty and mapped to transcript and source recording.
- [ ] Exact upstream commit verified; Python, PyTorch, torchaudio, CUDA, driver, GPU, VRAM recorded.
- [ ] Exact package metadata captured; `pip check` passes; `pip freeze` retained.
- [ ] Real CUDA matrix multiplication passes; batch-1 VRAM smoke test passes before optional 2/4.
- [ ] Owner approves training config and maximum spend before training.
- [ ] All checkpoints retained and SHA-256 hashed; logs include source, data, config, and runtime identifiers.
- [ ] Human listening review confirms American rhotic R, “CONTAINER”, word-final OR/ER, intelligibility/naturalness near 150 wpm, and stable pronunciation.
- [ ] Selected GPT/SoVITS checkpoints, hashes, selection rationale, and reproducible inference instructions delivered.
- [ ] Owner explicitly approves voice before Stage 8 batch production.

Automated scores cannot replace human listening approval. Current repository state is preparation only: no contractor, GPU probe, training run, checkpoint, or voice approval is claimed.

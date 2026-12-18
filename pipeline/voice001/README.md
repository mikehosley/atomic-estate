# VOICE-001 — GPT-SoVITS v2 execution package

Preparation and validation package for a contractor-operated voice fine-tune. This commit does not claim a contractor, GPU runtime, training run, checkpoint, or approved voice exists.

- Upstream: https://github.com/RVC-Boss/GPT-SoVITS
- Pinned revision: `6d51ffceafbf240145619af4c92408a6e54b7924`
- Dataset handoff expectation: 30 recordings, 170 English WAV segments, about 17.92 minutes. Validate the actual private archive; do not assume it is present.
- Keep recordings, transcripts, manifests, checkpoints, and generated audio in private controlled storage. Never commit them here.

Private JSONL manifest: one object per line with `segment_id`, `audio_path`, `transcript`, and `source_recording_id`. Paths are relative to the private dataset root.

Run:
```bash
python pipeline/voice001/validate_dataset.py --root /private/dataset --manifest /private/dataset/segments.jsonl --expected-segments 170
python pipeline/voice001/probe_runtime.py --output /private/evidence/runtime-probe.json
python -m unittest discover -s pipeline/voice001/tests -v
```

CPU success is not GPU readiness. Training is blocked until CUDA tensor matmul and batch-size-1 VRAM smoke tests pass, the training configuration is reviewed, and a written spend ceiling is approved.

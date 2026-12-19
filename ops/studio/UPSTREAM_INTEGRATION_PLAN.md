# Studio upstream integration and adapter acceptance register
Status: acquired candidates, not deployed. Governing blueprint: ops/studio/MASTER_BLUEPRINT.md.
## Build-first selection
1. FFmpeg — decode, transform, mux, export. Use upstream executable, no reimplementation; verify exact build/license and pinned release before redistribution.
2. whisper.cpp — local transcribe adapter; determine supported input/output interface and bounded resource budget; pin revision, validate model rights.
3. WhisperX — alignment adapter candidate; check Python dependency/GPU requirements before selection.
4. Praat — measurable acoustic/prosodic extraction candidate; prefer deterministic CLI integration and verify license.
5. WaveSurfer.js — waveform playback/capture UI candidate; independently verify lossless recording format and preserve original audio bytes.
6. OpenCue — render orchestration candidate for later scale; do not insert a large cluster dependency into the reference cycle unless justified.
7. Descript — optional external editing provider; disconnected until user completes connection. Never a hard requirement.
8. vidIQ — connected external YouTube adapter; account mikehosley@gmail.com reports no linked YouTube channels in provider discovery at integration check. User-driven connection required. Do not mark publishing operable.
9. Google Drive — optional legacy asset store/connector; verify connected state before assuming access.
## Reference integration acceptance path
Voice asset bytes -> private original storage reference -> hash and PCM sample metadata -> lossless roundtrip through voice_packet -> transcription and alignment adapter -> annotated voice injection instruction -> optional cleaned derivative -> deterministic FFmpeg render -> media manifest and QA -> beta publishing package. Publish only after authenticated beta-channel ownership is verified.
## Provider envelope
Request: task_ref, component_id, adapter_version, asset_ref, operation, normalized options, idempotency_key.
Response: status, output_ref, diagnostics, source_version, evidence_ref, license_or_rights, elapsed_ms, retry_class.
No credentials in repository or plaintext logs. Synthetic evidence never equals provider authentication.
## Priority / gate
Work locally and in CI on fixture assets even while provider accounts remain disconnected. Candidate discovery does not equal installation or operability. Verify licenses, upstream release revisions and runnable smoke tests before labeling integrated. Use the canonical routing board and evidence ledger, not a second queue. No new payment, permissions, production release, AssetOS edits or unrelated initiatives.

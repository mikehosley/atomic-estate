# Voice Production Factory — Ingestion, Internalization and Synthesis

**Status:** Implementation contract v1.0 — grounded in the 25 Nov–17 Dec 2026 voice correspondence and the 16 Dec production handover.  
**Control plane:** GitHub is the authoritative registry for schemas, manifests, code, decisions and CI. Raw audio, model weights and learner recordings are not committed to this public repository.

## 1. Two systems, not one

### A. Production voice factory
Purpose: ingest authorized reference recordings, prepare datasets, train/select a voice, synthesize lesson narration, audition outputs and release approved voice assets to video production.

The first internalization path is GPT-SoVITS v2. The 16 Dec handover reports a T4 training run already launched using pinned code, 170 segments and 19.9 transcribed minutes. Its output is not accepted merely because training completes. The handover's grading target is the standing 21-sentence baseline, with 10 word-exact sentences as the prior threshold. The model manifest and grading report must be retrieved and checked before declaring that run complete or passing.

XTTS-v2 is historical/superseded in the project notes; it must not silently become the default. Fish Audio and ElevenLabs were discussed as possible rendering components, not approved production dependencies. Every engine remains replaceable behind a stable job manifest.

### B. Voice analysis benchmark
Purpose: compare ASR, alignment, prosody and analysis methods against a frozen set and teacher-corrected gold records.

The initial November set comprises samples 888–895. Preserve each sample's register. Prepared samples are diction-only and cannot support a judgement of general English command. The three-way teacher record (on_track / at_level / deficient), call-level evidence and marked pause/retrieval spans are the reference. The harness measures systems; it does not grade or certify learners.

**Boundary:** benchmark audio, learner recordings and production voice recordings have distinct privacy boundaries, permissions and storage. They are never pooled into one training corpus by default.

## 2. Production workflow

1. **Register an ingestion batch.** Assign opaque recording IDs. Record filename, media type, duration, sample rate, channels, bit depth when known, SHA-256, capture date, restricted storage reference and authorization evidence.
2. **Verify authorization before processing.** Record the permitted purposes: storage, transcription, segmentation, model training, synthesis and commercial distribution. Human verification is mandatory. Missing or ambiguous permission blocks training and synthesis.
3. **Inspect source audio.** Check clipping, noise, silence, channel integrity, speech presence and sample consistency. Keep the untouched original immutable.
4. **Transcribe and segment.** Transcription is a derived aid, not a substitute for listening to the audio. Preserve source-to-segment lineage and exact time offsets. Do not clean disfluencies in benchmark transcripts.
5. **Prepare the dataset.** Keep source recordings, cleaned copies, segments, transcripts and training manifests as distinct versioned assets. Report segment count, total usable duration, exclusions and reasons.
6. **Train or select a model.** Record engine, pinned version/commit, runtime, hardware, configuration, dataset manifest hash, checkpoint lineage and training result. Never claim a run is active or complete without evidence from the execution environment.
7. **Run the fixed voice QA suite.** Include the 21-sentence baseline, exact/near-exact transcript comparison, full-rhotic-R coverage, pronunciation dictionary checks, intelligibility, clipping/noise, pacing and listening review. Report measured values separately from subjective impressions.
8. **Create synthesis jobs.** Each job binds an immutable script hash, voice profile, engine/version, pronunciation dictionary, pace/accent settings, authorization reference and privacy boundary.
9. **Audition and approve.** A generated file remains a draft until a human listens and records approve/reject/revision_required. The voice owner has the final ear gate for their cloned voice.
10. **Hand off to video production.** Only approved narration assets can be attached to scenes or released into the shared production library. Preserve asset IDs, checksums and script/scene lineage.

## 3. Initial reference profile and pilot target

The 15 Dec voice pilot is a distinct synthesis acceptance test:
- General American / West Coast, fully rhotic R, including word-final -er / -or / -ar.
- Natural conversational delivery to one person; not announcer or sales delivery.
- Target 150 words per minute across the whole script.
- One voice, one clean take, no music or effects.
- The pilot text is 213 words; target duration is approximately 85 seconds.
- The reference recording was explicitly absent from that pilot packet. Do not describe it as reference-conditioned or claim speaker-match validation.

## 4. Privacy and storage rules

- Public GitHub stores schemas, non-sensitive manifests, code, test fixtures and audit records only.
- Raw production voice recordings, derived audio, model weights and private checkpoints remain in restricted storage, addressed only by opaque storage references in GitHub metadata.
- Learner audio is restricted learner data. It cannot enter the production voice factory, voice-cloning training, commercial synthesis or shared voice library.
- Benchmark samples remain in their separately permissioned benchmark store. Only the minimum approved metadata and result records cross into GitHub.
- Never commit credentials, access tokens, private storage URLs, raw transcripts containing personal information, audio, voiceprints or model weights.
- Retention, deletion and backup propagation must be defined for every restricted store before learner capture is activated.

## 5. GitHub record model

Use [voice-workflow.schema.json](voice-workflow.schema.json) for:
- `voice_ingestion_batch`: batch and recording metadata;
- `voice_synthesis_job`: immutable synthesis request and result state;
- `voice_asset`: versioned pointer to source, derived, model or output asset.

Do not create a second knowledge identity. Link curriculum work using existing `atom_ids` on Studio projects/assets; voice IDs are operational asset IDs, not Atom IDs.

## 6. Honest execution states

A UI or manifest must distinguish:
- `engine_not_connected`: job is specified but no executable backend is attached;
- `exported`: job request has been prepared, not run;
- `running`: execution evidence confirms an active process;
- `succeeded`: engine completed and output hash exists;
- `needs_listening_review`: output exists but has not passed human review;
- `approved`: output exists, hash verified, QA recorded and human review accepted.

Never make a button say “Generate” if it only exports a request. Never turn a planned or reported external run into a verified status without inspecting its manifest, logs and output checksum.

## 7. Acceptance criteria for the Studio voice workbench

- Import multiple recordings and create a batch manifest with hashes and technical metadata.
- Reject or quarantine missing authorization and learner audio submitted to production workflows.
- Show originals, derived copies, segments and transcripts as linked but distinct assets.
- Display dataset counts and usable duration from manifest data, not hard-coded values.
- Prepare a synthesis job from a script, selected voice profile and pronunciation settings.
- Clearly show whether the chosen engine is connected, exported-only, running or complete.
- Play back an available output and capture a human listening decision.
- Export GitHub-ready JSON manifests without embedding restricted media.
- Keep benchmark analysis separate from production synthesis and learner recording workflows.

## 8. Source record and unresolved evidence

Grounding correspondence:
- 25 Nov 2026: Voice comparison package, batches A and B, samples 888–895 and exact JSON output contract.
- 29 Nov 2026: VOICE-RESEARCH GEMINI-01, fixed benchmark harness design brief.
- 15 Dec 2026: VOICE PILOT, 213-word / 150-wpm / full-rhotic acceptance target.
- 16 Dec 2026: CRASH HANDOVER, GPT-SoVITS T4 run, 170 segments / 19.9 minutes, pinned commit 6d51ffc, manifest and grade_pass7.py acceptance path, 1,278 production units.
- 17 Dec 2026: Voice Capture and Learner Privacy control audit in this repository.

Still to retrieve/verify before calling the existing training run accepted:
- Actual `model/manifest.json` from the training run.
- Actual `grade_pass7.py` result and its exact 21-sentence comparison.
- The pinned runtime logs/checkpoint identity and dataset manifest hash.
- Whether a real synthesis backend is currently reachable from the Studio.
- Whether the 15 Dec pilot has a returned audio file and a listening grade.

No completion claim is made for any of those items in this specification.

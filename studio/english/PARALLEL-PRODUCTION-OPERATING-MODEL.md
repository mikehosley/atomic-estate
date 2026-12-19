# Parallel English Production Factory

The factory does not wait for a complete volume. It runs rolling batches while the assembly line keeps preparing the next lessons.

## Two operating lanes

### Lane A — lesson assembly line
1. Source intake and Atom/container verification.
2. Objective and prerequisite check.
3. Lesson construction and teacher/learner materials.
4. Narration, scene plan, response moments and answer key.
5. Instructional/editorial review.
6. Rights and asset review.
7. Packet validation.

Output: versioned lesson packets with explicit state. A lesson that fails a gate stays in rework and does not contaminate a cleared batch.

### Lane B — production factory
1. Batch intake from the studio-ready queue.
2. Recording slate and session scheduling.
3. Voice/video capture.
4. Editing and original graphics.
5. Transcript and caption synchronization.
6. Thumbnail Station.
7. Media and instructional QA.
8. Release packaging.

Output: recorded, edited and QA'd media assets with checksums and packet/version provenance.

## Batch release rule

A production-ready set is a bounded group of lesson packets that independently pass all pre-recording gates. It may be a subset of a volume, unit or grade. Do not wait for the remainder of that volume.

A batch is admitted when every packet has stable lesson/Atom identity and exact source references; full script, scene plan and learner response/answer key; signed subject and instructional review; recording scope and media rights clear for the intended session; transcript source and non-video path; passing packet validation; and a batch manifest pinning exact packet versions and source commit.

The batch can start recording as soon as those conditions are met. A volume may therefore have lessons in several different states at once.

## Concurrent state model

| State | Assembly line | Production factory |
|---|---|---|
| SOURCE_INTAKE | Active | — |
| CONTENT_ASSEMBLY | Active | — |
| REVIEW / RIGHTS_REVIEW | Active | — |
| STUDIO_READY | Queue next batch | Intake eligible packets |
| RECORDING | Continue next lessons | Capture current batch |
| EDITING | Continue next lessons | Edit recorded assets |
| MEDIA_QA | Continue next lessons | Validate current batch |
| RELEASE_READY / RELEASED | Continue next lessons | Package and publish |

State belongs to each lesson packet and production asset, not to the whole volume. Never set an entire volume to STUDIO_READY because a subset passed.

## Rolling batch controls

- Batch IDs are immutable; additions create a new batch version or a new batch.
- Each batch manifest pins packet IDs, packet versions, source commit, recording scope and required outputs.
- Do not alter a packet already in recording. Create a new packet version and a change note; pickups are tied to scene IDs.
- Assembly-line corrections to unfinished lessons do not stop the recording factory.
- If a correction affects a lesson already in production, stop only the affected asset/batch for a blocking instructional, safety or rights defect.
- Report queue depth, studio-ready count, in-recording count, edit queue, QA queue, release-ready count and blocked/rework count.
- Keep the next cleared batch ready before the current batch finishes editing.

## First live batch

AE-ENGLISH-STUDIO-BATCH-001 currently contains the WA1ELAP1 internal pilot packet only. It is an initial factory test, not a complete Year 1 volume. Performer consent must be recorded before the session. Commercial publication remains separately gated.

## Throughput principle

Optimize for a continuous stream of small, quality-cleared batches. Do not optimize for a single large finished-volume milestone. The product is assembled progressively while media production runs continuously.

# Permanent K–12 lesson/video shell contract

One actual lesson/video equals one durable GitHub shell at `studio/videos/<video-id>/video.json`. The shell persists from curriculum intake through recording, embedded Thumbnail Station, editing, captions, QA and release.

Every shell pins lesson identity, grade, subject, curriculum/Atom references, source path/hash, version, lifecycle and recording/release state. Station outputs belong inside the shell: `script/`, `storyboard/`, `recording/`, `thumbnail/`, `edit/`, `captions/`, `assets/`, `qa/`, `release/`.

Source-seeded shells start at SOURCE_INTAKE, never STUDIO_READY. Unresolved source/anchor conflicts are BLOCKED. Studio readiness requires complete script, storyboard, learner response/answer key, teacher path, rights scope and sign-offs. Commercial release is separate from internal recording. Never invent lesson identities, titles, objectives, rights or media outputs. Group lesson-scoped occurrences only under their explicit grade+lesson key; do not treat them as Atom identities.

GitHub stores control records, manifests, small text assets and hashes. Approved binary masters live in object storage or Git LFS. No learner PII or credentials in public repo.

Any bounded set of independently cleared lesson shells can enter recording without waiting for a complete grade or volume. Assembly continues while production runs. Empty grade/subject inventories are explicit source gaps, not fictional lesson shells.

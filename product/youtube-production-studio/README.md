# YouTube Production Studio

The YouTube Production Studio is Atomic Estate's controlled production environment for discovering source material, researching topics, scripting, storyboarding, voice production, rendering, quality review and publication.

It is an owned workflow, not a dependency on an external video-generation service. External platforms may be used as replaceable components, but source records, production manifests, review decisions and finished assets remain under Atomic Estate control.

## The creative experience

The Studio is designed as one connected creative floor—not a set of disconnected utilities. Creators move through a continuous journey from brief and discovery to story, script, storyboard, voice, edit, review and publication.

The experience direction is defined in [CREATIVE-EXPERIENCE-DIRECTION-v1.md](CREATIVE-EXPERIENCE-DIRECTION-v1.md). It establishes the product promise, visual identity, home screen, project workspace, connected production stages, collaboration model, intelligent assistance, interaction rules and measurable success criteria.

The intended character is cinematic, editorial, warm and confident: a place to make work, not an administrative dashboard. The preview and creative canvas take priority; operational metadata stays available but secondary.

## Why the studio has a substrate miner

A production studio needs a dependable research and source-acquisition function before it scripts or renders. Searching manually for every lesson is slow, inconsistent and difficult to audit. The **Substrate Miner** is a reusable studio asset that continuously discovers relevant historical and public-domain source candidates, retrieves eligible source text, and packages each batch with provenance and integrity evidence.

The miner is deliberately upstream of production:
- It finds source works and records why they were found.
- It retrieves only material that passes its configured acquisition rule.
- It preserves the original source, edition/catalog identifiers, jurisdiction signal, acquisition timestamp and SHA-256.
- It sends uncertain material to quarantine rather than treating a search result as cleared content.
- It hands production only rights-cleared source assets; it does not itself write scripts, assert curriculum coverage, create Atoms, or publish videos.

This separation prevents a common failure: turning a convenient web search into an undocumented content source and then accidentally reproducing protected material.

## Operating contracts

The [Studio operating contracts](contracts/README.md) define project, production-asset and append-only workflow-event records. They preserve Atom-only identity, component-level rights, learner-data boundaries and attributable approvals. A dedicated GitHub Actions workflow validates these contracts.

## Studio assets

- [Substrate Miner](assets/substrate-miner/README.md) — source discovery, public-domain candidate acquisition, quarantine, provenance and batch manifests.
- [Creative Experience Direction](CREATIVE-EXPERIENCE-DIRECTION-v1.md) — cohesive studio identity and end-to-end creator experience.

The studio's acquisition assets are replaceable adapters. Their output contract is stable so future catalog sources can be added without changing downstream scripting, voice, rendering or publication stages.

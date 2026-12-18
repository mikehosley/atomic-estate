# YouTube Production Studio — Operating Contracts

These contracts turn the creative experience into a durable operating system. They are independent of any particular frontend, database or model provider.

## Contracts

| Contract | Purpose |
|---|---|
| [Studio project](studio-project.schema.json) | Project identity, stage rail, roles, Atom references and learner-data boundary |
| [Production asset](production-asset.schema.json) | Asset versions, provenance, component-level rights and review state |
| [Workflow event](workflow-event.schema.json) | Attributable append-only history and per-project hash chaining |

## Non-negotiable boundaries

1. **Atom-only knowledge identity.** atom_ids always reference existing Atomic Estate Atom IDs. A Studio project, asset, event, lesson or video does not mint a parallel knowledge identity.
2. **Assets are versioned.** Corrections create a new asset version and preserve the superseded record. Do not silently overwrite a cleared or published artifact.
3. **Rights are component-specific.** Underlying work, digitization, transcription, translation, editorial material, illustrations, recordings and embedded third-party material can have different rights. A project or asset is not production-cleared because a catalogue record says “open”.
4. **Human clearance is explicit.** cleared_for_production requires rights.status=cleared and a recorded human reviewer with an authorized review role. This is a schema-level minimum, not a substitute for jurisdiction-specific legal review.
5. **Learner data stays separate.** A project containing learner data must declare restricted_learner_boundary. Raw learner recordings and identifying data do not belong in shared production assets or canonical Atoms.
6. **Workflow history is append-only.** Corrections are new events. event_sha256 is computed from canonical JSON with that field omitted; previous_event_sha256 links the prior event in the same project stream. Hashes provide tamper evidence, not authorization.
7. **Automation proposes; accountable people decide.** Agents and models may draft, classify and flag. They cannot independently clear rights, approve learner-safety decisions, change canonical Atoms or publish.

## Accretive operating model

Every production should add reusable value to the estate rather than end as a one-off output:

- A new project records its objective and relevant Atom references.
- Research creates source leads and reusable evidence records, not merely temporary browser history.
- Approved scripts, storyboards, voice takes, renders and captions become versioned assets with provenance.
- Every meaningful handoff, review and decision becomes a workflow event.
- Reusable assets are linked to multiple projects instead of copied into disconnected silos.
- Discovery leads discovered during acquisition are retained and ranked for future searches.
- Outcome and audience evidence is linked back to the relevant project and Atom IDs without being mistaken for mastery evidence.

## Implementation sequence

1. Validate these schemas and fixtures in CI.
2. Add a storage adapter that writes project, asset and event records without binding the product to a vendor.
3. Build the Studio shell and role-specific workspaces against these contracts.
4. Connect Substrate Miner outputs to the asset and discovery-lead contracts.
5. Add deterministic quality gates and approval workflows before enabling production publication.

The current branch contains contracts and creative experience direction. It does **not** yet contain a running Studio frontend or production database adapter.

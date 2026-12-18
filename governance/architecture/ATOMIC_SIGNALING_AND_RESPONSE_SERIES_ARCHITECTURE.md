# Atomic Signaling and Response-Series Control Architecture

Version: 0.1.0  
Date: 2026-12-18  
Status: PROPOSED CONTROL STANDARD — reconciliation branch only

## Decision

Signaling is a first-class control layer across Atomic Taxonomy. It is attached to every governed message snippet and can also address packets, assets, learner sessions, production batches, and other typed objects. Origination declares intention. Execution signaling coordinates the response.

The signal is not the work itself and does not confer permission. It is a typed, traceable request or event that a receiving controller must authenticate, authorize, validate, route, and audit.

## Two planes

### 1. Origination plane

The originating event declares:
- who or what originated it;
- the exact subject (message, snippet, asset, packet, learner session, production batch, etc.);
- intention verb and purpose;
- requested outcome and constraints;
- destination or routing hints;
- relevant context and source references;
- schedule/deadline and correlation/idempotency identifiers.

Examples include a learner utterance requesting help, a script revision requesting voice regeneration, a video asset entering a scheduled edit cycle, or an archive arriving for controlled ingestion.

Intention is part of the addressing envelope. The origin and declared intention determine which approved response-series definitions are eligible for consideration. They do not authorize execution.

### 2. Execution plane

The receiving controller emits append-only execution signals for:
accepted, rejected, routed, scheduled, ready, started, progress, succeeded, failed, branched, retried, escalated, quarantined, cancelled, completed, and expired.

Receipt is not acceptance. Acceptance is not authorization to publish. Completion is not release. Each transition is independently evidenced.

## Response-series model

A response series is a versioned, approved workflow definition. An instance is correlated to its originating signal and subject. It may:
- route to one or more processors;
- wait for a schedule or prerequisite;
- run independent steps concurrently within declared limits;
- branch on typed, validated conditions;
- retry only declared transient failures, with bounded attempts and backoff;
- escalate to a human or higher-authority process;
- quarantine unsafe, rights-blocked, malformed, or untrusted inputs;
- cancel or expire under explicit policy.

Every step has an input contract, processor contract, success/failure transitions, and optional schedule, retry, branch and human-approval controls. The orchestrator may execute only approved processor contracts and capabilities.

## Snippet-level signaling

Every message snippet carries a signaling declaration, even when the declaration is passive and requests no action. This prevents snippets from being inert fragments on a shelf: each has an explicit origin, intention state, routing disposition, and response-series relationship.

Snippet signals can be:
- **observe** — preserve and classify; no execution requested;
- **route** — deliver to a named approved destination;
- **respond** — initiate a response series;
- **schedule** — queue for a defined production or processing window;
- **hold** — retain pending missing evidence or a prerequisite;
- **escalate** — request human review;
- **suppress** — do not route or execute under current policy.

The snippet's signaling declaration is metadata, not executable code. A controller interprets it under policy. A passive signal is valid and does not imply that every snippet must trigger a workflow.

## Addressing and routing

The routing key is derived from typed subject, intention, destination, context, service class, and eligible response-series definitions. Routing must not depend solely on filenames, folder paths, free-text heuristics, or untyped identifiers.

A learner voice example:
1. Receive a private audio asset and verify consent, access classification, integrity and retention.
2. Segment the recording into utterance snippets with precise media locators.
3. Each snippet carries its own origination signal and learner-session context.
4. Classify the intention (answer, clarification, help request, pronunciation practice, off-task, safety concern).
5. Resolve to an approved response-series definition for the relevant instructional Atom or lesson.
6. Emit execution signals as it routes, schedules, responds, escalates or completes.
7. Keep learner identity and raw audio inside the learner-PII boundary; expose only authorized references and derived signals downstream.

A production media example:
1. A script Atom revision emits a voice-production intention.
2. The controller resolves the lesson, script version, speaker/voice rights and production window.
3. It schedules only eligible snippets/assets into the next production batch.
4. A failed clip can be retried independently without rerendering the whole lesson.
5. Every rendition links to its source snippet, script revision, generation request and QA/release evidence.

## Required invariants

1. Every message snippet has a signaling declaration.
2. Every signal has a stable ID, typed origin and subject, timestamp, correlation ID and idempotency key.
3. Origination and execution signals are distinct planes and typed separately.
4. Every response-series instance links to its initiating signal and subject.
5. A signal never grants authority; authorization is resolved from capability and policy references.
6. Duplicate delivery cannot cause duplicate side effects; processors enforce idempotency.
7. Retries are bounded and restricted to declared retryable failures.
8. Causation and correlation are preserved across branches and child workflows.
9. Rights, privacy, integrity and safety gates fail closed.
10. Audit events are append-only; corrections are new events, not history rewrites.
11. Passive observe/hold/suppress states are valid; no signal implies automatic execution.
12. No public repository stores private learner audio, credentials, or sensitive identity data.

## Implementation boundary

This commit adds schemas and contracts only. It does not claim that a live event bus, scheduler, router, media segmenter, learner-voice classifier, workflow orchestrator, or production renderer is deployed. Those components must be built and validated against these contracts before production cutover.

## Schemas

- `governance/schemas/signal.schema.json`
- `governance/schemas/response-series.schema.json`
- `governance/schemas/snippet.schema.json`

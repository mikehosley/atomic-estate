# Voice Capture and Learner Privacy — Control Audit

**Date:** 2026-12-17  
**Status:** Risk identified; no learner data accessed  
**Scope:** Atom design references and future voice/coaching architecture.

## Finding

The current Atom file `atoms/years-11-12/sentence-components/atom--years-11-12--sentence-components--separable--s14.md` describes a voice-capture assessment design in which assessed readings are recorded, stored against a student ID, scored and filed in a spoken-word record and Voice Intake Register. It also distinguishes practice recordings from assessed recordings.

This is a design description in a curriculum Atom, not evidence that a secure operational system exists. It nevertheless creates a direct privacy and security requirement before this capability is activated.

## Required separation

The Atom may describe the pedagogical task and its scoring criteria. It must not contain:
- student names or direct identifiers;
- raw audio or video;
- voiceprints, biometric embeddings or identity-matching templates;
- access tokens, storage locations exposing private recordings, or credentials;
- individual learner assessment results.

The actual learner-specific record must live in a separately permissioned system with opaque references and independently governed retention.

## Required event fields (design contract)

A future voice/coaching event should contain only:
- opaque event ID;
- opaque learner token, if permitted and necessary;
- existing canonical Atom ID(s);
- lesson/assessment occurrence reference;
- consent/rights authorization reference and policy version;
- capture purpose and recording category;
- rubric/profile version references;
- score/feedback fields justified by the rubric;
- evidence reference to a separately permissioned vault object;
- created-at, retention-until and deletion state;
- actor/access audit reference.

Raw audio is held only in a separate restricted vault, with access logging, encryption, retention limits and deletion workflow. A learner's voice is potentially identifying biometric information; do not use it for identity verification or biometric inference under this architecture.

## Measurement separation

Voice coaching and objective learning outcomes are separate tracks:
- voice track: pronunciation/fluency/coaching rubric results;
- objective track: task performance, comprehension, writing, language knowledge and mastery evidence.

They may be associated through shared Atom IDs and assessment occurrence references, but must not be collapsed into a single score. Delivery acknowledgement and recording completion do not establish mastery.

## Required gates before activation

1. Confirm legal basis, consent/guardian requirements where applicable, purpose limitation and rights for every cohort and jurisdiction.
2. Define retention/deletion schedule and evidence-vault ownership.
3. Define role-based access, encryption, audit logging and incident response.
4. Prohibit use for speaker identification, emotion inference, accent ranking or unrelated profiling.
5. Validate that only opaque evidence references and rubric results can flow into the learning estate.
6. Test deletion propagation across vault, backups, derived features and agent caches.
7. Keep all student data out of public GitHub repository artifacts.

## Disposition

The S14 pedagogical Atom is not rewritten by this audit. Its operational capture references are treated as a gated design, not an authorization to collect or store learner recordings. Any implementation must satisfy this control audit before production use.

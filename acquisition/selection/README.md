# USAS-001 Source Selection Engine

The engine decides what to acquire and in what form before intake. It applies across all academic subjects and languages.

## Decision order

1. Rights gate first. Unknown, conflicting, or unsupported rights are quarantined. Restricted-reference material is metadata-only. Quality scores cannot override either decision.
2. Compare alternate scans and editions of the same work. Prefer the best legally redistributable edition, not merely the easiest scan to download.
3. Score source quality: rights clarity and redistribution 30%; completeness 15%; authority and edition quality 15%; TOC/index/searchability 15%; annotations 10%; OCR 8%; provenance/catalogue quality 4%; preservation quality 3%.
4. Choose the acquisition target: complete collections first; then annotated editions and indexed volumes; then complete volumes. TOCs/indexes are discovery aids, not substitutes for content. Individual atoms and isolated pages are last-resort targets.
5. Record why the selected candidate beats material alternatives. Human rights review remains mandatory.

## Input shape

Each candidate contains candidate_id, work_id, target_type, rights, scores, selection_rationale, and alternatives_considered. Each score is 0–5. Rights require status, evidence URI, jurisdiction, and exact-edition verification.

Run:
    python acquisition/tools/source_candidate_ranker.py candidate-set.json
    python -m unittest discover -s acquisition/tests -v

The output is a ranked decision record. It is not a rights approval, source manifest, or permission to publish.

## Subject taxonomy

subject-taxonomy.json provides extensible subject and domain codes. Source language is a separate attribute and never an acquisition exclusion.

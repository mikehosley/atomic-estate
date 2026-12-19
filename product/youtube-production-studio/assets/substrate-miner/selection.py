"""Cross-domain, rights-first source selection for Substrate Miner candidates."""
from __future__ import annotations

CLEAR_RIGHTS = {
    "CC0_EXPLICIT",
    "PUBLIC_DOMAIN_CONFIRMED",
    "OPEN_LICENSE_COMMERCIAL_USE_ALLOWED",
    "RIGHTS_STATEMENT_COMMERCIAL_USE_ALLOWED_SUBJECT_TO_TERMS",
}
BLOCKING_TERMS = (
    "NONCOMMERCIAL", "NO_DERIVATIVES", "CONSENT_REQUIRED",
    "PERMISSION_REQUIRED", "RIGHTS_UNKNOWN", "UNCLEAR", "NOT_CLEARED",
    "DISCOVERY_ONLY", "HOLD", "REVIEW_REQUIRED", "CANDIDATE",
)
WEIGHTS = {
    "rights_evidence_confidence": 25,
    "completeness_and_coverage": 20,
    "source_fidelity_and_quality": 15,
    "scholarly_or_domain_authority": 10,
    "metadata_and_structure": 10,
    "processing_and_indexability": 10,
    "acquisition_reliability": 5,
    "cross_domain_reuse_value": 5,
}


def evaluate_candidate(record: dict) -> dict:
    """Apply hard rights gates before any weighted ranking.

    Discovery records are deliberately held unless the exact candidate carries
    an explicit commercial-use clearance status. This function does not make
    legal determinations; it enforces evidence-based workflow states.
    """
    rights_status = str(record.get("rights_status") or "").upper()
    reuse_status = str(record.get("reuse_status") or "").upper()
    commercial_status = str(record.get("commercial_use_status") or "").upper()
    evidence_url = record.get("rights_evidence_url") or record.get("license_url")
    # Rights labels describe evidence; only an explicit use-specific clearance
    # field can open the commercial production gate.
    explicit_clearance = commercial_status in CLEAR_RIGHTS
    blocking = any(term in " ".join((rights_status, reuse_status, commercial_status)) for term in BLOCKING_TERMS)
    provenance_present = bool(record.get("source_url") or record.get("catalog_url") or record.get("rights_evidence_url"))
    if not explicit_clearance or blocking:
        decision = "HOLD_FOR_RIGHTS_REVIEW"
        reason = "No explicit, candidate-specific commercial-use clearance is recorded; a rights label or discovery signal alone is insufficient."
    elif not provenance_present or not evidence_url:
        decision = "HOLD_FOR_PROVENANCE_REVIEW"
        reason = "Exact source provenance and a rights-evidence URL are required before ranking."
    else:
        decision = "ELIGIBLE_FOR_WEIGHTED_COMPARISON"
        reason = "Explicit candidate-specific commercial-use status and minimum provenance fields are present; human verification remains required."

    # Evidence-based 0–5 scores. Missing evidence remains unknown, never a 5.
    evidence = {
        "rights_evidence_confidence": 5 if explicit_clearance and evidence_url else None,
        "completeness_and_coverage": 5 if record.get("page_count") or record.get("image_count") or record.get("folio_count") else None,
        "source_fidelity_and_quality": 5 if record.get("resolution") or record.get("quality_evidence") else None,
        "scholarly_or_domain_authority": 5 if record.get("holding_institution") or record.get("creator") or record.get("authors") else None,
        "metadata_and_structure": 5 if record.get("metadata_formats") or record.get("iiif_manifest_url") or record.get("catalog_url") else None,
        "processing_and_indexability": 5 if record.get("file_format") or record.get("content_type") or record.get("metadata_formats") else None,
        "acquisition_reliability": 5 if record.get("acquisition_test_status") == "PASS" else None,
        "cross_domain_reuse_value": 5 if record.get("subjects") or record.get("domain") else None,
    }
    known_weight = sum(WEIGHTS[name] for name, score in evidence.items() if score is not None)
    weighted_points = sum(WEIGHTS[name] * score / 5 for name, score in evidence.items() if score is not None)
    return {
        "decision": decision,
        "reason": reason,
        "hard_gates": {
            "commercial_use_explicit": explicit_clearance,
            "no_known_blocking_condition": not blocking,
            "provenance_present": provenance_present,
            "rights_evidence_url_present": bool(evidence_url),
        },
        "weighted_score": round(weighted_points, 2) if decision == "ELIGIBLE_FOR_WEIGHTED_COMPARISON" else None,
        "known_weight_percent": known_weight,
        "score_confidence": "PARTIAL" if known_weight < 100 else "COMPLETE",
        "dimension_scores_0_to_5": evidence,
        "weights": WEIGHTS,
        "policy": "AE-STUDIO-SOURCE-SELECTION-001",
    }

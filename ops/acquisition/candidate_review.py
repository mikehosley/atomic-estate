"""Separate discovery from verified reuse approval."""
def review(candidate, evidence):
    required=("commit","license_text","dependency_review","notices")
    missing=[key for key in required if not evidence.get(key)]
    return {"repository":candidate["repository"],"status":"review_ready" if not missing and candidate.get("status")=="candidate" else "review_required","missing":missing,"installation_authorized":False}

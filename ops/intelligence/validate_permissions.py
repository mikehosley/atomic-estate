#!/usr/bin/env python3
"""Cross-check intelligence roles against the AT-MSG-001 worker permission registry."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ROOT / "ops/intelligence/ROLES.json"
WORKERS = ROOT / "ops/message-routing/workers.json"
EXPECTED = {"strategic_analyst", "technical_engineer", "research_analyst",
            "quality_auditor", "operations_controller", "financial_analyst"}

def validate(roles_doc, workers_doc):
    errors = []
    roles = roles_doc.get("roles", [])
    by_role = {r.get("role_id"): r for r in roles}
    if set(by_role) != EXPECTED or len(roles) != len(EXPECTED):
        errors.append("role registry must contain each of the six unique role IDs exactly once")
    workers = {w.get("worker_id"): w for w in workers_doc.get("workers", [])}
    principals = {p.get("principal_id"): p for p in workers_doc.get("principals", [])}
    if set(principals) != {"at-ai-worker-01", "mike-hosley"}:
        errors.append("principal registry must contain shared AI and human operator exactly")
    if set(principals.get("at-ai-worker-01", {}).get("allowed_roles", [])) != EXPECTED:
        errors.append("shared AI principal must bind to all six roles")
    if principals.get("mike-hosley", {}).get("allowed_roles") != ["human_operator"]:
        errors.append("human principal must be reserved to human_operator")
    for worker in workers_doc.get("workers", []):
        expected_principal = "mike-hosley" if worker.get("worker_id") == "operator" else "at-ai-worker-01"
        if worker.get("principal_id") != expected_principal:
            errors.append("worker principal_id binding is invalid: " + str(worker.get("worker_id")))
    for role in roles:
        worker = workers.get(role.get("worker_id"))
        if role.get("principal_id") != "at-ai-worker-01":
            errors.append("Layer 1 roles must bind to at-ai-worker-01")
        if not worker or not worker.get("enabled"):
            errors.append(f"{role.get('role_id')}: worker_id must resolve to an enabled worker")
        elif worker.get("kind") != "AI":
            errors.append(f"{role.get('role_id')}: reasoning role must resolve to an AI worker")
        if role.get("queue_write") is not False:
            errors.append(f"{role.get('role_id')}: role cannot write queue directly")
    auditor = by_role.get("quality_auditor", {})
    if auditor.get("review_only") is not True:
        errors.append("quality_auditor must be review_only")
    if auditor.get("queue_write") is not False:
        errors.append("quality_auditor must not write queue")
    review = roles_doc.get("mandatory_review", {})
    if review.get("reviewer_role") != "quality_auditor" or review.get("required_evidence") is not True:
        errors.append("mandatory review must require evidence from quality_auditor")
    if set(review.get("roles", [])) != EXPECTED - {"quality_auditor"}:
        errors.append("all non-auditor roles must be subject to auditor review")
    if roles_doc.get("human_operator", {}).get("principal_id") != "mike-hosley":
        errors.append("human_operator role must bind to mike-hosley")
    if roles_doc.get("isolation", {}).get("assetos") != "PRESERVE_DO_NOT_RETIRE" or roles_doc.get("isolation", {}).get("excluded") is not True:
        errors.append("AssetOS must remain explicitly excluded")
    if set(roles_doc.get("human_only_approval", [])) != set(workers_doc.get("human_only_actions", [])):
        errors.append("human-only approval floor must match AT-MSG-001 worker registry")
    return errors

def validate_review_record(record):
    """A review must name distinct author/reviewer roles and cite durable evidence."""
    errors = []
    author = record.get("author_role")
    reviewer = record.get("reviewer_role")
    if not author or not reviewer or author == reviewer:
        errors.append("review author and reviewer roles must be present and distinct")
    if reviewer != "quality_auditor":
        errors.append("consequential review must be performed by quality_auditor")
    if not record.get("evidence_refs"):
        errors.append("review requires at least one durable evidence reference")
    if record.get("verdict") not in {"PASS", "FAIL", "CHALLENGE"}:
        errors.append("review verdict must be PASS, FAIL, or CHALLENGE")
    return errors

def main():
    roles = json.loads(ROLES.read_text(encoding="utf-8"))
    workers = json.loads(WORKERS.read_text(encoding="utf-8"))
    errors = validate(roles, workers)
    if errors:
        raise SystemExit("\n".join("ERROR: " + e for e in errors))
    print(f"Permission contract passed: {len(roles['roles'])} roles; {len(workers['workers'])} worker principals; AssetOS excluded.")

if __name__ == "__main__":
    main()

"""Fail-closed validation for operational packets and worker authorization."""
from __future__ import annotations
import json
import math
import re
from datetime import datetime
from pathlib import PurePosixPath
from typing import Any

REPOSITORY = "mikehosley/atomic-estate"
_PACKET_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]*")
_PATH_SEGMENT = re.compile(r"[A-Za-z0-9._@+-]+")
_TIMESTAMP = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})")
REQUIRED_PACKET_FIELDS = {"packet_id", "kind", "task_ref", "created_at", "created_by", "objective", "acceptance_criteria"}
ALLOWED_PACKET_FIELDS = REQUIRED_PACKET_FIELDS | {"worker_id", "budget_ceiling_usd", "business_objective", "evidence_refs", "metadata"}
REQUIRED_WORKER_FIELDS = {"worker_id", "kind", "enabled", "business_functions", "allowed_transitions", "may_approve", "may_execute_human_only_actions"}

class PacketValidationError(ValueError):
    """Raised when a packet or worker registry violates the contract."""

def _fail(message: str) -> None:
    raise PacketValidationError(message)

def _is_string(value: Any, *, nonempty: bool = True) -> bool:
    return isinstance(value, str) and (bool(value.strip()) or not nonempty)

def validate_task_ref(task_ref: Any) -> None:
    if not isinstance(task_ref, dict) or set(task_ref) != {"repository", "path"}:
        _fail("task_ref must contain exactly repository and path")
    if task_ref["repository"] != REPOSITORY:
        _fail("task_ref.repository must identify the current repository")
    path = task_ref["path"]
    if not _is_string(path) or len(path) > 512 or path.startswith("/") or "\\" in path or "//" in path:
        _fail("task_ref.path is not a valid repository-relative path")
    parts = path.split("/")
    if any(part in {"", ".", ".."} or not _PATH_SEGMENT.fullmatch(part) for part in parts):
        _fail("task_ref.path contains an invalid path segment")
    if PurePosixPath(path).is_absolute():
        _fail("task_ref.path must be relative")

def validate_workers(workers_doc: Any) -> dict[str, dict[str, Any]]:
    """Validate the entire workers registry; unknown fields and duplicate IDs fail closed."""
    if not isinstance(workers_doc, dict):
        _fail("workers registry must be an object")
    if set(workers_doc) != {"schema_version", "registry_id", "default_deny", "human_only_actions", "workers", "notes"}:
        _fail("workers registry has missing or unknown top-level fields")
    if workers_doc["schema_version"] != "1.0.0" or not _is_string(workers_doc["registry_id"]):
        _fail("workers registry identity/version is invalid")
    if workers_doc["default_deny"] is not True:
        _fail("workers registry must be default-deny")
    if not isinstance(workers_doc["human_only_actions"], list) or not all(_is_string(x) for x in workers_doc["human_only_actions"]):
        _fail("human_only_actions must be a string array")
    if not isinstance(workers_doc["notes"], list) or not all(_is_string(x) for x in workers_doc["notes"]):
        _fail("notes must be a string array")
    if not isinstance(workers_doc["workers"], list) or not workers_doc["workers"]:
        _fail("workers must be a non-empty array")
    result: dict[str, dict[str, Any]] = {}
    for worker in workers_doc["workers"]:
        if not isinstance(worker, dict) or set(worker) != REQUIRED_WORKER_FIELDS:
            _fail("each worker must contain exactly the required worker fields")
        wid = worker["worker_id"]
        if not _is_string(wid) or wid in result:
            _fail("worker_id must be unique and non-empty")
        if worker["kind"] not in {"HUMAN", "AI", "SERVICE"}:
            _fail(f"worker {wid}: unsupported kind")
        if type(worker["enabled"]) is not bool or type(worker["may_approve"]) is not bool or type(worker["may_execute_human_only_actions"]) is not bool:
            _fail(f"worker {wid}: authorization flags must be booleans")
        for field in ("business_functions", "allowed_transitions"):
            value = worker[field]
            if not isinstance(value, list) or not all(_is_string(x) for x in value) or len(value) != len(set(value)):
                _fail(f"worker {wid}: {field} must be a unique string array")
        if worker["kind"] != "HUMAN" and (worker["may_approve"] or worker["may_execute_human_only_actions"]):
            _fail(f"worker {wid}: non-HUMAN worker cannot approve or execute human-only actions")
        result[wid] = worker
    if not any(w["kind"] == "HUMAN" and w["enabled"] and w["may_approve"] for w in result.values()):
        _fail("workers registry requires an enabled HUMAN approver")
    return result

def validate_packet(packet: Any, workers_doc: Any) -> dict[str, Any]:
    workers = validate_workers(workers_doc)
    if not isinstance(packet, dict):
        _fail("packet must be an object")
    keys = set(packet)
    if not REQUIRED_PACKET_FIELDS <= keys or not keys <= ALLOWED_PACKET_FIELDS:
        _fail("packet has missing or unknown fields")
    if not _is_string(packet["packet_id"]) or len(packet["packet_id"]) > 128 or not _PACKET_ID.fullmatch(packet["packet_id"]):
        _fail("packet_id is invalid")
    if packet["kind"] != "HUMAN":
        _fail("packet kind must be HUMAN")
    validate_task_ref(packet["task_ref"])
    stamp = packet["created_at"]
    if not _is_string(stamp) or not _TIMESTAMP.fullmatch(stamp):
        _fail("created_at must be an ISO-8601 timestamp with timezone")
    try:
        datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    except ValueError:
        _fail("created_at is not a valid timestamp")
    for field in ("created_by", "objective"):
        if not _is_string(packet[field]):
            _fail(f"{field} must be a non-empty string")
    criteria = packet["acceptance_criteria"]
    if not isinstance(criteria, list) or not criteria or not all(_is_string(x) for x in criteria):
        _fail("acceptance_criteria must be a non-empty array of non-empty strings")
    if "worker_id" in packet:
        worker = workers.get(packet["worker_id"])
        if worker is None or not worker["enabled"]:
            _fail("worker_id must reference an enabled registered worker")
        if worker["kind"] != "HUMAN":
            _fail("only a HUMAN worker may own this packet")
    if "budget_ceiling_usd" in packet and (type(packet["budget_ceiling_usd"]) not in (int, float) or not math.isfinite(packet["budget_ceiling_usd"]) or packet["budget_ceiling_usd"] < 0):
        _fail("budget_ceiling_usd must be a non-negative number")
    if "business_objective" in packet and not _is_string(packet["business_objective"]):
        _fail("business_objective must be non-empty")
    if "evidence_refs" in packet and (not isinstance(packet["evidence_refs"], list) or not all(_is_string(x) for x in packet["evidence_refs"])):
        _fail("evidence_refs must be a string array")
    if "metadata" in packet and not isinstance(packet["metadata"], dict):
        _fail("metadata must be an object")
    return packet

def load_json(path: str) -> Any:
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)

def validate_packet_file(packet_path: str, workers_path: str) -> dict[str, Any]:
    return validate_packet(load_json(packet_path), load_json(workers_path))


def validate_execution_promotion(item: Any) -> dict[str, Any]:
    """Fail closed: execution authorization requires all four business controls."""
    if not isinstance(item, dict):
        _fail("execution promotion must be an object")
    required = {"assigned_owner", "budget_ceiling_usd", "business_objective", "acceptance_criteria"}
    missing = required - set(item)
    if missing:
        _fail("execution promotion missing required fields: " + ", ".join(sorted(missing)))
    if not _is_string(item["assigned_owner"]):
        _fail("assigned_owner must be a non-empty string")
    budget = item["budget_ceiling_usd"]
    if type(budget) not in (int, float) or not math.isfinite(budget) or budget < 0:
        _fail("budget_ceiling_usd must be a non-negative number")
    if not _is_string(item["business_objective"]):
        _fail("business_objective must be a non-empty string")
    criteria = item["acceptance_criteria"]
    if not isinstance(criteria, list) or not criteria or not all(_is_string(x) for x in criteria):
        _fail("acceptance_criteria must be a non-empty array of non-empty strings")
    return item

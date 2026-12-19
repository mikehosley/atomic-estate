"""Read-only studio tool discovery and fail-closed invocation preflight."""
import json
from pathlib import Path

REGISTRY = Path(__file__).with_name("capabilities.json")

def discover():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    return [{"silo": s["id"], "status": s["status"], "tools": s["tools"]}
            for s in data["silos"]]

def evaluate_candidate(tool):
    """Admit unfamiliar tools to evaluation, never grant execution authority."""
    if not isinstance(tool, str) or not tool.strip():
        return {"status": "rejected", "reason": "Tool name required."}
    registered = any(t["name"] == tool for s in discover() for t in s["tools"])
    return {"status": "evaluation_eligible", "tool": tool,
            "registered": registered, "execution_authorized": False,
            "criteria": ["verified_utility", "reliability", "latency",
                         "cost", "integration_friction", "license"]}

def preflight(request):
    if not isinstance(request, dict):
        return {"status": "rejected", "reason": "Submit a JSON object."}
    for key in ("canonical_task_id", "idempotency_key", "tool"):
        if not isinstance(request.get(key), str) or not request[key].strip():
            return {"status": "rejected", "reason": "Missing or invalid " + key}
    # Caller-provided identity and scope are not authentication.
    return {"status": "blocked",
            "reason": "Authenticated actor adapter and execution binding required.",
            "task_id": request["canonical_task_id"],
            "evaluation": evaluate_candidate(request["tool"])}

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 1:
        print(json.dumps(discover(), indent=2))
    else:
        try:
            result = preflight(json.loads(sys.stdin.read()))
        except ValueError:
            result = {"status": "rejected", "reason": "Invalid JSON."}
        print(json.dumps(result))
        sys.exit(2)

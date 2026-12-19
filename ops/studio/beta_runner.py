"""Isolated Studio dogfood runner. No external calls or real actor claims."""
import json
import sys
from gateway import discover

def run(request):
    if not isinstance(request, dict) or request.get("mode") != "synthetic":
        return {"status": "rejected", "reason": "synthetic mode required"}
    task = request.get("canonical_task_id")
    if not isinstance(task, str) or not task.strip():
        return {"status": "rejected", "reason": "task ID required"}
    tools = {"studio.discover": discover, "studio.echo": lambda: request.get("payload")}
    tool = request.get("tool")
    if not isinstance(tool, str) or tool not in tools:
        return {"status": "rejected", "reason": "unknown synthetic tool"}
    try:
        return {"status": "completed", "mode": "synthetic", "actor": "mock",
                "task_id": task, "tool": tool, "output": tools[tool]()}
    except Exception as exc:
        return {"status": "failed", "mode": "synthetic", "reason": type(exc).__name__}

if __name__ == "__main__":
    try:
        result = run(json.load(sys.stdin))
    except ValueError:
        result = {"status": "rejected", "reason": "invalid JSON"}
    print(json.dumps(result))
    sys.exit(0 if result["status"] == "completed" else 2)

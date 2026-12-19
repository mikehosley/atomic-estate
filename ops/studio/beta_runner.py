"""Isolated Studio dogfood runner. No external calls or real actor claims."""
import json
import sys
from gateway import discover
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'acquisition'))
from github_adapter import discover as acquire

def run(request):
    if not isinstance(request, dict) or request.get("mode") != "synthetic":
        return {"status": "rejected", "reason": "synthetic mode required"}
    task = request.get("canonical_task_id")
    if not isinstance(task, str) or not task.strip():
        return {"status": "rejected", "reason": "task ID required"}
    tools = {"studio.discover": discover, "studio.echo": lambda: request.get("payload")}
    def acquisition():
        query = request.get("payload")
        if not isinstance(query, str) or not query.strip():
            raise ValueError("query required")
        return acquire(query, limit=5)
    tools["acquisition.github.discover"] = acquisition
    tool = request.get("tool")
    if not isinstance(tool, str) or tool not in tools:
        return {"status": "rejected", "reason": "unknown synthetic tool"}
    if tool == "acquisition.github.discover" and request.get("allow_public_read") is not True:
        return {"status": "rejected", "reason": "public read opt-in required"}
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

"""Portable bounded execution primitive; canonical routing remains external."""
import subprocess
import sys
import time
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMMANDS = {
    "studio.tests": [sys.executable, "-m", "unittest", "discover", "-s", "ops/studio", "-p", "test_*.py"],
    "studio.smoke": [sys.executable, "-m", "ops.studio.beta_smoke"],
    "acquisition.tests": [sys.executable, "-m", "unittest", "discover", "-s", "ops/acquisition", "-p", "test_*.py"],
}

def capabilities():
    return {"python": sys.version.split()[0], "ffmpeg": bool(shutil.which("ffmpeg")),
            "ffprobe": bool(shutil.which("ffprobe")), "actions_required": False}

def execute(operation, *, timeout=120):
    if operation not in COMMANDS:
        raise ValueError("operation not allowlisted")
    if type(timeout) is not int or not 1 <= timeout <= 600:
        raise ValueError("invalid timeout")
    start = time.monotonic()
    try:
        result = subprocess.run(COMMANDS[operation], cwd=ROOT, capture_output=True,
                                text=True, timeout=timeout)
        return {"operation": operation, "exit_code": result.returncode,
                "stdout": result.stdout, "stderr": result.stderr,
                "duration_seconds": time.monotonic()-start,
                "status": "completed" if result.returncode == 0 else "failed"}
    except subprocess.TimeoutExpired:
        return {"operation": operation, "status": "timeout",
                "duration_seconds": time.monotonic()-start}

if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser()
    parser.add_argument("operation", choices=["capabilities", *COMMANDS])
    args = parser.parse_args()
    result = capabilities() if args.operation == "capabilities" else execute(args.operation)
    print(json.dumps(result))
    raise SystemExit(0 if args.operation == "capabilities" or result["status"] == "completed" else 1)

"""Public-only procurement sweep; no installation or credentials."""
import json
from github_adapter import discover

REQUIREMENTS = {
    "bulletin": "workflow orchestration task queue language:Python",
    "voice_capture": "audio recorder PCM WAV",
    "voice_analysis": "speech alignment audio pitch",
    "media_production": "video rendering automation",
}

def sweep(search=discover):
    result = {}
    for lane, query in REQUIREMENTS.items():
        try:
            result[lane] = {"status":"discovered","candidates":search(query,5)}
        except Exception as exc:
            result[lane] = {"status":"failed","error":type(exc).__name__}
    return {"requirements":result,"installation_authorized":False}

if __name__ == "__main__":
    report = sweep()
    print(json.dumps(report,indent=2))
    raise SystemExit(0 if all(x["status"]=="discovered" and x["candidates"] for x in report["requirements"].values()) else 2)

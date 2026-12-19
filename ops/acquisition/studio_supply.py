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
            candidates = search(query,5)
            result[lane] = {"status":"discovered" if candidates else "empty","candidates":candidates}
        except Exception as exc:
            result[lane] = {"status":"failed","error":type(exc).__name__}
    return {"requirements":result,"installation_authorized":False,
            "ready_lanes":[lane for lane, record in result.items() if record["status"]=="discovered"],
            "repair_lanes":[lane for lane, record in result.items() if record["status"]!="discovered"]}

if __name__ == "__main__":
    report = sweep()
    print(json.dumps(report,indent=2))
    raise SystemExit(0 if all(x["status"]=="discovered" and x["candidates"] for x in report["requirements"].values()) else 2)

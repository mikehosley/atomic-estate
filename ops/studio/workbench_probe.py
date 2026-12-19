"""Read-only bench readiness probe using the canonical capability registry."""
import json
from pathlib import Path
from gateway import discover

def probe(root):
    root=Path(root)
    results=[]
    for bench in discover():
        tools=[]
        for tool in bench["tools"]:
            adapter=(root/tool["adapter"]).is_file()
            evidence=(root/tool["evidence"]).is_file()
            tools.append({"name":tool["name"],"adapter_present":adapter,
                          "test_source_present":evidence,
                          "scope":tool["authorization_scope"]})
        results.append({"bench":bench["silo"],"tools":tools,
                        "gaps":(["no_registered_tools"] if not tools else [])+
                        ["authenticated_live_binding_not_certified"],
                        "live_ready":False})
    return results

if __name__=="__main__":
    print(json.dumps(probe(Path(__file__).resolve().parents[2]),indent=2))

"""GitHub source adapter: emit candidate records, never install code."""
import json
import urllib.request
import urllib.parse
from pathlib import Path

def discover(query, limit=5):
    policy = json.loads(Path(__file__).with_name("license_policy.json").read_text())
    params = urllib.parse.urlencode({"q": query + " archived:false", "sort": "stars", "per_page": max(1,min(10,int(limit)))})
    request = urllib.request.Request("https://api.github.com/search/repositories?" + params,
        headers={"Accept":"application/vnd.github+json","User-Agent":"Atomic-Taxonomy-Acquisition"})
    with urllib.request.urlopen(request, timeout=15) as response:
        data = json.load(response)
    return [{"source":"github","repository":item["full_name"],"url":item["html_url"],
             "license":(item.get("license") or {}).get("spdx_id"),
             "status":"candidate" if (item.get("license") or {}).get("spdx_id") in policy["eligible_for_review"] else "manual_review",
             "stars":item["stargazers_count"],"provenance_status":"unverified"}
            for item in data["items"]]

if __name__ == "__main__":
    import sys
    print(json.dumps(discover(sys.argv[1]),indent=2))

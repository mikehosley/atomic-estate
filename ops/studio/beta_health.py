"""Report registry/runner alignment without asserting live authentication."""
from gateway import discover
EXPECTED={"studio.discover","studio.echo","acquisition.github.discover"}
def health():
    registered={t["name"] for s in discover() for t in s["tools"]}
    return {"missing":sorted(EXPECTED-registered),"registered":sorted(registered),"live_authenticated":False}

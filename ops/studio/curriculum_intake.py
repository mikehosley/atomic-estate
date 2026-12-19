"""Source-neutral intake for authorized, explicitly identified curriculum extracts."""
import hashlib
from atomic_contract import validate

def intake(authority, version, locator, rights, source_text, kind):
    if authority not in {"SCSA","Cambridge"} or kind not in {"requirement","objective"}:
        raise ValueError("unsupported curriculum source or kind")
    for value in (version,locator,rights,source_text):
        if not isinstance(value,str) or not value.strip():
            raise ValueError("complete source evidence required")
    digest=hashlib.sha256(source_text.encode("utf-8")).hexdigest()
    identity=hashlib.sha256(repr((authority,version,locator,kind,digest)).encode("utf-8")).hexdigest()
    return validate({"id":"curriculum-"+identity,"kind":kind,
        "purpose":"Decompose source requirement without changing meaning",
        "acceptance":"Review decomposition against identified source",
        "recovery":"Reconcile against original source version",
        "provenance":"sha256:"+digest,"risk":"moderate",
        "inputs":[locator],"outputs":["decomposition:"+identity],"dependencies":[],
        "source":{"authority":authority,"version":version,"locator":locator,"rights":rights}})

"""Validate the shared enterprise atom interface; not a replacement for domain manifests."""
KINDS={"requirement","objective","teachable","learnable","assessment","construction","verification","coordination","recovery","reporting","measurement","compound"}
RISKS={"low","moderate","high"}
def validate(atom):
    if not isinstance(atom,dict):
        raise ValueError("atom must be an object")
    for key in ("id","purpose","acceptance","recovery","provenance"):
        if not isinstance(atom.get(key),str) or not atom[key].strip():
            raise ValueError("missing "+key)
    if atom.get("kind") not in KINDS or atom.get("risk") not in RISKS:
        raise ValueError("invalid kind or risk")
    for key in ("inputs","outputs","dependencies"):
        values=atom.get(key)
        if not isinstance(values,list) or any(not isinstance(v,str) or not v.strip() for v in values):
            raise ValueError("invalid "+key)
        if len(set(values))!=len(values):
            raise ValueError("duplicate "+key)
    if not atom["outputs"] or atom["id"] in atom["dependencies"]:
        raise ValueError("missing output or self dependency")
    if atom["kind"] in {"requirement","objective","teachable","learnable"}:
        source=atom.get("source")
        if not isinstance(source,dict) or any(not isinstance(source.get(k),str) or not source[k].strip() for k in ("authority","version","locator","rights")):
            raise ValueError("curriculum source provenance required")
    return atom

def verification_policy(atom):
    validate(atom)
    return {"low":"audit_only","moderate":"asynchronous_targeted","high":"before_activation"}[atom["risk"]]

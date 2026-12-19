"""Compose reviewable scripts without inventing source material."""
def draft(atoms):
    if not atoms:
        raise ValueError("source atoms required")
    segments=[]
    seen=set()
    for atom in atoms:
        key=atom["existing_atom_id"]
        if not key or key in seen or not atom["statement"].strip() or not atom["source_ref"]:
            raise ValueError("unique traceable source required")
        seen.add(key)
        segments.append({"atom_id":key,"narration":atom["statement"],
                         "source_ref":atom["source_ref"]})
    return {"segments":segments,"status":"editorial_review_required",
            "release_authorized":False}

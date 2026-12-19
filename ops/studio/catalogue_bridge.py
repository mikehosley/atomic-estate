"""Read existing catalogue records as decomposition inputs, without rewriting them."""
import hashlib
import json

def decomposition_inputs(records, catalogue_path, revision):
    if not catalogue_path or not revision:
        raise ValueError("catalogue provenance required")
    seen=set()
    for record in records:
        key=record["id"]
        if not isinstance(key,str) or not key or key in seen:
            raise ValueError("invalid or duplicate catalogue identity")
        seen.add(key)
        statement=record["statement"]
        if not isinstance(statement,str) or not statement.strip():
            raise ValueError("missing source statement")
        yield {"existing_atom_id":key,"statement":statement,
               "source_ref":catalogue_path+"#"+key,"revision":revision,
               "record_sha256":hashlib.sha256(json.dumps(record,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),
               "level":record.get("level"),"separation":record.get("separation"),
               "curriculum_codes":record.get("master_schema_conformance",{}).get("curriculum_codes_carried"),
               "bibliography":record.get("bibliography"),
               "dependency_notes":record.get("load_bearing"),
               "status":"decomposition_review_required"}

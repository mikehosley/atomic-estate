#!/usr/bin/env python3
"""Full-population schema, ASB-PACKET-1, hash, identity and graph audit."""
import hashlib,json,re,sys
from collections import Counter,defaultdict
from pathlib import Path
from jsonschema import Draft202012Validator,FormatChecker,ValidationError
ROOT=Path(__file__).resolve().parents[2]
ATOM_ROOT=ROOT/"canonical/atoms/cambridge_k6"
SCHEMA_PATH=ROOT/"canonical/schemas/atomic_skills_bank_entry.schema.json"
def canonical_hash(record):
    payload={k:v for k,v in record.items() if k!="packet_header"}
    raw=json.dumps(payload,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()
def main():
    schema=json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator=Draft202012Validator(schema,format_checker=FormatChecker())
    paths=sorted(ATOM_ROOT.rglob("*.json"))
    records=[];errors=[];counts=Counter();by_id=defaultdict(list);sequence=defaultdict(list)
    for p in paths:
        rel=p.relative_to(ROOT).as_posix()
        try: obj=json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append({"path":rel,"error":"json_parse_error","detail":str(e)});continue
        if not isinstance(obj,dict):
            errors.append({"path":rel,"error":"record_not_object"});continue
        atom_id=obj.get("atom_id")
        if not atom_id:
            errors.append({"path":rel,"error":"missing_atom_id"});continue
        by_id[str(atom_id)].append(rel)
        if p.stem!=str(atom_id): errors.append({"path":rel,"error":"filename_atom_id_mismatch","atom_id":atom_id})
        for err in validator.iter_errors(obj):
            errors.append({"path":rel,"error":"schema_validation_error","json_path":list(err.absolute_path),"detail":err.message})
        h=obj.get("packet_header")
        if not isinstance(h,dict) or h.get("format")!="ASB-PACKET-1":
            errors.append({"path":rel,"error":"packet_header_missing_or_wrong_format"});continue
        counts["packet_headers_present"]+=1
        required_top=("verification","rests_on","sequence","priority_class","priority_basis","review_by")
        for k in required_top:
            if k not in h: errors.append({"path":rel,"error":"packet_header_field_missing","field":k})
        v=h.get("verification",{})
        for k in ("substrate_ref","substrate_ref_field","substance_sha256","substance_definition","verified_on","verified_by"):
            if k not in v: errors.append({"path":rel,"error":"verification_field_missing","field":k})
        if v.get("substance_sha256") and v["substance_sha256"]!=canonical_hash(obj):
            errors.append({"path":rel,"error":"substance_hash_mismatch","expected":canonical_hash(obj),"actual":v.get("substance_sha256")})
        else: counts["substance_hashes_verified"]+=1
        if v.get("substrate_ref_field"):
            current=obj
            try:
                for part in str(v["substrate_ref_field"]).split("."): current=current[part]
                if not current: raise KeyError("empty substrate field")
            except Exception:
                errors.append({"path":rel,"error":"substrate_ref_field_unresolved","field":v.get("substrate_ref_field")})
        r=h.get("rests_on",{})
        for k in ("prerequisite_atom_ids","necessity","doctrine"):
            if k not in r: errors.append({"path":rel,"error":"rests_on_field_missing","field":k})
        q=h.get("sequence",{})
        for k in ("family","ordinal","advancement_atom_id","remedial_atom_id","reinforcement_atom_id"):
            if k not in q: errors.append({"path":rel,"error":"sequence_field_missing","field":k})
        if isinstance(q,dict) and q.get("family") is not None and q.get("ordinal") is not None:
            sequence[(str(q.get("stage")),str(q["family"]),str(q["ordinal"]))].append(str(atom_id))
        if h.get("review_by") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}",str(h["review_by"])):
            errors.append({"path":rel,"error":"review_by_invalid_date"})
        records.append(obj)
    ids=set(by_id)
    for atom_id,files in by_id.items():
        if len(files)>1: errors.append({"error":"duplicate_atom_id","atom_id":atom_id,"files":files})
    for obj in records:
        atom_id=str(obj["atom_id"]);h=obj.get("packet_header",{})
        r=h.get("rests_on",{}) if isinstance(h,dict) else {}
        for ref in r.get("prerequisite_atom_ids",[]) if isinstance(r,dict) else []:
            if str(ref) not in ids: errors.append({"atom_id":atom_id,"error":"prerequisite_reference_unresolved","reference":ref})
        q=h.get("sequence",{}) if isinstance(h,dict) else {}
        for field in ("advancement_atom_id","remedial_atom_id","reinforcement_atom_id"):
            ref=q.get(field) if isinstance(q,dict) else None
            if ref and str(ref) not in ids: errors.append({"atom_id":atom_id,"error":"routing_reference_unresolved","field":field,"reference":ref})
    collisions={str(k):v for k,v in sequence.items() if len(v)>1}
    for key,ids0 in collisions.items(): errors.append({"error":"sequence_ordinal_collision","key":key,"atom_ids":ids0})
    print(json.dumps({"status":"PASS" if not errors else "FAIL","files_scanned":len(paths),
      "records_parsed":len(records),"unique_atom_ids":len(ids),"counts":dict(counts),
      "sequence_slots":len(sequence),"sequence_collision_count":len(collisions),
      "error_count":len(errors),"errors":errors[:250]},ensure_ascii=False,indent=2))
    return 1 if errors else 0
if __name__=="__main__": sys.exit(main())

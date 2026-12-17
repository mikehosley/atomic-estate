#!/usr/bin/env python3
"""Build a deterministic, evidence-carrying relationship graph over the existing estate."""
import hashlib, json, re, sys
from collections import Counter
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[2]
ATOM_REG=ROOT/"index/atom-address-registry-2026-12-17.json"
OCC_REG=ROOT/"index/senior-lesson-occurrence-registry-2026-12-17.json"
SPINE=ROOT/"canonical/spine/wa-load-bearing-spine-skeleton-2026-12-05.json"
CAMBRIDGE=ROOT/"canonical/crosswalk/cambridge-0058-framework-base-2026-12-15.json"
A11=ROOT/"canonical/crosswalk/a11-ts1-crosswalk-2026-12-15.json"
SCHEMA=ROOT/"canonical/schemas/substrate-relationship-graph.schema.json"
OUTPUT=ROOT/"index/substrate-relationship-graph-2026-12-17.json"

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def frontmatter(path):
    raw=path.read_text(encoding="utf-8")
    m=re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)",raw,re.S)
    if not m: return {}
    x=yaml.safe_load(m.group(1))
    return x if isinstance(x,dict) else {}

def digest(x):
    raw=json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
    return hashlib.sha256(raw).hexdigest()[:16]

def main():
    required=[ATOM_REG,OCC_REG,SPINE,CAMBRIDGE,A11,SCHEMA]
    for p in required:
        if not p.is_file(): raise ValueError(f"missing input: {p.relative_to(ROOT)}")
    atoms,occs=load(ATOM_REG),load(OCC_REG)
    spine,cam, a11=load(SPINE),load(CAMBRIDGE),load(A11)
    schema=load(SCHEMA); Draft202012Validator.check_schema(schema)
    validator=Draft202012Validator(schema)
    if atoms.get("errors") or occs.get("errors"):
        raise ValueError("source registry has errors; graph build stopped")

    atom_rows={str(x["atom_id"]):x for x in atoms["records"]}
    atom_ids=set(atom_rows)
    spine_rows={str(x["code"]):x for x in spine if x.get("code")}
    cam_rows={str(x["code"]):x for x in cam.get("objectives",[]) if x.get("code")}
    nodes=[]; edges=[]; node_keys=set(); edge_keys=set(); source_paths=set()
    rel_counts=Counter(); state_counts=Counter()

    def node(kind,nid,attrs=None,path=None):
        key=(kind,str(nid))
        if key in node_keys: return
        node_keys.add(key)
        item={"node_type":kind,"node_id":str(nid),"attributes":attrs or {}}
        if path:
            item["source_path"]=path; source_paths.add(path)
        nodes.append(item)

    def edge(src,rel,dst,state,evidence,attrs=None,unresolved=None):
        refs=sorted(set(str(x) for x in evidence if x))
        if not refs: raise ValueError(f"edge lacks evidence: {rel}")
        for ref in refs:
            if not (ROOT/ref).is_file(): raise ValueError(f"missing evidence file: {ref}")
            source_paths.add(ref)
        body={"from":src,"relation_type":rel,"to":dst,"state":state,"evidence_refs":refs}
        if attrs: body["attributes"]=attrs
        if unresolved is not None: body["unresolved_target_ref"]=str(unresolved)
        eid="EDGE-"+digest(body)
        if eid in edge_keys: return
        edge_keys.add(eid); edges.append({"edge_id":eid,**body})
        rel_counts[rel]+=1; state_counts[state]+=1

    # Canonical Atom identity comes only from the authoritative Atom registry.
    for aid,row in atom_rows.items():
        path=row["source_path"]
        node("ATOM",aid,{"record_profile":row.get("record_profile"),
             "identity_state":row.get("identity_state","CANONICAL"),
             "family":row.get("family"),"target_lexical_unit":row.get("target_lexical_unit")},path)
        edge({"node_type":"ATOM","node_id":aid},"DERIVED_FROM_SOURCE",
             {"node_type":"SOURCE_DOCUMENT","node_id":path},"VERIFIED",[path])

    # Occurrence, lesson-instance and anchor relationships remain separate dimensions.
    lesson_seen=set()
    for row in occs["records"]:
        oid=str(row["occurrence_key"]); path=row["source_path"]
        if oid in lesson_seen: raise ValueError(f"duplicate occurrence key: {oid}")
        lesson_seen.add(oid)
        sem=row.get("semester")
        semtag=f"S{sem}" if sem in (1,2) else "SEM-UNSPECIFIED"
        lesson=f'{row["grade"]}:{semtag}:{row["lesson"]}'
        node("LESSON_OCCURRENCE",oid,{"grade":row.get("grade"),"semester":sem,
             "lesson":row.get("lesson"),"kind":row.get("kind"),
             "disposition":row.get("disposition"),"anchor_type":row.get("anchor_type"),
             "anchor_resolution":row.get("anchor_resolution")},path)
        node("LESSON_INSTANCE",lesson,{"grade":row["grade"],"semester":sem,"lesson":row["lesson"]})
        src={"node_type":"LESSON_OCCURRENCE","node_id":oid}
        edge(src,"OCCURS_IN_LESSON",{"node_type":"LESSON_INSTANCE","node_id":lesson},
             "VERIFIED",[path],{"placement_basis":"source-native lesson address"})
        edge(src,"DERIVED_FROM_SOURCE",{"node_type":"SOURCE_DOCUMENT","node_id":path},"VERIFIED",[path])
        atype,aid=row.get("anchor_type"),row.get("anchor_id")
        if row.get("anchor_resolution")=="RESOLVED" and atype=="code":
            if aid not in spine_rows: raise ValueError(f"resolved SCSA anchor absent: {oid} -> {aid}")
            edge(src,"ALIGNED_TO_SCSA",{"node_type":"FRAMEWORK_STANDARD","node_id":f"SCSA-WA:{aid}"},
                 "VERIFIED",[path,"canonical/spine/wa-load-bearing-spine-skeleton-2026-12-05.json"])
        elif row.get("anchor_resolution")=="RESOLVED" and atype=="atom":
            if aid not in atom_ids: raise ValueError(f"resolved Atom anchor absent: {oid} -> {aid}")
            edge(src,"ANCHORED_TO_ATOM",{"node_type":"ATOM","node_id":aid},"VERIFIED",[path])
        elif row.get("anchor_resolution")=="OPEN_EXCEPTION" and atype=="none":
            edge(src,"ANCHOR_NOT_DECLARED",None,"VERIFIED",[path],
                 {"anchor_type":"none","meaning":"source explicitly records no anchor"})
        elif row.get("anchor_resolution")=="OPEN_EXCEPTION":
            edge(src,"HAS_UNRESOLVED_ANCHOR",None,"OPEN",[path],
                 {"anchor_type":atype,"grade":row.get("grade"),"lesson":row.get("lesson")},
                 aid or f"{atype}:not-supplied")
        else:
            raise ValueError(f"unknown anchor state: {oid}")

    # Framework descriptors are nodes, never Atom identities.
    spine_path="canonical/spine/wa-load-bearing-spine-skeleton-2026-12-05.json"
    for code,row in spine_rows.items():
        node("FRAMEWORK_STANDARD",f"SCSA-WA:{code}",{"framework":"SCSA Western Australia",
             "version":"2026-12-05","code":code,"year":row.get("year"),
             "strand":row.get("strand"),"sub_strand":row.get("sub_strand"),
             "descriptor":row.get("sentence")},spine_path)
    cam_path="canonical/crosswalk/cambridge-0058-framework-base-2026-12-15.json"
    for code,row in cam_rows.items():
        node("FRAMEWORK_STANDARD",f"CAMBRIDGE-0058:{code}",{"framework":cam.get("metadata",{}).get("framework"),
             "code":code,"stage":row.get("stage"),"descriptor":row.get("text"),
             "asterisk_in_framework":row.get("asterisk_in_framework")},cam_path)

    # Cambridge K-6 direct objective links from canonical structured Atom records.
    for aid,row in atom_rows.items():
        if row.get("record_profile")!="structured_lexical_json": continue
        obj=load(ROOT/row["source_path"])
        mapping=obj.get("cambridge_k6_mapping",{})
        code=mapping.get("objective_code") if isinstance(mapping,dict) else None
        if not code: continue
        if code not in cam_rows: raise ValueError(f"Atom {aid} references unknown Cambridge objective {code}")
        edge({"node_type":"ATOM","node_id":aid},"ALIGNED_TO_CAMBRIDGE_VERIFIED",
             {"node_type":"FRAMEWORK_STANDARD","node_id":f"CAMBRIDGE-0058:{code}"},
             "VERIFIED",[row["source_path"],cam_path],
             {"stage":mapping.get("stage"),"basis":"canonical cambridge_k6_mapping.objective_code"})

    # A11 retains the distinction between verified, partial and nearest-only relationships.
    a11_path="canonical/crosswalk/a11-ts1-crosswalk-2026-12-15.json"
    for row in a11.get("atom_records",[]):
        aid=str(row.get("atom_id","")); path=row.get("file")
        if not aid or not path or not (ROOT/path).is_file():
            raise ValueError(f"invalid A11 crosswalk row: {aid}")
        if aid not in atom_ids:
            edge({"node_type":"SOURCE_DOCUMENT","node_id":a11_path},"UNRESOLVED_REFERENCE",
                 None,"OPEN",[a11_path,path],{"reference_kind":"crosswalk_atom_id"},aid)
            continue
        state=str(row.get("carry_state",""))
        rel={"CARRIED_VERIFIED":"ALIGNED_TO_CAMBRIDGE_VERIFIED",
             "CARRIED_PARTIAL":"ALIGNED_TO_CAMBRIDGE_PARTIAL"}.get(state)
        for code in row.get("cambridge_objectives",[]) or []:
            if code not in cam_rows: raise ValueError(f"A11 references unknown Cambridge objective: {code}")
            if rel:
                edge({"node_type":"ATOM","node_id":aid},rel,
                     {"node_type":"FRAMEWORK_STANDARD","node_id":f"CAMBRIDGE-0058:{code}"},
                     "VERIFIED",[a11_path,path],{"carry_state":state,"gap_elements":row.get("gap_elements",[])})
        for code in row.get("nearest_objectives",[]) or []:
            if code not in cam_rows: raise ValueError(f"A11 nearest reference unknown: {code}")
            edge({"node_type":"ATOM","node_id":aid},"NEAREST_CAMBRIDGE_ONLY",
                 {"node_type":"FRAMEWORK_STANDARD","node_id":f"CAMBRIDGE-0058:{code}"},
                 "VERIFIED",[a11_path,path],{"carry_state":state,"explicitly_not_coverage":True})

    # ASB-PACKET-1 prerequisites and explicit downstream routes.
    for aid,row in atom_rows.items():
        path=row["source_path"]; file=ROOT/path
        obj=load(file) if file.suffix==".json" else frontmatter(file)
        header=obj.get("packet_header",{}) if isinstance(obj,dict) else {}
        if not isinstance(header,dict): continue
        rests=header.get("rests_on",{})
        prereqs=rests.get("prerequisite_atom_ids",[]) if isinstance(rests,dict) else []
        for target in prereqs if isinstance(prereqs,list) else []:
            target=str(target)
            if target in atom_ids:
                edge({"node_type":"ATOM","node_id":aid},"DEPENDS_ON",
                     {"node_type":"ATOM","node_id":target},"VERIFIED",[path],
                     {"declared_by":"ASB-PACKET-1 rests_on.prerequisite_atom_ids"})
            else:
                edge({"node_type":"ATOM","node_id":aid},"UNRESOLVED_REFERENCE",None,"OPEN",[path],
                     {"relationship":"DEPENDS_ON","declared_by":"ASB-PACKET-1"},target)
        seq=header.get("sequence",{})
        for field,rel in (("remedial_atom_id","ROUTES_REMEDIAL"),
                          ("reinforcement_atom_id","ROUTES_REINFORCEMENT"),
                          ("advancement_atom_id","ROUTES_ADVANCEMENT")):
            target=seq.get(field) if isinstance(seq,dict) else None
            if not target: continue
            target=str(target)
            if target in atom_ids:
                edge({"node_type":"ATOM","node_id":aid},rel,{"node_type":"ATOM","node_id":target},
                     "VERIFIED",[path],{"declared_by":f"ASB-PACKET-1 sequence.{field}"})
            else:
                edge({"node_type":"ATOM","node_id":aid},"UNRESOLVED_REFERENCE",None,"OPEN",[path],
                     {"relationship":rel,"declared_by":f"ASB-PACKET-1 sequence.{field}"},target)

    # Materialize source nodes after all evidence paths have been collected.
    for path in sorted(source_paths):
        if not (ROOT/path).is_file(): raise ValueError(f"source file missing: {path}")
        node("SOURCE_DOCUMENT",path,{"repository_path":path})
    graph={"schema_version":"AE2-SUBSTRATE-GRAPH-1",
           "generated_from":[str(p.relative_to(ROOT)) for p in required],
           "counts":{"nodes":len(nodes),"edges":len(edges),
                     "edges_by_type":dict(sorted(rel_counts.items())),
                     "edges_by_state":dict(sorted(state_counts.items()))},
           "nodes":sorted(nodes,key=lambda x:(x["node_type"],x["node_id"])),
           "edges":sorted(edges,key=lambda x:x["edge_id"])}
    validator.validate(graph)
    node_set={(x["node_type"],x["node_id"]) for x in nodes}
    for e in edges:
        if (e["from"]["node_type"],e["from"]["node_id"]) not in node_set:
            raise ValueError(f"missing edge source: {e['edge_id']}")
        if e["to"] is not None and (e["to"]["node_type"],e["to"]["node_id"]) not in node_set:
            raise ValueError(f"missing edge target: {e['edge_id']}")
        if e["to"] is None:
            if e["relation_type"]=="ANCHOR_NOT_DECLARED":
                if e["state"]!="VERIFIED" or e.get("unresolved_target_ref"):
                    raise ValueError(f"invalid explicit no-anchor state: {e['edge_id']}")
            elif e["state"]!="OPEN" or not e.get("unresolved_target_ref"):
                raise ValueError(f"uncontrolled dangling edge: {e['edge_id']}")
    OUTPUT.write_text(json.dumps(graph,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":"PASS_WITH_EXPLICIT_OPEN_RELATIONSHIPS" if state_counts["OPEN"] else "PASS",
         "nodes":len(nodes),"edges":len(edges),
         "nodes_by_type":dict(sorted(Counter(x["node_type"] for x in nodes).items())),
         "edges_by_type":dict(sorted(rel_counts.items())),
         "edges_by_state":dict(sorted(state_counts.items())),
         "open_relationships_preserved":state_counts["OPEN"],
         "output":str(OUTPUT.relative_to(ROOT))},indent=2))
    return 0

if __name__=="__main__":
    try: sys.exit(main())
    except Exception as exc:
        print(json.dumps({"status":"FAIL","error":str(exc)},indent=2));sys.exit(1)

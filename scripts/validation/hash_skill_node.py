#!/usr/bin/env python3
"""Generate the canonical SHA-256 content_hash for one Atomic Skill Node YAML file."""
import argparse
from pathlib import Path
import yaml
from validate_skill_nodes import canonical_hash

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("node_file",type=Path)
    args=parser.parse_args()
    node=yaml.safe_load(args.node_file.read_text(encoding="utf-8"))
    if not isinstance(node,dict):
        parser.error("node document must be a YAML mapping")
    node["content_hash"]=canonical_hash(node)
    args.node_file.write_text(yaml.safe_dump(node,allow_unicode=True,sort_keys=False),encoding="utf-8")
    print(f"{args.node_file}: {node['content_hash']}")
if __name__=="__main__":
    main()

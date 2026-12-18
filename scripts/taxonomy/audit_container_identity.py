#!/usr/bin/env python3
"""Report-only audit of legacy container identity, provenance, and hash scope."""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / 'containers/manifest.json'
ATOM_REGISTRY = ROOT / 'index/atom-address-registry-2026-12-17.json'

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def split_frontmatter(raw: bytes):
    text = raw.decode('utf-8')
    match = re.match(r'\A---\r?\n(.*?)\r?\n---\r?\n', text, re.S)
    if not match:
        raise ValueError('missing_or_unparseable_frontmatter')
    meta = yaml.safe_load(match.group(1))
    if not isinstance(meta, dict):
        raise ValueError('frontmatter_not_mapping')
    body_start = match.end()
    body = text[body_start:]
    # The legacy manifest's documented body scope removes exactly one leading newline.
    if body.startswith('\r\n'):
        body = body[2:]
    elif body.startswith('\n'):
        body = body[1:]
    return meta, text[:body_start].encode('utf-8'), body.encode('utf-8')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json-out', type=Path)
    args = parser.parse_args()
    manifest = json.loads(MANIFEST.read_text(encoding='utf-8'))
    atom_registry = json.loads(ATOM_REGISTRY.read_text(encoding='utf-8'))
    atom_ids = {str(row.get('atom_id')) for row in atom_registry.get('records', []) if row.get('atom_id')}
    rows, errors = [], []
    manifest_id_paths = defaultdict(list)
    cross_type = []
    for item in manifest.get('files', []):
        current_id = str(item.get('id') or '')
        legacy_id = str(item.get('legacy_id') or current_id)
        path_text = str(item.get('path') or '')
        manifest_id_paths[legacy_id].append(path_text)
        path = ROOT / path_text
        row = {
            'container_id': current_id or None,
            'legacy_container_id': legacy_id or None,
            'manifest_path': path_text,
            'kind': item.get('kind'),
            'source_doc_id': item.get('source_doc_id'),
            'source_container_id': item.get('source_container_id'),
            'manifest_body_sha256': item.get('body_sha256'),
            'file_exists': path.is_file(),
        }
        if not path.is_file():
            errors.append({'path': path_text, 'error': 'manifest_file_missing'})
            rows.append(row)
            continue
        raw = path.read_bytes()
        row['whole_file_sha256'] = sha256(raw)
        try:
            meta, header_bytes, body_bytes = split_frontmatter(raw)
            row['frontmatter_id'] = str(meta.get('id')) if meta.get('id') is not None else None
            row['frontmatter_legacy_id'] = str(meta.get('legacy_id')) if meta.get('legacy_id') is not None else None
            row['frontmatter_source_container_id'] = meta.get('source_container_id')
            row['frontmatter_source_doc_id'] = meta.get('source_doc_id')
            row['body_sha256_actual'] = sha256(body_bytes)
            method = str(item.get('measurement_method') or '')
            local_source_scope = ('local file of record' in method.lower()) or ('no google docs source' in method.lower())
            row['legacy_hash_scope'] = 'LOCAL_FILE_BODY' if local_source_scope else ('EXTERNAL_SOURCE_DOCUMENT_BODY' if item.get('source_doc_id') else 'UNRESOLVED_SOURCE_BODY')
            row['body_sha256_comparable_to_local_file'] = local_source_scope
            row['body_sha256_matches_manifest'] = (row['body_sha256_actual'] == item.get('body_sha256')) if local_source_scope else None
            row['whole_file_bytes'] = len(raw)
            row['body_bytes'] = len(body_bytes)
            row['whole_file_sha256_matches_manifest'] = (sha256(raw) == item.get('whole_file_sha256')) if item.get('whole_file_sha256') else None
            if row['whole_file_sha256_matches_manifest'] is False:
                errors.append({'path': path_text, 'error': 'whole_file_sha256_mismatch', 'expected': item.get('whole_file_sha256'), 'actual': sha256(raw)})
            if row['frontmatter_id'] != current_id:
                errors.append({'path': path_text, 'error': 'manifest_frontmatter_id_mismatch',
                               'manifest_id': current_id, 'frontmatter_id': row['frontmatter_id']})
            if row['frontmatter_legacy_id'] != legacy_id:
                errors.append({'path': path_text, 'error': 'manifest_frontmatter_legacy_id_mismatch',
                               'manifest_legacy_id': legacy_id, 'frontmatter_legacy_id': row['frontmatter_legacy_id']})
            if row['body_sha256_matches_manifest'] is False:
                errors.append({'path': path_text, 'error': 'manifest_body_sha256_mismatch',
                               'expected': item.get('body_sha256'), 'actual': row['body_sha256_actual']})
            if legacy_id in atom_ids:
                cross_type.append({'legacy_container_id': legacy_id, 'path': path_text,
                                   'also_canonical_atom_id': True,
                                   'note': 'Typed adjudication required; do not resolve by string equality.'})
            if local_source_scope:
                if item.get('source_doc_id') and item.get('volume_placement'):
                    row['source_provenance_state'] = 'LOCAL_FILE_OF_RECORD; SOURCE_DOC_ID_IS_PLACEMENT_ONLY'
                elif item.get('source_doc_id'):
                    row['source_provenance_state'] = 'LOCAL_FILE_OF_RECORD; SOURCE_DOC_ROLE_REQUIRES_REVIEW'
                else:
                    row['source_provenance_state'] = 'LOCAL_FILE_OF_RECORD; NO_SOURCE_DOC_ID'
            elif item.get('source_doc_id'):
                row['source_provenance_state'] = 'EXTERNAL_GOOGLE_DOC_BODY_SOURCE'
            else:
                row['source_provenance_state'] = 'SOURCE_LOCATOR_MISSING'
        except Exception as exc:
            errors.append({'path': path_text, 'error': 'frontmatter_or_hash_audit_error', 'detail': str(exc)})
        rows.append(row)
    duplicate_manifest_ids = {k: v for k, v in manifest_id_paths.items() if len(v) > 1}
    result = {
        'audit': 'atomic-taxonomy-container-identity-audit-v1',
        'source_manifest': 'containers/manifest.json',
        'atom_registry': 'index/atom-address-registry-2026-12-17.json',
        'manifest_record_count': len(manifest.get('files', [])),
        'audited_file_count': sum(1 for row in rows if row.get('file_exists')),
        'missing_file_count': sum(1 for row in rows if not row.get('file_exists')),
        'duplicate_manifest_ids': duplicate_manifest_ids,
        'cross_type_atom_id_overlaps': cross_type,
        'source_doc_id_missing_count': sum(1 for row in rows if not row.get('source_doc_id')),
        'local_file_of_record_count': sum(1 for row in rows if str(row.get('source_provenance_state','')).startswith('LOCAL_FILE_OF_RECORD')),
        'placement_only_doc_locator_count': sum(1 for row in rows if row.get('source_provenance_state') == 'LOCAL_FILE_OF_RECORD; SOURCE_DOC_ID_IS_PLACEMENT_ONLY'),
        'external_google_doc_body_source_count': sum(1 for row in rows if row.get('source_provenance_state') == 'EXTERNAL_GOOGLE_DOC_BODY_SOURCE'),
        'local_body_hash_comparable_count': sum(1 for row in rows if row.get('body_sha256_comparable_to_local_file') is True),
        'local_body_hash_mismatch_count': sum(1 for row in rows if row.get('body_sha256_matches_manifest') is False),
        'external_source_body_hash_count': sum(1 for row in rows if row.get('legacy_hash_scope') == 'EXTERNAL_SOURCE_DOCUMENT_BODY'),
        'whole_file_hashes_computed': sum(1 for row in rows if row.get('whole_file_sha256')),
        'errors': errors,
        'records': rows,
        'writes_performed': False,
        'identity_allocation_performed': False
    }
    output = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.json_out:
        args.json_out.write_text(output, encoding='utf-8')
    print(json.dumps({k: result[k] for k in ('manifest_record_count','audited_file_count','missing_file_count',
          'duplicate_manifest_ids','cross_type_atom_id_overlaps','source_doc_id_missing_count','local_file_of_record_count','placement_only_doc_locator_count','external_google_doc_body_source_count',
          'local_body_hash_comparable_count','local_body_hash_mismatch_count','external_source_body_hash_count','whole_file_hashes_computed','errors','writes_performed',
          'identity_allocation_performed')}, ensure_ascii=False, indent=2))
    return 1 if errors else 0

if __name__ == '__main__':
    raise SystemExit(main())

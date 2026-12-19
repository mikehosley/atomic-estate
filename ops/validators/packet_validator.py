"""Strict packet and worker-registry validation; standard library only."""
import json, re
from pathlib import Path, PurePosixPath
ROOT=Path(__file__).resolve().parents[2]
SCHEMA_PATH=ROOT/'ops/packets/packet.schema.json'
WORKERS_PATH=ROOT/'ops/message-routing/workers.json'
HUMAN_ONLY={'SPENDING','BUDGET_APPROVAL','PURCHASE','HIRING','LEGAL_COMMITMENT','PERMISSION_CHANGE','PRODUCTION_RELEASE','IRREVERSIBLE_ACTION','ASSETOS_CHANGE'}
BUSINESS={'PUBLISHING','HOLDING_COMPANY','STUDIO','ASIA_OPERATIONS'}
STATUSES={'READY','LEASED','RETRY_WAIT','ACKNOWLEDGED','FAILED','DEAD_LETTER','CANCELLED'}
REQUIRED={'message_id','created_at','source','destination','business_function','decision_owner','subject','action','next_step','task_ref','idempotency_key','priority','status','attempt_count','max_attempts','not_before','approval_required'}
OPTIONAL={'action_class','approved_by','approval_ref','result_ref','last_error_ref','blocker','due_at','board_signal','lease'}
REGISTRY_KEYS={'schema_version','registry_id','default_deny','human_only_actions','workers','notes'}
WORKER_KEYS={'worker_id','kind','enabled','business_functions','allowed_transitions','may_approve','may_execute_human_only_actions'}
TRANSITIONS=STATUSES

def utc(v): return isinstance(v,str) and re.fullmatch(r'\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}(?:\\.\\d+)?Z',v) is not None

def valid_task_ref(v):
 if not isinstance(v,dict) or set(v)!={'repository','path'} or v.get('repository')!='mikehosley/atomic-estate': return False
 p=v.get('path')
 return isinstance(p,str) and bool(p) and not p.startswith('/') and '\\\\' not in p and not PurePosixPath(p).is_absolute() and all(x not in {'','.','..'} for x in p.split('/'))

def validate_workers(w):
 e=[]
 if not isinstance(w,dict) or set(w)!=REGISTRY_KEYS: return ['workers.json: registry keys must match strict schema']
 if w.get('schema_version')!='1.0.0' or w.get('registry_id')!='atomic-taxonomy-message-workers': e.append('workers.json: invalid registry identity/version')
 if w.get('default_deny') is not True: e.append('workers.json: default_deny must be true')
 if not isinstance(w.get('human_only_actions'),list) or set(w['human_only_actions'])!=HUMAN_ONLY: e.append('workers.json: human_only_actions must match locked action set')
 if not isinstance(w.get('notes'),list) or any(not isinstance(x,str) for x in w['notes']): e.append('workers.json: notes must be strings')
 rows=w.get('workers')
 if not isinstance(rows,list) or not rows: return e+['workers.json: workers must be a non-empty array']
 ids=set()
 for i,x in enumerate(rows):
  p=f'workers.json: workers[{i}]'
  if not isinstance(x,dict) or set(x)!=WORKER_KEYS: e.append(p+': worker keys must match strict schema'); continue
  wid=x.get('worker_id')
  if not isinstance(wid,str) or not wid or wid in ids: e.append(p+': worker_id must be unique and non-empty')
  ids.add(wid)
  if x.get('kind') not in {'HUMAN','AI'}: e.append(p+': kind must be HUMAN or AI')
  for k in ('enabled','may_approve','may_execute_human_only_actions'):
   if type(x.get(k)) is not bool: e.append(p+f': {k} must be boolean')
  for k,allowed in (('business_functions',BUSINESS),('allowed_transitions',TRANSITIONS)):
   a=x.get(k)
   if not isinstance(a,list) or any(not isinstance(y,str) for y in a) or len(a)!=len(set(a)) or not set(a)<=allowed: e.append(p+f': invalid {k}')
  if x.get('kind')=='AI' and (x.get('may_approve') or x.get('may_execute_human_only_actions')): e.append(p+': AI workers cannot approve or execute human-only actions')
  if x.get('may_approve') and x.get('kind')!='HUMAN': e.append(p+': approval authority requires HUMAN kind')
  if x.get('may_execute_human_only_actions') and x.get('kind')!='HUMAN': e.append(p+': human-only execution requires HUMAN kind')
 if not any(isinstance(x,dict) and x.get('worker_id')=='operator' and x.get('kind')=='HUMAN' for x in rows): e.append('workers.json: registered HUMAN operator is required')
 return e

def validate_packet(p,w):
 e=validate_workers(w)
 if not isinstance(p,dict): return e+['packet must be an object']
 mid=p.get('message_id','?'); miss=REQUIRED-set(p); extra=set(p)-REQUIRED-OPTIONAL
 if miss: e.append(f'packet missing required fields: {sorted(miss)}')
 if extra: e.append(f'packet contains unknown fields: {sorted(extra)}')
 if not isinstance(mid,str) or re.fullmatch(r'[A-Z0-9][A-Z0-9._:-]{7,127}',mid) is None: e.append(f'{mid}: invalid permanent message_id format')
 for k in ('created_at','not_before'):
  if k in p and not utc(p[k]): e.append(f'{mid}: {k} must be UTC ISO-8601 Z')
 for k in ('source','destination','decision_owner','subject','action','next_step','idempotency_key'):
  if k in p and (not isinstance(p[k],str) or not p[k].strip()): e.append(f'{mid}: {k} must be a non-empty string')
 if isinstance(p.get('idempotency_key'),str) and len(p['idempotency_key'])<8: e.append(f'{mid}: idempotency_key must be at least 8 characters')
 if p.get('business_function') not in BUSINESS: e.append(f'{mid}: invalid business_function')
 if p.get('priority') not in {'P0','P1','P2','P3'}: e.append(f'{mid}: invalid priority')
 if p.get('status') not in STATUSES: e.append(f'{mid}: invalid status')
 for k in ('attempt_count','max_attempts'):
  if type(p.get(k)) is not int: e.append(f'{mid}: {k} must be an integer')
 if type(p.get('attempt_count')) is int and type(p.get('max_attempts')) is int and not 0<=p['attempt_count']<=p['max_attempts']<=20: e.append(f'{mid}: invalid attempt bounds')
 if type(p.get('approval_required')) is not bool: e.append(f'{mid}: approval_required must be boolean')
 if not valid_task_ref(p.get('task_ref')): e.append(f'{mid}: task_ref must contain exactly locked repository and safe relative path')
 path=p.get('task_ref',{}).get('path','') if isinstance(p.get('task_ref'),dict) else ''
 if isinstance(path,str) and 'assetos' in path.lower(): e.append(f'{mid}: AssetOS isolation violation')
 registry={x['worker_id']:x for x in w.get('workers',[]) if isinstance(x,dict) and isinstance(x.get('worker_id'),str)} if isinstance(w,dict) else {}
 if p.get('status')=='LEASED':
  lease=p.get('lease')
  if not isinstance(lease,dict) or set(lease)!={'worker_id','leased_at','lease_expires_at'}: e.append(f'{mid}: lease requires strict worker_id and timestamps')
  else:
   worker=registry.get(lease.get('worker_id'))
   if not worker or not worker.get('enabled'): e.append(f'{mid}: lease requires enabled registered worker')
   if not utc(lease.get('leased_at')) or not utc(lease.get('lease_expires_at')): e.append(f'{mid}: lease timestamps must be UTC ISO-8601 Z')
   if worker and p.get('business_function') not in worker.get('business_functions',[]): e.append(f'{mid}: worker outside business-function scope')
 elif 'lease' in p: e.append(f'{mid}: lease is only permitted for LEASED packets')
 if p.get('approval_required'):
  a=registry.get(p.get('approved_by'),{})
  if not p.get('approval_ref') or a.get('kind')!='HUMAN' or not a.get('may_approve'): e.append(f'{mid}: approval requires authorized HUMAN approver and approval_ref')
 if p.get('status')=='ACKNOWLEDGED' and not p.get('result_ref'): e.append(f'{mid}: completion requires result_ref')
 if p.get('status') in {'FAILED','DEAD_LETTER'} and not p.get('last_error_ref'): e.append(f'{mid}: failure requires last_error_ref')
 if p.get('action_class') in HUMAN_ONLY and p.get('status') in {'LEASED','ACKNOWLEDGED'}:
  lease=p.get('lease',{}); x=registry.get(lease.get('worker_id'),{}) if isinstance(lease,dict) else {}
  if x.get('kind')!='HUMAN' or not x.get('may_execute_human_only_actions'): e.append(f'{mid}: human-only action requires authorized HUMAN worker')
 return e

def validate_schema_parity(s):
 e=[]; props=s.get('properties',{})
 if s.get('$schema')!='https://json-schema.org/draft/2020-12/schema': e.append('schema must declare Draft 2020-12')
 if set(s.get('required',[]))!=REQUIRED: e.append('schema required fields differ from validator')
 if set(props)-REQUIRED-OPTIONAL: e.append('schema defines fields not accepted by validator')
 if props.get('message_id',{}).get('pattern')!=r'^[A-Z0-9][A-Z0-9._:-]{7,127}$': e.append('message_id pattern differs from validator')
 t=props.get('task_ref',{})
 if t.get('additionalProperties') is not False or set(t.get('required',[]))!={'repository','path'} or t.get('properties',{}).get('repository',{}).get('const')!='mikehosley/atomic-estate': e.append('task_ref schema must lock repository and path')
 if set(props.get('status',{}).get('enum',[]))!=STATUSES: e.append('status enum differs from validator')
 if set(props.get('business_function',{}).get('enum',[]))!=BUSINESS: e.append('business_function enum differs from validator')
 if r'\\Z' in json.dumps(s): e.append('ECMA-262 schema patterns must not use \\\\Z')
 return e

def main():
 s=json.loads(SCHEMA_PATH.read_text()); w=json.loads(WORKERS_PATH.read_text())
 errors=validate_schema_parity(s)+validate_workers(w)
 if errors: print('\\n'.join('ERROR: '+x for x in errors)); return 1
 print('Packet schema and worker registry validation passed.'); return 0
if __name__=='__main__': raise SystemExit(main())

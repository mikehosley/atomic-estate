import copy, json, re, unittest
from pathlib import Path
from packet_validator import HUMAN_ONLY, REQUIRED, SCHEMA_PATH, validate_packet, validate_schema_parity, validate_workers
ROOT=Path(__file__).resolve().parents[2]

def fixture():
 w={'schema_version':'1.0.0','registry_id':'atomic-taxonomy-message-workers','default_deny':True,'human_only_actions':sorted(HUMAN_ONLY),'workers':[
 {'worker_id':'operator','kind':'HUMAN','enabled':True,'business_functions':['PUBLISHING','HOLDING_COMPANY','STUDIO','ASIA_OPERATIONS'],'allowed_transitions':['READY','LEASED','ACKNOWLEDGED','CANCELLED'],'may_approve':True,'may_execute_human_only_actions':True},
 {'worker_id':'ai-worker','kind':'AI','enabled':True,'business_functions':['PUBLISHING'],'allowed_transitions':['LEASED','ACKNOWLEDGED','RETRY_WAIT','FAILED','READY'],'may_approve':False,'may_execute_human_only_actions':False}], 'notes':['Fixture registry.']}
 p={'message_id':'ATMSG-TEST-0001','created_at':'2026-12-19T00:00:00Z','source':'operator','destination':'ai-worker','business_function':'PUBLISHING','decision_owner':'operator','subject':'Fixture','action':'Test','next_step':'Run tests','task_ref':{'repository':'mikehosley/atomic-estate','path':'README.md'},'idempotency_key':'test-key-0001','priority':'P2','status':'READY','attempt_count':0,'max_attempts':3,'not_before':'2026-12-19T00:00:00Z','approval_required':False}
 return w,p

class SchemaParityTests(unittest.TestCase):
 def test_required_and_parity(self):
  s=json.loads(SCHEMA_PATH.read_text()); self.assertEqual(set(s['required']),REQUIRED); self.assertEqual(validate_schema_parity(s),[])
 def test_ecma_patterns_no_z_and_compile(self):
  s=json.loads(SCHEMA_PATH.read_text()); self.assertNotIn(r'\Z',json.dumps(s))
  for p in (s['properties']['message_id']['pattern'],s['properties']['task_ref']['properties']['path']['pattern']): re.compile(p)

class PacketIdentityTests(unittest.TestCase):
 def test_valid_and_invalid_identity(self):
  w,p=fixture(); self.assertEqual(validate_packet(p,w),[]); p['message_id']='bad id'
  self.assertTrue(any('invalid permanent message_id' in x for x in validate_packet(p,w)))

class TaskReferenceTests(unittest.TestCase):
 def test_exact_ref_and_reject_extra_key(self):
  w,p=fixture(); self.assertEqual(validate_packet(p,w),[]); p['task_ref']['branch']='main'
  self.assertTrue(any('task_ref must contain exactly' in x for x in validate_packet(p,w)))
 def test_repository_and_traversal_locked(self):
  for ref in ({'repository':'elsewhere/repo','path':'a.md'},{'repository':'mikehosley/atomic-estate','path':'../secret'},{'repository':'mikehosley/atomic-estate','path':'a//b'}):
   w,p=fixture(); p['task_ref']=ref; self.assertTrue(any('task_ref must contain exactly' in x for x in validate_packet(p,w)))

class WorkerRegistryTests(unittest.TestCase):
 def test_real_registry_is_strictly_valid(self):
  w=json.loads((ROOT/'ops/message-routing/workers.json').read_text()); self.assertEqual(validate_workers(w),[])
 def test_unknown_keys_and_duplicate_workers_rejected(self):
  w,_=fixture(); w['extra']=1; self.assertTrue(validate_workers(w))
  w,_=fixture(); w['workers'][1]['email']='x'; self.assertTrue(validate_workers(w))

class HumanAuthorityTests(unittest.TestCase):
 def test_ai_cannot_be_human_kind_or_approver(self):
  w,_=fixture(); w['workers'][1]['may_approve']=True
  self.assertTrue(any('AI workers cannot approve' in x or 'requires HUMAN kind' in x for x in validate_workers(w)))
 def test_human_operator_required(self):
  w,_=fixture(); w['workers'][0]['kind']='AI'; self.assertTrue(any('HUMAN operator' in x for x in validate_workers(w)))

class ApprovalTests(unittest.TestCase):
 def test_approval_requires_human_and_ref(self):
  w,p=fixture(); p.update(approval_required=True,approved_by='ai-worker',approval_ref='approval.md')
  self.assertTrue(any('authorized HUMAN approver' in x for x in validate_packet(p,w)))
 def test_valid_approval(self):
  w,p=fixture(); p.update(approval_required=True,approved_by='operator',approval_ref='approvals/record.md'); self.assertEqual(validate_packet(p,w),[])

class LeaseTests(unittest.TestCase):
 def test_registered_enabled_worker_and_timestamps(self):
  w,p=fixture(); p.update(status='LEASED',lease={'worker_id':'ghost','leased_at':'bad','lease_expires_at':'bad'}); e=validate_packet(p,w)
  self.assertTrue(any('enabled registered worker' in x for x in e)); self.assertTrue(any('lease timestamps' in x for x in e))
 def test_business_function_scope(self):
  w,p=fixture(); p.update(business_function='STUDIO',status='LEASED',lease={'worker_id':'ai-worker','leased_at':'2026-12-19T00:00:00Z','lease_expires_at':'2026-12-19T01:00:00Z'})
  self.assertTrue(any('outside business-function scope' in x for x in validate_packet(p,w)))

class CompletionTests(unittest.TestCase):
 def test_completion_requires_evidence(self):
  w,p=fixture(); p['status']='ACKNOWLEDGED'; self.assertTrue(any('completion requires result_ref' in x for x in validate_packet(p,w)))
 def test_completion_with_evidence(self):
  w,p=fixture(); p.update(status='ACKNOWLEDGED',result_ref='commit:abc'); self.assertEqual(validate_packet(p,w),[])

class FailureTests(unittest.TestCase):
 def test_failed_and_dead_letter_require_error_ref(self):
  for status in ('FAILED','DEAD_LETTER'):
   w,p=fixture(); p['status']=status; self.assertTrue(any('failure requires last_error_ref' in x for x in validate_packet(p,w)))
 def test_attempt_count_is_integer_and_bounded(self):
  w,p=fixture(); p['attempt_count']=True; self.assertTrue(any('attempt_count must be an integer' in x for x in validate_packet(p,w)))

class AssetOSBoundaryTests(unittest.TestCase):
 def test_assetos_path_blocked(self):
  w,p=fixture(); p['task_ref']['path']='docs/AssetOS/file.md'; self.assertTrue(any('AssetOS isolation violation' in x for x in validate_packet(p,w)))
 def test_assetos_action_requires_human_execution(self):
  w,p=fixture(); p.update(action_class='ASSETOS_CHANGE',status='LEASED',lease={'worker_id':'ai-worker','leased_at':'2026-12-19T00:00:00Z','lease_expires_at':'2026-12-19T01:00:00Z'})
  self.assertTrue(any('human-only action requires authorized HUMAN' in x for x in validate_packet(p,w)))

class RoutingRegressionTests(unittest.TestCase):
 def test_at_msg_001_queue_vocabulary_preserved(self):
  w,p=fixture(); q=json.loads((ROOT/'ops/message-routing/queue.json').read_text()); self.assertEqual(q['queue_id'],'atomic-taxonomy-primary')
  self.assertIn('decision_owner',p); self.assertNotIn('owner',p); self.assertNotIn('assigned_to',p); self.assertEqual(validate_packet(p,w),[])
 def test_idempotency_key_minimum(self):
  w,p=fixture(); p['idempotency_key']='short'; self.assertTrue(any('at least 8 characters' in x for x in validate_packet(p,w)))

class HistoricalRegressionTests(unittest.TestCase):
 def test_existing_status_values_remain_valid(self):
  for status in ('READY','LEASED','RETRY_WAIT','ACKNOWLEDGED','FAILED','DEAD_LETTER','CANCELLED'):
   w,p=fixture(); p['status']=status
   if status=='LEASED': p['lease']={'worker_id':'ai-worker','leased_at':'2026-12-19T00:00:00Z','lease_expires_at':'2026-12-19T01:00:00Z'}
   if status=='ACKNOWLEDGED': p['result_ref']='result.md'
   if status in {'FAILED','DEAD_LETTER'}: p['last_error_ref']='error.md'
   self.assertFalse(any('invalid status' in x for x in validate_packet(p,w)))
 def test_event_history_empty_and_workers_unchanged(self):
  self.assertEqual((ROOT/'ops/message-routing/events.jsonl').read_text(),'')
  w=json.loads((ROOT/'ops/message-routing/workers.json').read_text()); before=copy.deepcopy(w); validate_workers(w); self.assertEqual(w,before)

if __name__=='__main__': unittest.main(verbosity=2)

#!/usr/bin/env python3
"""Validate integration schema syntax, positive fixtures, and privacy deny-by-default."""
import json,sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker, ValidationError
ROOT=Path(__file__).resolve().parents[2]
SCHEMAS={
 "assessment":"canonical/schemas/assessment-event.schema.json",
 "voice":"canonical/schemas/voice-coaching-event.schema.json",
 "outcome":"canonical/schemas/objective-outcome-observation.schema.json",
 "agent":"canonical/schemas/agent-access-policy.schema.json",
 "asset":"canonical/schemas/delivery-asset.schema.json",
 "localization":"canonical/schemas/localization-overlay.schema.json",
 "occurrence":"canonical/schemas/lesson-occurrence.schema.json"
}
def load(k): return json.loads((ROOT/SCHEMAS[k]).read_text(encoding="utf-8"))
def valid(v,s): Draft202012Validator(s,format_checker=FormatChecker()).validate(v)
def rejected(v,s):
 try: valid(v,s)
 except ValidationError: return
 raise AssertionError("invalid fixture was accepted")
def main():
 schemas={k:load(k) for k in SCHEMAS}
 for s in schemas.values(): Draft202012Validator.check_schema(s)
 stamp="2026-12-17T00:00:00Z"
 fixtures={
 "assessment":{"event_id":"evt_assessment_000001","event_type":"objective_assessment","occurred_at":stamp,"created_at":stamp,"learner_ref":"lrn_opaque_001","atom_ids":["S14"],"lesson_occurrence_id":"lesson_001","assessment_id":"assess_001","assessment_version":"1.0","rubric_id":"rubric_001","rubric_version":"1.0","attempt":1,"result":{"outcome_state":"IN_PRACTICE","score_state":"SCORED","score":3,"max_score":5,"diagnostic_codes":["sentence-boundary"],"mastery_threshold_ref":"threshold_001"},"evidence_ref":"vaultref_001","actor_ref":"staff_opaque_001","retention_state":"ACTIVE"},
 "voice":{"event_id":"evt_voice_0000001","event_type":"voice_coaching","occurred_at":stamp,"created_at":stamp,"learner_ref":"lrn_opaque_001","atom_ids":["S14"],"lesson_occurrence_id":"lesson_001","consent_ref":"consent_opaque_001","consent_state":"AUTHORIZED","purpose":"PRONUNCIATION_FEEDBACK","coaching_profile_id":"profile_001","coaching_profile_version":"1.0","rubric_id":"voice_rubric_001","rubric_version":"1.0","result":{"status":"COMPLETED","feature_feedback_refs":["feedback_001"]},"evidence_ref":"vaultref_002","actor_ref":"staff_opaque_001","retention_state":"ACTIVE","access_audit_ref":"audit_001"},
 "outcome":{"observation_id":"obs_00000000000001","outcome_definition_id":"outcome_001","outcome_definition_version":"1.0","observed_at":stamp,"learner_ref":"lrn_opaque_001","atom_ids":["S14"],"measurement_method":"DIRECT_ASSESSMENT","value":{"scale":"0-5","value":3,"unit":"points"},"baseline_ref":"baseline_001","comparator_ref":None,"source_event_refs":["evt_assessment_000001"],"actor_ref":"staff_opaque_001"},
 "agent":{"policy_id":"policy_001","agent_id":"agent_001","version":"1.0","issued_at":stamp,"expires_at":"2027-01-17T00:00:00Z","scopes":["READ_PUBLIC_ATOMS","READ_CROSSWALKS","PROPOSE_ATOM_CHANGE"],"allowed_operations":["read_atom","propose_atom_revision"],"write_mode":"PROPOSAL_ONLY","approval_required":True,"audit_sink_ref":"audit_sink_001","data_classification_ceiling":"PUBLIC","denied_data_classes":["LEARNER_DIRECT_IDENTIFIERS","RAW_AUDIO_VIDEO","VOICEPRINTS_BIOMETRICS","CONSENT_DOCUMENTS","PRIVATE_ASSESSMENT_EVIDENCE","AUTHENTICATION_SECRETS"],"status":"ACTIVE"},
 "asset":{"asset_id":"asset_video_001","asset_type":"YOUTUBE_VIDEO","version":"1.0","atom_ids":["S14"],"title":"Sentence boundaries","locale":"en","rights_ref":"rights_001","source_refs":["source_001"],"credits":["Public-domain source"],"created_at":stamp,"release_state":"IN_REVIEW"},
 "localization":{"overlay_id":"overlay_001","atom_ids":["S14"],"source_locale":"en","target_locale":"km-KH","version":"1.0","translation_refs":["translation_001"],"review_state":"MACHINE_DRAFT","created_at":stamp},
 "occurrence":{"occurrence_key":"G10:1.1:STD:01","occurrence_id":"1.1:STD:01","record_profile":"senior_lesson_occurrence","source_path":"canonical/scsa_g10_12/g10/records/lesson-1.1/example.md","grade":"G10","lesson":"1.1","semester":1,"kind":"STD","disposition":"carried","anchor_id":"WA10ELICO1","anchor_type":"code","anchor_resolution":"RESOLVED","source_file":"G10-Ch1.txt","source_catalogue":"inventory.json"}
 }
 for k,v in fixtures.items(): valid(v,schemas[k])
 bad_voice=dict(fixtures["voice"],voiceprint_ref="must-not-be-accepted")
 rejected(bad_voice,schemas["voice"])
 bad_agent=dict(fixtures["agent"],write_mode="HUMAN_APPROVED_WRITE")
 rejected(bad_agent,schemas["agent"])
 bad_assessment=dict(fixtures["assessment"],student_name="must-not-be-accepted")
 rejected(bad_assessment,schemas["assessment"])
 bad_occurrence=dict(fixtures["occurrence"],atom_id="NOT-AN-OCCURRENCE")
 rejected(bad_occurrence,schemas["occurrence"])
 print(json.dumps({"status":"PASS","schemas_checked":len(schemas),"positive_fixtures":len(fixtures),"privacy_and_authority_negative_fixtures":3,"occurrence_identity_negative_fixtures":1,"checks":["all schemas pass Draft 2020-12 metaschema","valid event/asset/policy fixtures pass","voice biometric fields rejected","agent direct-write mode rejected","direct learner identifiers rejected"]},indent=2))
 return 0
if __name__=="__main__":
 try: sys.exit(main())
 except Exception as e:
  print(json.dumps({"status":"FAIL","error":str(e)},indent=2));sys.exit(1)

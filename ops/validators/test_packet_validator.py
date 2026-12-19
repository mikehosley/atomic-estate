"""Contract, schema parity, authorization and regression tests."""
import copy, json, pathlib, unittest
from packet_validator import PacketValidationError, validate_packet, validate_task_ref, validate_workers, validate_execution_promotion

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCHEMA = json.loads((ROOT / "ops/packets/packet.schema.json").read_text())
WORKERS = json.loads((ROOT / "ops/message-routing/workers.json").read_text())
BASE = {"packet_id":"PKT-2026-0001","kind":"HUMAN","task_ref":{"repository":"mikehosley/atomic-estate","path":"ops/README.md"},"created_at":"2026-12-19T04:00:00Z","created_by":"operator","objective":"Complete a bounded task","acceptance_criteria":["Tests pass"]}

class PacketValidBaselineTests(unittest.TestCase):
    def test_valid_minimal_packet(self): validate_packet(BASE, WORKERS)
    def test_valid_optional_execution_controls(self):
        validate_packet(dict(BASE,worker_id="operator",budget_ceiling_usd=0,business_objective="Close a verified gap",evidence_refs=["docs/evidence.md"],metadata={}),WORKERS)

class PacketIdentityTests(unittest.TestCase):
    def test_packet_id_fullmatch(self):
        with self.assertRaises(PacketValidationError): validate_packet(dict(BASE,packet_id="PKT-1\n"),WORKERS)

class PacketKindTests(unittest.TestCase):
    def test_kind_must_be_human(self):
        with self.assertRaises(PacketValidationError): validate_packet(dict(BASE,kind="AI"),WORKERS)

class TaskReferenceTests(unittest.TestCase):
    def test_exact_locked_task_ref(self): validate_task_ref(BASE["task_ref"])
    def test_extra_task_ref_key_rejected(self):
        with self.assertRaises(PacketValidationError): validate_task_ref(dict(BASE["task_ref"],branch="main"))
    def test_wrong_repository_rejected(self):
        with self.assertRaises(PacketValidationError): validate_task_ref({"repository":"other/repo","path":"README.md"})
    def test_path_traversal_and_absolute_paths_rejected(self):
        for path in ("../secret","/etc/passwd","a/../../b","a\\b","a//b"):
            with self.subTest(path=path), self.assertRaises(PacketValidationError): validate_task_ref({"repository":"mikehosley/atomic-estate","path":path})

class PacketTimestampTests(unittest.TestCase):
    def test_timestamp_requires_timezone_and_fullmatch(self):
        for stamp in ("2026-12-19T04:00:00","2026-12-19T04:00:00Z\n","yesterday"):
            with self.subTest(stamp=stamp), self.assertRaises(PacketValidationError): validate_packet(dict(BASE,created_at=stamp),WORKERS)

class PacketRequiredFieldsTests(unittest.TestCase):
    def test_missing_required_field_rejected(self):
        packet=dict(BASE); packet.pop("objective")
        with self.assertRaises(PacketValidationError): validate_packet(packet,WORKERS)

class PacketUnknownFieldsTests(unittest.TestCase):
    def test_unknown_packet_field_rejected(self):
        with self.assertRaises(PacketValidationError): validate_packet(dict(BASE,status="AUTHORIZED"),WORKERS)

class WorkerRegistryShapeTests(unittest.TestCase):
    def test_current_workers_registry_validates(self): self.assertIn("operator",validate_workers(WORKERS))
    def test_unknown_worker_field_rejected(self):
        workers=copy.deepcopy(WORKERS); workers["workers"][0]["admin"]=True
        with self.assertRaises(PacketValidationError): validate_workers(workers)

class WorkerAuthorizationTests(unittest.TestCase):
    def test_ai_cannot_be_packet_owner(self):
        with self.assertRaises(PacketValidationError): validate_packet(dict(BASE,worker_id="ai-worker"),WORKERS)
    def test_nonhuman_cannot_approve(self):
        workers=copy.deepcopy(WORKERS); workers["workers"][1]["may_approve"]=True
        with self.assertRaises(PacketValidationError): validate_workers(workers)

class PacketExecutionBudgetTests(unittest.TestCase):
    def test_negative_or_boolean_budget_rejected(self):
        for budget in (-1,True):
            with self.subTest(budget=budget), self.assertRaises(PacketValidationError): validate_packet(dict(BASE,budget_ceiling_usd=budget),WORKERS)

class SchemaParityTests(unittest.TestCase):
    def test_python_and_schema_required_fields_match(self):
        self.assertEqual(set(SCHEMA["required"]),{"packet_id","kind","task_ref","created_at","created_by","objective","acceptance_criteria"})
    def test_schema_patterns_use_ecma_full_string_anchors(self):
        serialized=json.dumps(SCHEMA)
        self.assertNotIn(r"\\Z",serialized)
        self.assertIn(r"(?![\\s\\S])",serialized)
    def test_task_ref_is_locked_in_schema(self):
        task=SCHEMA["properties"]["task_ref"]
        self.assertFalse(task["additionalProperties"])
        self.assertEqual(set(task["required"]),{"repository","path"})

class PreservedRegressionTests(unittest.TestCase):
    def test_existing_queue_vocabulary_not_redefined(self):
        queue=json.loads((ROOT/"ops/message-routing/queue.json").read_text())
        self.assertEqual(set(queue),{"schema_version","queue_id","updated_at","revision","messages"})
        self.assertEqual(queue["schema_version"],"1.0.0")
        self.assertEqual(queue["queue_id"],"atomic-taxonomy-primary")
        self.assertIs(type(queue["revision"]),int)
        self.assertGreaterEqual(queue["revision"],0)
        self.assertIsInstance(queue["messages"],list)
        # Live work must not fail CI merely because the queue is populated.
        schema=json.loads((ROOT/"ops/message-routing/message.schema.json").read_text())
        statuses={"READY","LEASED","ACKNOWLEDGED","RETRY_WAIT","FAILED","DEAD_LETTER","CANCELLED"}
        self.assertEqual(set(schema["properties"]["status"]["enum"]),statuses)
        for message in queue["messages"]:
            self.assertTrue(set(schema["required"])<=set(message))
            self.assertIn(message["status"],statuses)
            validate_task_ref({k:message["task_ref"][k] for k in ("repository","path")})
    def test_existing_worker_ids_and_kinds_preserved(self):
        self.assertEqual([(w["worker_id"],w["kind"]) for w in WORKERS["workers"]],[("operator","HUMAN"),("ai-worker","AI")])
    def test_human_only_actions_preserved(self): self.assertIn("ASSETOS_CHANGE",WORKERS["human_only_actions"])

if __name__ == "__main__": unittest.main(verbosity=2)


class ExecutionPromotionGateTests(unittest.TestCase):
    VALID = {"assigned_owner":"operator","budget_ceiling_usd":25.0,"business_objective":"Close a verified demand gap","acceptance_criteria":["Acceptance evidence attached"]}

    def test_complete_execution_promotion_is_valid(self):
        self.assertEqual(validate_execution_promotion(self.VALID), self.VALID)

    def test_each_required_field_is_mandatory(self):
        for field in self.VALID:
            item=dict(self.VALID); item.pop(field)
            with self.subTest(field=field), self.assertRaises(PacketValidationError):
                validate_execution_promotion(item)

    def test_empty_owner_or_objective_rejected(self):
        for field in ("assigned_owner","business_objective"):
            item=dict(self.VALID); item[field]=" "
            with self.subTest(field=field), self.assertRaises(PacketValidationError):
                validate_execution_promotion(item)

    def test_negative_boolean_or_nonfinite_budget_rejected(self):
        for value in (-1, True, float("nan"), float("inf")):
            item=dict(self.VALID); item["budget_ceiling_usd"]=value
            with self.subTest(value=value), self.assertRaises(PacketValidationError):
                validate_execution_promotion(item)

    def test_empty_or_malformed_acceptance_criteria_rejected(self):
        for value in ([],[""],"criterion"):
            item=dict(self.VALID); item["acceptance_criteria"]=value
            with self.subTest(value=value), self.assertRaises(PacketValidationError):
                validate_execution_promotion(item)


class PacketFiniteBudgetRegressionTests(unittest.TestCase):
    def test_nonfinite_budget_rejected_at_intake(self):
        for budget in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(budget=budget):
                with self.assertRaises(ValueError):
                    validate_packet(dict(BASE, budget_ceiling_usd=budget), WORKERS)

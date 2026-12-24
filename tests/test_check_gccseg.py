import unittest
from scripts.check_gccseg import validate

class TestGCCSEG(unittest.TestCase):
    def test_missing(self):
        self.assertIn("missing goal", validate({}))
    def test_valid(self):
        d = {"goal": {"success_criteria": ["done"]}, "context": {"facts": []}, "capability": {"effective_config_ref": "config/live.json"}, "state": {"status": "READY", "next_action": "dispatch"}, "evidence": [], "gate": {"level": "CLI_READY", "acceptance_criteria": ["exit 0"]}}
        self.assertEqual(validate(d), [])
    def test_unverified_claim(self):
        d = {"goal": {"success_criteria": ["done"]}, "context": {"facts": [{"claim": "crashed", "source": "old log", "classification": "INVALID"}]}, "capability": {"effective_config_ref": "config/live.json"}, "state": {"status": "READY", "next_action": "dispatch"}, "evidence": [], "gate": {"level": "CLI_READY", "acceptance_criteria": ["exit 0"]}}
        self.assertTrue(validate(d))


    def test_v38_outcome_contract(self):
        import json
        from pathlib import Path
        d = json.loads(Path("examples/gccseg/v38-goal-aligned.json").read_text(encoding="utf-8"))
        self.assertEqual(validate(d, require_v38=True), [])

    def test_heartbeat_only_cannot_claim_autonomous_100(self):
        import json
        from pathlib import Path
        d = json.loads(Path("examples/gccseg/v38-heartbeat-false-pass.json").read_text(encoding="utf-8"))
        errors = validate(d, require_v38=True)
        self.assertTrue(errors)
        self.assertTrue(any("failed/unproven" in e for e in errors), errors)

    def test_legacy_contract_blocked_when_v38_enforced(self):
        d = {"goal": {"success_criteria": ["done"]}, "context": {"facts": []}, "capability": {"effective_config_ref": "config/live.json"}, "state": {"status": "READY", "next_action": "dispatch"}, "evidence": [], "gate": {"level": "CLI_READY", "acceptance_criteria": ["exit 0"]}}
        self.assertEqual(validate(d), [])  # historical compatibility
        self.assertIn("contract_version=3.8 required", validate(d, require_v38=True))

    def test_missing_target_link_rejected(self):
        import json
        from pathlib import Path
        d = json.loads(Path("examples/gccseg/v38-goal-aligned.json").read_text(encoding="utf-8"))
        d["goal_alignment"]["work_to_goal_map"][0]["goal_metric_id"] = "UNRELATED"
        self.assertTrue(any("reference outcome metric" in e for e in validate(d, require_v38=True)))


# P0 architecture drift regression: fixture metadata only, not real runtime evidence.
class TestGoalInvariants(unittest.TestCase):
    def fixture(self):
        import hashlib, json
        b = {"version": 1, "invariants": [{"id":"runtime","source_ref":"owner/source","asset_id":"existing-runtime","asset_version":"v1","required_capabilities":["chat","tools"],"positive_case":"real entry","negative_case":"direct model API bypass"}]}
        raw = json.dumps(b).encode()
        digest = hashlib.sha256(raw).hexdigest()
        c = {"version":1,"baseline_sha256":digest,"invariants":[{"id":"runtime","asset_id":"existing-runtime","asset_version":"v1","verified_capabilities":["chat","tools"],"execution_path_ref":"fixture/trace","positive_evidence_ref":"fixture/positive","negative_evidence_ref":"fixture/negative","negative_result":"REJECTED","reviewer_ref":"fixture/reviewer","review_result":"PASS","status":"PASS"}]}
        return raw,c,digest
    def test_structural_positive(self):
        from scripts.check_goal_invariants import validate
        self.assertEqual(validate(*self.fixture()), [])
    def test_direct_api_even_if_other_tests_green(self):
        from scripts.check_goal_invariants import validate
        raw,c,digest=self.fixture()
        c["invariants"][0]["asset_id"]="direct-model-api"
        self.assertTrue(validate(raw,c,digest))
    def test_removed_capability(self):
        from scripts.check_goal_invariants import validate
        raw,c,digest=self.fixture()
        c["invariants"][0]["verified_capabilities"]=["chat"]
        self.assertTrue(validate(raw,c,digest))
    def test_untrusted_baseline_rewrite(self):
        from scripts.check_goal_invariants import validate
        import json, hashlib
        raw,c,digest=self.fixture()
        b=json.loads(raw)
        b["invariants"][0]["required_capabilities"]=["chat"]
        modified=json.dumps(b).encode()
        c["baseline_sha256"]=hashlib.sha256(modified).hexdigest()
        self.assertTrue(validate(modified,c,digest))
    def test_bypass_not_rejected(self):
        from scripts.check_goal_invariants import validate
        raw,c,digest=self.fixture()
        c["invariants"][0]["negative_result"]="ACCEPTED"
        self.assertTrue(validate(raw,c,digest))
    def test_missing_or_duplicate_invariant(self):
        from scripts.check_goal_invariants import validate
        raw,c,digest=self.fixture()
        c["invariants"].append(c["invariants"][0].copy())
        self.assertTrue(validate(raw,c,digest))
        c["invariants"]=[]
        self.assertTrue(validate(raw,c,digest))
    def test_unknown_review_or_missing_trace(self):
        from scripts.check_goal_invariants import validate
        raw,c,digest=self.fixture()
        c["invariants"][0]["review_result"]="UNKNOWN"
        c["invariants"][0]["execution_path_ref"]=""
        self.assertTrue(validate(raw,c,digest))

if __name__ == "__main__":
    unittest.main()

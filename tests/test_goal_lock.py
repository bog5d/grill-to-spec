import copy
import json
import unittest
from scripts.check_goal_lock import digest, validate

class GoalLockTest(unittest.TestCase):
    def setUp(self):
        self.b={"version":1,"task_id":"T","source_ref":"owner","north_star":"usable product","user_scenario":"real user opens view","baseline_ref":"base","non_goals":["new scheduler"],"authorization_ref":"scope","completion_ref":"gate","requirements":[{"id":"R1","acceptance":"real login","negative_case":"deny unauthorized","environment":"REAL","weight":60,"hard":True},{"id":"R2","acceptance":"view data","negative_case":"deny foreign data","environment":"REAL","weight":40,"hard":True}],"prior_coverage":[]}
        self.raw=json.dumps(self.b).encode()
        self.hash=digest(self.raw)
        self.c={"version":1,"task_id":"T","baseline_sha256":self.hash,"work":[{"id":"WP1","requirements":["R1","R2"],"action":"fix","reuse_ref":"reuse","stop_condition":"pass","forbidden":"expand"}],"next_work_id":"WP1","disposition":"CONTINUE"}
        self.o={"version":1,"task_id":"T","baseline_sha256":self.hash,"sha":"a"*40,"author":"worker","reviewer":"reviewer","dependencies":[{"id":"T","owner":"dispatcher","waits_for":[]}],"rounds":[],"evidence":[],"delivery_status":"UNKNOWN","dispatchable_work_ids":["WP1"]}
    def check(self,phase="plan",raw=None,h=None,oh=None):
        o=json.dumps(self.o).encode()
        return validate(self.raw if raw is None else raw,self.hash if h is None else h,self.c,o,digest(o) if oh is None else oh,phase)
    def complete(self):
        self.c["disposition"]="COMPLETE"
        self.o["delivery_status"]="PASS"
        self.o["evidence"]=[{"requirement_id":r,"subject_id":"T","sha":"a"*40,"environment":"REAL","result":"PASS","positive_ref":"pos"+r,"negative_ref":"neg"+r,"negative_result":"REJECTED","observed_at":"2026-01-01T00:00:00Z","reviewer":"reviewer"} for r in ("R1","R2")]
    def test_plan_dispatch(self):
        self.assertEqual(self.check("dispatch"),[])
    def test_completion(self):
        self.complete()
        self.assertEqual(self.check("complete"),[])
    def test_deleted_requirement(self):
        self.b["requirements"].pop()
        self.assertTrue(self.check(raw=json.dumps(self.b).encode()))
    def test_changed_weight(self):
        self.b["requirements"][0]["weight"]=100
        self.assertTrue(self.check(raw=json.dumps(self.b).encode()))
    def test_orphan(self):
        self.c["work"][0]["requirements"].append("UNRELATED")
        self.assertTrue(self.check())
    def test_missing_coverage(self):
        self.c["work"][0]["requirements"].pop()
        self.assertTrue(self.check())
    def test_old_sha(self):
        self.complete()
        self.o["evidence"][0]["sha"]="b"*40
        self.assertTrue(self.check("complete"))
    def test_simulated(self):
        self.complete()
        self.o["evidence"][0]["environment"]="MOCK"
        self.assertTrue(self.check("complete"))
    def test_author_self_approval(self):
        self.complete()
        self.o["reviewer"]="worker"
        self.assertTrue(self.check("complete"))
    def test_missing_real_evidence(self):
        self.complete()
        self.o["evidence"].pop()
        self.assertTrue(self.check("complete"))
    def test_no_delivery(self):
        self.complete()
        self.o["delivery_status"]="UNKNOWN"
        self.assertTrue(self.check("complete"))
    def test_poll_not_effective(self):
        self.o["rounds"]=[{"id":str(i),"kind":"POLL","new_evidence_refs":[]} for i in range(20)]
        self.assertEqual(self.check(),[])
    def test_wait_not_effective(self):
        self.o["rounds"]=[{"id":"1","kind":"WAIT","new_evidence_refs":[]}]
        self.assertEqual(self.check(),[])
    def test_two_stagnant(self):
        self.o["rounds"]=[{"id":str(i),"kind":"EFFECTIVE","new_evidence_refs":[]} for i in range(2)]
        self.assertTrue(self.check())
        self.c.update(disposition="CORRECT",correction_ref="bounded repair")
        self.assertEqual(self.check("review"),[])
        self.assertTrue(self.check("dispatch"))
        self.o["approved_correction_ref"]="bounded repair"
        self.assertEqual(self.check("dispatch"),[])
    def test_unapproved_dispatch(self):
        self.o["dispatchable_work_ids"]=[]
        self.assertTrue(self.check("dispatch"))
    def test_fake_wait(self):
        self.c.update(disposition="BLOCKED",wait_ref="made up")
        self.assertTrue(self.check())
        self.o["verified_wait_ref"]="made up"
        self.assertEqual(self.check(),[])
        self.assertTrue(self.check("dispatch"))
    def test_five_stagnant(self):
        self.o["rounds"]=[{"id":str(i),"kind":"EFFECTIVE","new_evidence_refs":[]} for i in range(5)]
        self.c.update(disposition="CORRECT",correction_ref="repair")
        self.assertTrue(self.check())
    def test_repeated_evidence(self):
        self.o["rounds"]=[{"id":str(i),"kind":"EFFECTIVE","new_evidence_refs":["same"]} for i in range(2)]
        self.assertTrue(self.check())
    def test_cycle(self):
        self.o["dependencies"]=[{"id":"T","owner":"A","waits_for":["U"]},{"id":"U","owner":"B","waits_for":["T"]}]
        self.assertTrue(self.check())
    def test_missing_dependency(self):
        self.o["dependencies"][0]["waits_for"]=["U"]
        self.assertTrue(self.check())
    def test_untrusted_observation(self):
        self.assertTrue(self.check(oh="0"*64))
    def test_unproven_prior(self):
        self.b["prior_coverage"]=["R1"]
        self.raw=json.dumps(self.b).encode()
        self.hash=digest(self.raw)
        self.c["baseline_sha256"]=self.o["baseline_sha256"]=self.hash
        self.assertTrue(self.check())
    def test_missing_negative(self):
        self.complete()
        self.o["evidence"][0]["negative_result"]="ACCEPTED"
        self.assertTrue(self.check("complete"))

if __name__ == "__main__":
    unittest.main()

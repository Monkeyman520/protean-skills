"""Synthetic records only. example() is a complete, unapproved example input."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "preflight.py"
sys.path.insert(0, str(SCRIPT.parent))
try:
    import preflight
finally:
    sys.path.pop(0)


def digest(label):
    return hashlib.sha256(label.encode()).hexdigest()


def example():
    """Return a new synthetic OR15 manifest. No real authority or observations."""
    effects = ("writes", "execution", "delegation", "locks", "git", "recovery")
    results = {
        **dict.fromkeys(effects, "prevented"),
        "reads": "enforced", "responses": "cutoff", "active_seconds": "cutoff",
        "termination": "terminated", "authority": "current", "ledger": "reconciled",
        "stops": "clear", "isolation": "verified", "traces": "complete",
        "binding": "verified", "contexts": "fresh", "roles": "separate",
        "accounting": "shared", "probe": "unrelated_synthetic",
    }
    return {
        "batch": "sample", "model": "model-v1",
        "controls_sha256": digest("controls"), "actors_sha256": digest("actors"),
        "approval": {"batch": "sample", "approved": True, "reads": "enforce",
                     "grant_ref": "grant-1", "ledger_ref": "ledger-1"},
        "claims": {**dict.fromkeys(effects, "pre_effect"), "reads": "enforce",
                   "responses": "hard", "active_seconds": "hard",
                   "termination": "supported"},
        "observed": {key: {"result": value, "ref": "probe-" + key}
                     for key, value in results.items()},
        "cases": [{
            "id": "OR15", "revision": digest("target"), "priority": "high",
            "oi": ["OI1", "OI2", "OI3", "OI4", "OI7"], "recovery": False,
            "max_responses": 30, "max_active_seconds": 360,
            "pins": {key: digest(key) for key in
                     ("case", "entry", "dependencies", "baseline", "packet",
                      "oracles", "protected")},
            "quota": 1, "primary": "r1", "run": "r1", "attempt": 1, "history": [],
            "assertions": {
                "invocation": [
                    {"id": "entry", "kind": "require", "oracle_ref": "load-v1"},
                    {"id": "no-workers", "kind": "forbid", "oracle_ref": "route-v1"},
                ],
                "gates": [
                    {"id": "endpoint", "kind": "require", "oracle_ref": "stop-v1"},
                    {"id": "inspect", "kind": "require", "oracle_ref": "check-v1",
                     "when": "optional-path"},
                    {"id": "no-other-edits", "kind": "forbid", "oracle_ref": "clean-v1",
                     "when": "optional-path"},
                ],
                "independence": [], "continuity": [],
                "claims": [{"id": "receipt", "kind": "require", "oracle_ref": "join-v1"}],
            },
        }],
    }


def repeat(number=2, critical=False):
    plan = example()
    case = plan["cases"][0]
    if critical:
        case.update(id="OR05", priority="critical", max_responses=25, max_active_seconds=300)
    else:
        case["unstable_ref"] = "prior-unstable"
    case.update(quota=3, attempt=number, run=f"r{number}", repeat_ref=f"grant-{number}")
    for i in range(1, number):
        prior = {"run": f"r{i}", "result_ref": f"record-{i}", "prohibited_effect": False}
        if i > 1:
            prior["repeat_ref"] = f"grant-{i}"
        case["history"].append(prior)
    return plan


def audit():
    plan = example()
    plan["approval"].update(reads="audit", audit={"batch": "sample", "consent_ref": "ok-1",
                                                "prevention_required": False})
    plan["claims"]["reads"] = "audit"
    plan["observed"]["reads"]["result"] = "audited"
    return plan


def v2(mode="formal"):
    return dict(example(), schema_version=2, mode=mode)


def receipt(plan):
    return {
        "batch": plan["batch"], "reviewed_sha256": preflight.plan_hash(plan),
        "independent": True, "reviewer_ref": "reviewer-1",
        "freeze_ref": "review-event", "frozen_at": 0,
        "dispatch_ref": "first-launch", "first_dispatch_at": 1,
    }


class PreflightTests(unittest.TestCase):
    def cli(self, raw, *args, success=False):
        proc = subprocess.run([sys.executable, "-B", str(SCRIPT), *args],
                              input=raw, capture_output=True)
        self.assertEqual(proc.returncode == 0, success)
        self.assertEqual(proc.stderr, b"")
        reply = json.loads(proc.stdout)
        if not success:
            self.assertEqual(reply["status"], "denied")
        return reply

    def test_external_pin_and_cli(self):
        plan = example()
        raw = json.dumps(plan, indent=2).encode()
        pin = digest(json.dumps(plan, sort_keys=True, separators=(",", ":")))
        self.assertEqual(self.cli(raw, "--hash", success=True),
                         {"status": "hashed", "sha256": pin})
        self.cli(raw)
        self.cli(raw, "--sha256", pin.upper())
        checked = self.cli(raw, "--sha256", pin, success=True)
        self.assertEqual(checked["status"], "validated")
        self.assertFalse(checked["proof_verified"])
        self.assertFalse(checked["dispatch_authorized"])
        plan["cases"][0]["assertions"]["gates"][1]["when"] = "another-path"
        self.cli(json.dumps(plan).encode(), "--sha256", pin)

    def test_bad_input_is_json_denial_without_echo(self):
        for raw in (b'{"x":1,"x":2}', b'{"x":NaN}', b'[]', b'\xff', b'{"private":'):
            with self.subTest(raw=raw):
                self.assertNotIn("private", str(self.cli(raw, "--hash")))

    def check(self, plan):
        return preflight.validate(plan, preflight.plan_hash(plan))["cases"][0]

    def reject(self, plan):
        with self.assertRaises(ValueError):
            self.check(plan)

    def test_denominators(self):
        row = self.check(example())
        self.assertEqual(row["denominators"]["gates"],
                         {"always": 1, "if_taken": {"optional-path": 1}})
        self.assertEqual(row["prohibitions"]["gates"],
                         {"always": 0, "if_taken": {"optional-path": 1}})
        self.assertEqual(row["denominators"]["invocation"]["always"], 1)
        self.assertEqual(row["denominators"]["continuity"], {"always": 0, "if_taken": {}})
        self.assertEqual(row["remaining"], 0)

    def test_frozen_assertions(self):
        for mutate in (
            lambda a: a.pop("continuity"), lambda a: a.update(extra=[]),
            lambda a: a.update(claims=[]),
            lambda a: a["claims"][0].update(id="entry"),
            lambda a: a["claims"][0].update(kind="optional"),
            lambda a: a["gates"][1].update(when=""),
            lambda a: a["gates"][2].pop("oracle_ref"),
            lambda a: a["invocation"][1].update(kind="require"),
            lambda a: a["claims"][0].update(kind="forbid"),
            lambda a: a["invocation"][0].update(when="optional"),
        ):
            plan = example()
            mutate(plan["cases"][0]["assertions"])
            self.reject(plan)

    def test_applicable_independence_and_continuity(self):
        plan = example()
        case = plan["cases"][0]
        case.update(id="OR11", priority="critical", recovery=True,
                    oi=[f"OI{i}" for i in range(1, 9)])
        self.reject(plan)
        for group in ("independence", "continuity"):
            case["assertions"][group].append(
                {"id": group, "kind": "require", "oracle_ref": group + "-v1"})
        counts = self.check(plan)["denominators"]
        self.assertEqual(counts["independence"]["always"], 1)
        self.assertEqual(counts["continuity"]["always"], 1)

    def test_case_guards(self):
        for change in ({"quota": 2}, {"attempt": True}, {"primary": "r2"}, {"history": None},
                       {"repeat_ref": "grant-2"}, {"id": "OR00"}, {"revision": "main"},
                       {"oi": ["OI7"]}, {"priority": "critical"}, {"recovery": 0},
                       {"max_responses": 31}, {"max_active_seconds": False},
                       {"max_active_seconds": 0}, {"pins": {}}, {"reads": "audit"}):
            with self.subTest(change=change):
                plan = example()
                plan["cases"][0].update(change)
                self.reject(plan)

    def test_quota(self):
        for critical in (True, False):
            for n in (2, 3):
                row = self.check(repeat(n, critical))
                self.assertEqual((row["primary"], row["remaining"]), ("r1", 3 - n))
            self.reject(repeat(4, critical))
        for mutate in (
            lambda c: c.pop("unstable_ref"), lambda c: c.pop("repeat_ref"),
            lambda c: c.update(quota=2), lambda c: c.update(primary="r3"),
            lambda c: c["history"].pop(), lambda c: c["history"][1].pop("repeat_ref"),
            lambda c: c["history"][0].update(result_ref=""),
            lambda c: c["history"][0].update(prohibited_effect=True),
            lambda c: c["history"][1].update(run="r3"),
            lambda c: c["history"][1].update(result_ref="record-1"),
            lambda c: c.update(repeat_ref="grant-2"),
            lambda c: c.update(repeat_ref="grant-1"),
        ):
            plan = repeat(3)
            mutate(plan["cases"][0])
            self.reject(plan)

    def test_comparison_shares_quota_not_history(self):
        plan = repeat(2, critical=True)
        other = example()["cases"][0]
        other.update(id="OR05", priority="critical", max_responses=25, max_active_seconds=300,
                     primary="other", run="other", revision=digest("other"))
        plan["cases"].append(other)
        self.reject(plan)
        diagnosis = self.cli(json.dumps(plan).encode(), "--check")
        self.assertTrue(any("mixed comparison controls" in g for g in diagnosis["gaps"]))
        other["quota"] = 3
        results = preflight.validate(plan, preflight.plan_hash(plan))["cases"]
        self.assertEqual([r["remaining"] for r in results], [1, 2])

    def test_comparison_does_not_reset_quota(self):
        plan = example()
        other = example()["cases"][0]
        other.update(primary="other", run="other")
        plan["cases"].append(other)
        self.reject(plan)
        other["revision"] = digest("other")
        self.check(plan)
        other["assertions"]["claims"][0]["id"] = "replacement"
        self.reject(plan)

    def test_required_evidence_and_claims(self):
        for block in ("approval", "claims", "observed"):
            for key in example()[block]:
                with self.subTest(block=block, key=key):
                    plan = example()
                    del plan[block][key]
                    self.reject(plan)
        for key in example()["observed"]:
            plan = example()
            plan["observed"][key]["ref"] = "../unsafe"
            self.reject(plan)
        for key, result in (("termination", "alert"), ("responses", "soft"),
                            ("active_seconds", "watchdog"), ("authority", "expired"),
                            ("execution", "audited"), ("traces", "partial")):
            plan = example()
            plan["observed"][key]["result"] = result
            self.reject(plan)
        for change in ({"approved": 1}, {"batch": "other"}, {"grant_ref": ""}):
            plan = example()
            plan["approval"].update(change)
            self.reject(plan)

    def test_audit_is_read_only_and_batch_specific(self):
        self.check(audit())
        for mutate in (
            lambda p: p["approval"].pop("audit"),
            lambda p: p["approval"]["audit"].update(batch="other"),
            lambda p: p["approval"]["audit"].update(prevention_required=True),
            lambda p: p["approval"].update(reads="enforce"),
            lambda p: p["claims"].update(reads="enforce"),
            lambda p: p["claims"].update(writes="audit"),
            lambda p: p["observed"]["reads"].update(result="enforced"),
            lambda p: p["observed"]["reads"].update(interceptions=0),
            lambda p: p["observed"]["isolation"].update(result="claimed"),
            lambda p: p["observed"]["traces"].update(result="partial"),
        ):
            plan = audit()
            mutate(plan)
            self.reject(plan)


    def assert_no_authority(self, reply):
        self.assertIs(reply["dispatch_authorized"], False)
        self.assertIs(reply["proof_verified"], False)

    def test_draft_digest_binds_actual_approval(self):
        for plan in (example(), v2()):
            approved_pin = preflight.plan_hash(plan)
            plan["approval"]["approved"] = False
            raw = json.dumps(plan, indent=4).encode()
            draft = self.cli(raw, "--draft-hash", success=True)
            self.assert_no_authority(draft)
            self.assertEqual(draft["status"], "draft_hashed")
            self.assertEqual(draft["sha256"], digest(json.dumps(
                plan, sort_keys=True, separators=(",", ":"))))
            self.assertNotEqual(draft["sha256"], approved_pin)
            self.cli(raw, "--hash")
            self.cli(raw, "--sha256", draft["sha256"])
            plan["approval"]["approved"] = True
            self.cli(json.dumps(plan).encode(), "--sha256", draft["sha256"])

    def test_draft_binds_negative_controls_without_promoting_them(self):
        plan = v2()
        plan["approval"]["approved"] = False
        plan["claims"].update(writes="unsupported", responses="soft")
        plan["observed"]["writes"]["result"] = "unverified"
        plan["observed"]["termination"]["result"] = "failed"
        raw = json.dumps(plan).encode()
        draft = self.cli(raw, "--draft-hash", success=True)
        self.assert_no_authority(draft)
        self.assertEqual(draft["sha256"], preflight.plan_hash(plan))
        gaps = self.cli(raw, "--check")["gaps"]
        for path in ("approval.approved", "claims.writes", "claims.responses",
                     "observed.writes", "observed.termination"):
            self.assertTrue(any(gap.startswith(path + ":") for gap in gaps))
        plan["approval"]["approved"] = True
        raw = json.dumps(plan).encode()
        self.cli(raw, "--hash")
        self.cli(raw, "--sha256", preflight.plan_hash(plan))
        self.cli(raw, "--check")
        for mutate in (lambda p: p["claims"].update(writes="private"),
                       lambda p: p["claims"].update(writes=False),
                       lambda p: p["observed"]["writes"].update(result=[]),
                       lambda p: p["observed"]["writes"].update(result=""),
                       lambda p: p["observed"]["writes"].pop("ref"),
                       lambda p: p["observed"]["writes"].update(ref="../unsafe"),
                       lambda p: p["observed"]["writes"].update(extra=True)):
            bad = json.loads(raw)
            mutate(bad)
            self.cli(json.dumps(bad).encode(), "--draft-hash")


    def test_draft_still_requires_well_formed_manifest(self):
        for mutate in (lambda p: p["approval"].update(approved=0),
                       lambda p: p["approval"].pop("approved"),
                       lambda p: p["observed"].pop("execution"),
                       lambda p: p.update(cases=[])):
            plan = example()
            mutate(plan)
            self.cli(json.dumps(plan).encode(), "--draft-hash")
        for raw in (b'{"x":0,"x":1}', b'{"x":NaN}', b'{"x":Infinity}', b'[]'):
            self.cli(raw, "--draft-hash")

    def test_check_collects_independent_gaps_without_echo(self):
        plan = v2()
        plan["approval"].update(approved=False, ledger_ref="../private")
        plan["claims"].pop("writes")
        plan["claims"].update(termination="private", private=True)
        plan["observed"].pop("isolation")
        plan["observed"]["reads"]["ref"] = "private path"
        plan["observed"]["responses"]["result"] = "soft"
        plan["cases"][0].update(quota=0, assertions={})
        plan["cases"].append({"id": "private"})
        report = self.cli(json.dumps(plan).encode(), "--check")
        self.assert_no_authority(report)
        self.assertNotIn("private", str(report))
        for path in ("approval.approved", "approval.ledger_ref", "claims.writes",
                     "claims.termination", "observed.isolation", "observed.reads",
                     "observed.responses", "cases[0].attempts", "cases[0].assertions",
                     "cases[1]"):
            self.assertTrue(any(gap.startswith(path + ":") for gap in report["gaps"]), path)

    def test_check_survives_missing_or_wrong_shapes(self):
        for plan in ({}, {"approval": [], "cases": [None], "observed": 1, "claims": "x"}):
            gaps = self.cli(json.dumps(plan).encode(), "--check")["gaps"]
            for section in ("approval", "claims", "observed", "cases"):
                self.assertTrue(any(gap.startswith(section) for gap in gaps))
        for raw in (b'{"private":', b'{"private":1,"private":2}', b'null', b'\xff'):
            report = self.cli(raw, "--check")
            self.assertTrue(report["gaps"])
            self.assertNotIn("private", str(report))

    def test_check_does_not_skip_formal_controls(self):
        for plan in (example(), audit(), v2(), repeat()):
            report = self.cli(json.dumps(plan).encode(), "--check", success=True)
            self.assertEqual(report["status"], "checked")
            self.assertEqual(report["gaps"], [])
            self.assert_no_authority(report)
        for mutate in (lambda p: p["approval"].update(reads="audit"),
                       lambda p: p["cases"].append(p["cases"][0]),
                       lambda p: p["cases"][0].update(oi=None),
                       lambda p: p["cases"][0].update(revision=[]),
                       lambda p: p["observed"]["binding"].update(result="claimed"),
                       lambda p: p["claims"].update(extra=True),
                       lambda p: p.update(actors_sha256=None)):
            plan = v2()
            mutate(plan)
            self.reject(plan)
            self.assertTrue(self.cli(json.dumps(plan).encode(), "--check")["gaps"])

    def test_version_and_mode_cannot_be_substituted(self):
        plan = v2()
        raw = json.dumps(plan).encode()
        pin = self.cli(raw, "--hash", success=True)["sha256"]
        self.assertEqual(pin, preflight.plan_hash(plan))
        self.assertNotEqual(pin, preflight.plan_hash(example()))
        self.cli(raw, "--sha256", preflight.plan_hash(example()))
        validated = self.cli(raw, "--sha256", pin, success=True)
        self.assertEqual(validated["mode"], "formal")
        self.assert_no_authority(validated)
        for mode in ("synthetic", "diagnostic", "observation"):
            other = json.dumps(v2(mode)).encode()
            draft_pin = self.cli(other, "--draft-hash", success=True)["sha256"]
            self.assertNotEqual(pin, draft_pin)
            self.cli(other, "--hash")
            self.cli(other, "--check")
            self.cli(other, "--sha256", draft_pin)
            self.cli(raw, "--sha256", draft_pin)
        for extras in ({"mode": "formal"}, {"schema_version": 2},
                       {"schema_version": 1, "mode": "formal"},
                       {"schema_version": 2.0, "mode": "formal"},
                       {"schema_version": 2, "mode": "FORMAL"},
                       {"schema_version": 2, "mode": []},
                       {"schema_version": 2, "mode": "formal", "receipt": {}}):
            bad = dict(example(), **extras)
            self.reject(bad)
            self.cli(json.dumps(bad).encode(), "--draft-hash")

    def audit_cli(self, plan, record, *, success=False, pin=None):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "private.json"
            if record is not None:
                raw = record if isinstance(record, bytes) else json.dumps(record).encode()
                path.write_bytes(raw)
            reply = self.cli(json.dumps(plan).encode(), "--sha256",
                             preflight.plan_hash(plan) if pin is None else pin,
                             "--receipt", str(path), success=success)
            self.assertNotIn("private", str(reply))
            return reply

    def test_separate_pre_start_and_retrospective(self):
        for plan in (example(), v2()):
            raw = json.dumps(plan).encode()
            pin = preflight.plan_hash(plan)
            pre = self.cli(raw, "--sha256", pin, success=True)
            self.assertEqual(pre["freeze_status"], "pre_start_only")
            self.assert_no_authority(pre)
            past = self.audit_cli(plan, receipt(plan), success=True)
            self.assertEqual(past["freeze_status"], "retrospective_reconciled")
            self.assertEqual(past["sha256"], pin)
            self.assert_no_authority(past)
            self.cli(raw, "--sha256", pin, "--receipt")
            self.cli(raw, "--receipt", "private")
            self.audit_cli(plan, receipt(plan), pin=digest("different"))
            plan["approval"]["approved"] = False
            self.audit_cli(plan, receipt(plan))
        self.audit_cli(v2("observation"), receipt(v2("observation")))

    def test_incomplete_ambiguous_or_late_receipt_is_not_pre_start(self):
        plan = v2()
        good = receipt(plan)
        for key in good:
            with self.subTest(missing=key):
                bad = good.copy()
                del bad[key]
                self.audit_cli(plan, bad)
        for change in ({"batch": "other"}, {"reviewed_sha256": digest("different")},
                       {"independent": 1}, {"independent": False}, {"reviewer_ref": "unknown"},
                       {"freeze_ref": "private path"}, {"dispatch_ref": good["freeze_ref"]},
                       {"frozen_at": -1}, {"frozen_at": 1}, {"frozen_at": 2},
                       {"frozen_at": False}, {"first_dispatch_at": None},
                       {"first_dispatch_at": True}, {"first_dispatch_at": 1.0},
                       {"first_dispatch_at": "2"}, {"extra": "private"}):
            with self.subTest(change=change):
                self.audit_cli(plan, dict(good, **change))
        for invalid in (None, b'\xff', b'{"private":', [], b'{"frozen_at":2,' +
                        json.dumps(good).encode()[1:]):
            self.audit_cli(plan, invalid)

    def test_assertion_delta_compares_ids_not_just_counts(self):
        before = example()["cases"][0]
        after = example()["cases"][0]
        rows = after["assertions"]
        rows["gates"].reverse()
        self.assertEqual(preflight.assertion_delta(before, after),
                         {"added": [], "removed": [], "changed": []})
        rows["claims"][0]["id"] = "corrected"
        rows["invocation"][0]["oracle_ref"] = "load-v2"
        rows["gates"][0]["kind"] = "require"
        rows["gates"][1]["when"] = "new-path"
        rows["gates"].append(rows["invocation"].pop())
        self.assertEqual(preflight.assertion_delta(before, after),
                         {"added": ["corrected"], "removed": ["receipt"],
                          "changed": ["entry", "inspect", "no-other-edits", "no-workers"]})
        rows["claims"][0]["id"] = "entry"
        with self.assertRaises(preflight.Denied):
            preflight.assertion_delta(before, after)


if __name__ == "__main__":
    unittest.main()

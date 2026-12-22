"""Synthetic records only. example() is a complete, unapproved example input."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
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


if __name__ == "__main__":
    unittest.main()

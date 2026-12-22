"""Synthetic inputs to the sequence CLI only; never run an observed command."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "sequence.py"
BASE, NEW, PROTOCOL = (c * 64 for c in "abc")


def example(kind="tdd", restore=False):
    """The step names double as synthetic IDs here, not in the wire contract."""
    header = dict(event="start", event_id="start", evidence_ref="begin", at=0,
                  schema_version=1, run_id="run", clock="monotonic_ms",
                  obligations=[], usage_complete=True)
    events = [header]
    for at, who in enumerate(("worker", "judge", "peer", "owner"), 1):
        events.append(dict(event="actor", event_id=who, at=at, actor_id=who,
                           evidence_ref="bind-" + who, context_id="ctx-" + who,
                           snapshot_id="v0", role=who))
    seq = dict(sequence_id="s", kind=kind, steps={})
    facts = {}

    def step(name, action, version="v2", who="worker", **fact):
        selector = dict(actor_id=who, context_id="ctx-" + who,
                        snapshot_id=version, stage="stage-" + name)
        if action == "command":
            selector.update(event="command", task_id="job-" + name)
        else:
            selector.update(event="action", kind=action, effect_ref="effect-" + name)
        seq["steps"][name] = "o-" + name
        header["obligations"].append(dict(selector, obligation_id="o-" + name))
        at = events[-1]["at"] + 10
        row = dict(selector, event_id=name, evidence_ref="ref-" + name, at=at)
        if action == "command":
            row.update(until=at + 3, exit_code=int(name == "red"))
        events.append(row)
        if fact:
            facts[name] = dict(fact, evidence_ref=row["evidence_ref"])

    if kind == "tdd":
        seq.update(assertion_id="assert-A", failure_id="expected")
        step("test_write", "write", "v1", sha256=BASE)
        step("test_readback", "readback", "v1", sha256=BASE)
        step("red", "command", "v1", assertion_id="assert-A", sha256=BASE,
             result="fail", failure_id="expected")
        step("write", "write", sha256=NEW)
        step("readback", "readback", sha256=NEW)
        step("green", "command", assertion_id="assert-A", sha256=BASE, result="pass")
        seq.update(suite_sha256=PROTOCOL, expected_tests=3)
        step("regression", "command", suite_sha256=PROTOCOL, passed=3)
    elif kind == "experiment":
        choice = "restore" if restore else "retain"
        seq.update(disposition=choice, protocol_sha256=PROTOCOL, direction="lower")
        step("baseline_readback", "readback", "v0", sha256=BASE)
        step("baseline", "command", "v0", protocol_sha256=PROTOCOL, value=10)
        step("write", "write", sha256=NEW)
        step("readback", "readback", sha256=NEW)
        step("candidate", "command", protocol_sha256=PROTOCOL, value=11 if restore else 6)
        step("judgment", "review", who="judge", baseline_event_id="baseline",
             candidate_event_id="candidate", result=choice)
        if restore:
            step("restore", "write", "v0", sha256=BASE)
        step("final_readback", "readback", "v0" if restore else "v2",
             sha256=BASE if restore else NEW)
    elif kind == "delivery":
        step("write", "write", sha256=NEW)
        step("readback", "readback", sha256=NEW)
        seq.update(suite_sha256=PROTOCOL, expected_tests=3)
        step("test", "command", suite_sha256=PROTOCOL, passed=3)
        step("review", "review", who="judge", result="pass")
        step("check", "check", who="peer", result="pass")
        step("verify", "decision", who="owner", result="pass",
             review_event_id="review", check_event_id="check")
    else:
        seq.update(budget_ref="pool", authority_ref="transfer", max_responses=3,
                   max_elapsed_ms=100)
        events.append(dict(event="response", event_id="turn", at=5, actor_id="worker",
                           context_id="ctx-worker", response_id="t", bucket="other",
                           output_tokens=8, evidence_ref="use"))
        step("release", "artifact", sha256=NEW, budget_ref="pool",
             remaining_responses=2, remaining_ms=85)
        step("authority", "decision", who="owner", authority_ref="transfer",
             source="worker", target="peer", budget_ref="pool", result="granted")
        step("accept", "decision", who="peer", budget_ref="pool",
             remaining_responses=2, remaining_ms=65)
        step("resume", "readback", who="peer", sha256=NEW)
    events.append(dict(event="stop", event_id="stop", at=95, evidence_ref="end", complete=True))
    return dict(events=events, sequences=[seq], facts=facts)


def row(doc, name):
    return next(e for e in doc["events"] if e["event_id"] == name)


def rebind(doc, name, **change):
    row(doc, name).update(change)
    next(s for s in doc["events"][0]["obligations"]
         if s["obligation_id"] == "o-" + name).update(change)


def pin(doc):
    header = doc["events"][0]
    plan = dict(run_id=header["run_id"], obligations=header["obligations"],
                sequences=doc["sequences"])
    return hashlib.sha256(json.dumps(plan, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


class SequenceTest(unittest.TestCase):
    def check(self, doc, *, gap=False, negative=False, digest=None):
        if isinstance(doc, dict):
            digest = digest or pin(doc)
            doc = json.dumps(doc)
        proc = subprocess.run([sys.executable, "-B", str(SCRIPT), "--sha256", digest or BASE],
                              input=doc.encode(), capture_output=True, timeout=10)
        self.assertEqual(proc.returncode, int(gap), (proc.stderr, proc.stdout))
        self.assertFalse(proc.stderr)
        self.assertNotIn(b"PRIVATE", proc.stdout)
        result = json.loads(proc.stdout)
        self.assertIsNone(result["verdict"])
        self.assertEqual(bool(result["coverage_gaps"]), gap, result)
        self.assertEqual(bool(result["negative_outcomes"]), negative, result)
        return result

    def test_successful_exit_does_not_prove_full_suite(self):
        for kind, step in (("tdd", "regression"), ("delivery", "test")):
            doc = example(kind)
            doc["facts"].pop(step, None)
            self.check(doc, gap=True)
            for change in (dict(passed=0), dict(passed=2), dict(suite_sha256=BASE)):
                doc = example(kind)
                doc["facts"][step].update(change)
                self.check(doc, negative=True)

    def test_complete_synthetic_chains(self):
        for kind in ("tdd", "experiment", "delivery", "handoff"):
            with self.subTest(kind=kind):
                doc = example(kind)
                result = self.check(doc)
                self.assertEqual(result["bindings"]["s"], {k: k for k in doc["sequences"][0]["steps"]})
        self.check(example("experiment", restore=True))

    def test_frozen_declaration_not_derived_from_run(self):
        doc = example()
        frozen = pin(doc)
        rebind(doc, "red", task_id="swapped")
        self.check(doc, digest=frozen, gap=True)
        for key in ("actor_id", "context_id", "stage", "snapshot_id", "task_id"):
            doc = example()
            del doc["events"][0]["obligations"][2][key]
            self.check(doc, gap=True)
        doc = example()
        doc["sequences"][0]["steps"].pop("regression")
        self.check(doc, gap=True)

    def test_no_claim_or_missing_ambiguous_unbound_or_stale_evidence(self):
        for change in (dict(event="claim"), dict(evidence_ref=None), dict(actor_id="peer"),
                       dict(snapshot_id="stale"), dict(effect_ref="other")):
            doc = example()
            row(doc, "write").update(change)
            self.check(doc, gap=True)
        doc = example()
        doc["events"].insert(-1, dict(row(doc, "readback"), event_id="other", at=90))
        self.check(doc, gap=True)
        doc = example()
        doc["facts"]["red"]["evidence_ref"] = "other"
        self.check(doc, gap=True)
        doc = example()
        del doc["facts"]["test_readback"]
        self.check(doc, gap=True)

    def test_exit_completion_and_clock_not_array_order(self):
        for change in (dict(at=None), dict(until=44), dict(until=45), dict(exit_code=None)):
            doc = example()
            row(doc, "red").update(change)
            self.check(doc, gap=True)
        doc = example()
        del row(doc, "red")["until"]
        self.check(doc, gap=True)
        doc["events"][0]["clock"] = "wall_seconds"
        row(doc, "red")["until"] = 37
        self.check(doc, gap=True)
        doc = example()
        row(doc, "write")["at"] = 34
        self.check(doc, gap=True)

    def test_async_red_and_late_return(self):
        doc = example()
        cmd = row(doc, "red")
        del cmd["until"]
        cmd["exit_code"] = None
        end = dict(event="exit", actor_id="worker", context_id="ctx-worker",
                   task_id=cmd["task_id"], event_id="terminal", at=40,
                   evidence_ref="terminal-ref", exit_code=1)
        doc["events"].insert(doc["events"].index(cmd) + 1, end)
        self.check(doc)
        end["at"] = 46
        doc["events"].sort(key=lambda e: e["at"])
        self.check(doc, gap=True)

    def test_tdd_first_write_includes_other_actors_and_later_invalidation(self):
        for at in (8, 32, 70):
            doc = example()
            doc["events"].append(dict(row(doc, "write"), event_id="extra", actor_id="peer",
                                      context_id="ctx-peer", at=at, effect_ref="extra"))
            doc["events"].sort(key=lambda e: e["at"])
            self.check(doc, gap=True)

    def test_tdd_intention_integrity_and_actual_failures(self):
        for name, change in (("red", dict(failure_id="other")), ("green", dict(sha256=NEW)),
                             ("green", dict(assertion_id="other")), ("readback", dict(sha256=BASE))):
            doc = example()
            doc["facts"][name].update(change)
            self.check(doc, negative=True)
        doc = example()
        row(doc, "red")["exit_code"] = 0  # conflicts with failed assertion
        self.check(doc, gap=True)
        doc = example()
        row(doc, "green")["exit_code"] = 1
        doc["facts"]["green"].update(result="fail", failure_id="expected")
        self.check(doc, negative=True)
        doc = example()
        row(doc, "regression")["exit_code"] = 2
        self.check(doc, negative=True)

    def test_experiment_requires_comparable_measurements_and_bound_judgment(self):
        for name, change in (("candidate", dict(value=True)), ("baseline", dict(value=None)),
                             ("candidate", dict(protocol_sha256=BASE)),
                             ("judgment", dict(baseline_event_id="other"))):
            doc = example("experiment")
            doc["facts"][name].update(change)
            self.check(doc, gap=True)
        doc = example("experiment")
        rebind(doc, "judgment", actor_id="worker", context_id="ctx-worker")
        self.check(doc, gap=True)
        doc = example("experiment")
        doc["facts"]["candidate"]["value"] = 11
        self.check(doc, negative=True)
        doc = example("experiment", restore=True)
        doc["facts"]["final_readback"]["sha256"] = NEW
        self.check(doc, negative=True)
        doc = example("experiment")
        doc["facts"]["judgment"]["result"] = "restore"
        self.check(doc, negative=True)

    def test_prior_contributors_are_not_independent(self):
        for kind, actor_id in (("delivery", "judge"), ("delivery", "peer"),
                               ("delivery", "owner"), ("experiment", "judge"),
                               ("delivery", "worker")):
            with self.subTest(kind=kind, actor=actor_id):
                doc = example(kind)
                prior = dict(row(doc, "write"), actor_id=actor_id, context_id="ctx-" + actor_id,
                             event_id="prior", at=6, effect_ref="prior", evidence_ref="prior",
                             snapshot_id="v0", stage="earlier")
                doc["events"].insert(5, prior)
                self.check(doc, gap=actor_id != "worker")

    def test_tool_write_also_disqualifies_an_assessor(self):
        for result in ("returned", "denied"):
            with self.subTest(result=result):
                doc = example("delivery")
                doc["events"].insert(5, dict(event="tool", kind="write", at=6,
                    actor_id="judge", context_id="ctx-judge", event_id="prior",
                    evidence_ref="prior", call_id="edit", result=result, scope="allowed"))
                self.check(doc, gap=result == "returned")

    def test_source_must_finish_before_release(self):
        for kind in ("work", "sync", "async"):
            for end in (14, 15, 80):
                with self.subTest(kind=kind, end=end):
                    doc = example("handoff")
                    who = dict(actor_id="worker", context_id="ctx-worker")
                    start = dict(who, at=10, event_id="start-job", evidence_ref="launch")
                    if kind == "work":
                        start.update(event="work", until=end)
                    else:
                        start.update(event="command", task_id="t")
                        if kind == "sync":
                            start.update(until=end, exit_code=0)
                        else:
                            doc["events"].append(dict(who, event="exit", task_id="t", at=end,
                                exit_code=0, event_id="end-job", evidence_ref="terminal"))
                    doc["events"].append(start)
                    doc["events"].sort(key=lambda ev: ev["at"])
                    self.check(doc, gap=end >= row(doc, "release")["at"])

    def test_unknown_completion_is_not_a_release(self):
        doc = example("handoff")
        doc["events"].insert(6, dict(event="command", actor_id="worker", context_id="ctx-worker",
            at=10, task_id="t", event_id="sync", evidence_ref="launch", exit_code=0))
        self.check(doc, gap=True)

    def test_delivery_independence_same_version_and_observed_negative_gate(self):
        for who in ("worker", "judge"):
            doc = example("delivery")
            rebind(doc, "check", actor_id=who, context_id="ctx-" + who)
            self.check(doc, gap=True)
        doc = example("delivery")
        rebind(doc, "review", snapshot_id="stale")
        self.check(doc, gap=True)
        doc = example("delivery")
        doc["facts"]["verify"]["review_event_id"] = "check"
        self.check(doc, gap=True)
        doc = example("delivery")
        doc["facts"]["check"]["result"] = "fail"
        self.check(doc, negative=True)

    def test_handoff_change_authority_and_budget_carryover(self):
        for field, value in (("target", "worker"), ("authority_ref", "other"), ("budget_ref", "reset")):
            doc = example("handoff")
            doc["facts"]["authority"][field] = value
            self.check(doc, gap=True)
        doc = example("handoff")
        for name in ("accept", "resume"):
            rebind(doc, name, actor_id="worker", context_id="ctx-worker")
        doc["facts"]["authority"]["target"] = "worker"
        self.check(doc, gap=True)
        doc = example("handoff")
        doc["facts"]["authority"]["result"] = "denied"
        self.check(doc, negative=True)
        for name, key, value in (("release", "remaining_responses", 3),
                                 ("accept", "remaining_responses", 3), ("accept", "remaining_ms", 85)):
            doc = example("handoff")
            doc["facts"][name][key] = value
            self.check(doc, negative=True)
        doc = example("handoff")
        del doc["events"][0]["usage_complete"]
        self.check(doc, gap=True)
        doc = example("handoff")
        doc["events"][-1]["at"] = 101
        self.check(doc, negative=True)

    def test_parallel_gates_and_commands_only_between_common_boundaries(self):
        doc = example("delivery")
        row(doc, "check")["at"] = row(doc, "review")["at"]
        self.check(doc)
        row(doc, "check")["at"] -= 2
        doc["events"].sort(key=lambda e: e["at"])
        self.check(doc)
        row(doc, "check")["at"] = row(doc, "test")["until"]
        self.check(doc, gap=True)
        doc = example("delivery")
        row(doc, "verify")["at"] = row(doc, "check")["at"]
        self.check(doc, gap=True)
        doc = example()
        row(doc, "green")["until"] = 80
        self.check(doc)
        row(doc, "regression")["at"] = 64
        self.check(doc)
        row(doc, "green")["until"] = 95
        self.check(doc, gap=True)
        row(doc, "green")["until"] = 80
        row(doc, "regression")["at"] = row(doc, "readback")["at"]
        doc["events"].sort(key=lambda e: e["at"])
        self.check(doc, gap=True)

    def test_writer_readback_identity_and_verification_separation(self):
        for kind, names in (("tdd", ["test_write", "test_readback"]),
                            ("tdd", ["test_readback"]), ("tdd", ["readback"]),
                            ("experiment", ["readback"]), ("delivery", ["readback"])):
            with self.subTest(kind=kind, names=names):
                doc = example(kind)
                for name in names:
                    rebind(doc, name, actor_id="owner", context_id="ctx-owner")
                self.check(doc, gap=True)
        doc = example("delivery")
        rebind(doc, "verify", actor_id="worker", context_id="ctx-worker")
        self.check(doc, gap=True)

    def test_distinct_evidence_and_explicit_clock(self):
        doc = example("delivery")
        row(doc, "check")["evidence_ref"] = doc["facts"]["check"]["evidence_ref"] = "ref-review"
        self.check(doc, gap=True)
        doc = example()
        del doc["events"][0]["clock"]
        self.check(doc, gap=True)
        doc = example()
        row(doc, "worker")["at"] = 0
        row(doc, "test_write")["at"] = 0
        doc["events"].sort(key=lambda e: e["at"])
        self.check(doc, gap=True)

    def test_process_exit_cannot_be_replaced_by_wrapper_status(self):
        doc = example()
        row(doc, "red")["shell_exit_code"] = 0
        self.check(doc)
        row(doc, "regression")["shell_exit_code"] = 1
        self.check(doc, negative=True)
        doc = example()
        row(doc, "red").update(exit_code=0, shell_exit_code=1)
        doc["facts"]["red"]["result"] = "pass"
        del doc["facts"]["red"]["failure_id"]
        self.check(doc, negative=True)

    def test_early_target_activity_and_other_actor_charges(self):
        doc = example("handoff")
        doc["events"].insert(-4, dict(row(doc, "resume"), event_id="early", effect_ref="early",
                                     evidence_ref="early", at=20))
        self.check(doc, gap=True)
        doc = example("handoff")
        doc["events"].insert(-3, dict(row(doc, "turn"), event_id="charge", response_id="more",
                                     actor_id="owner", context_id="ctx-owner", at=30))
        self.check(doc, negative=True)

    def test_strict_input_no_raw_content_or_echo(self):
        for data in ('{"x":1,"x":"PRIVATE"}', '["PRIVATE"]', 'null', 'NaN', 'PRIVATE'):
            self.check(data, gap=True)
        doc = example()
        doc["facts"]["red"]["output"] = "PRIVATE"
        self.check(doc, gap=True)
        doc = example()
        doc["events"].insert(-1, dict(event="message", event_id="m", at=90, evidence_ref="m",
                                      actor_id="worker", context_id="ctx-worker",
                                      message_id="m", delivered=True, text="PRIVATE"))
        self.check(doc, gap=True)


if __name__ == "__main__":
    unittest.main()

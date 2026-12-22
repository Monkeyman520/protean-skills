"""Synthetic normalized observations only; no host commands are replayed."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "trace.py"
DIGEST = "a" * 64


def actor(name, role="worker"):
    return dict(event="actor", actor_id=name, context_id="ctx-" + name,
                role=role, snapshot_id="base")


def event(name, who="a", **fields):
    return dict(event=name, actor_id=who, context_id="ctx-" + who, **fields)


def stream(*events, **header):
    rows = [dict(event="start", schema_version=1, run_id="r", **header),
            actor("a"), *map(dict, events), dict(event="stop", at=100000, complete=True)]
    for i, row in enumerate(rows):
        row.setdefault("event_id", f"e{i}")
        row.setdefault("at", 0)
        row.setdefault("evidence_ref", f"ref{i}")
    return rows


def run(rows, expected=0):
    data = "".join((r if isinstance(r, str) else json.dumps(r)) + "\n" for r in rows)
    p = subprocess.run([sys.executable, "-B", str(SCRIPT)], input=data.encode(),
                       capture_output=True, timeout=10)
    assert p.returncode == expected, (p.returncode, p.stderr, p.stdout)
    assert not p.stderr
    result = json.loads(p.stdout)
    assert bool(result["coverage_gaps"]) == bool(expected)
    assert result["verdict"] is None
    return result


class TraceTest(unittest.TestCase):
    def test_unknown_is_not_measured_zero(self):
        unknown = run(stream())["metrics"]
        for field in ("turns", "output_tokens", "cost_buckets", "delivered_chars"):
            self.assertIsNone(unknown[field])
        zero = run(stream(usage_complete=True, messages_complete=True, buckets_complete=True))["metrics"]
        self.assertEqual(zero["turns"], 0)
        self.assertEqual(zero["delivered_chars"], 0)
        self.assertEqual(zero["cost_buckets"]["testing"], 0)
        self.assertEqual(zero["by_actor"]["a"]["output_tokens"], 0)

    def test_incomplete_and_conflicting_metrics(self):
        token = event("response", response_id="r", output_tokens=7, bucket="testing")
        partial = run(stream(token, usage_complete=False), 1)
        self.assertIsNone(partial["metrics"]["output_tokens"])
        self.assertIsNone(partial["metrics"]["by_actor"]["a"]["turns"])
        self.assertEqual(partial["coverage"]["usage"], "incomplete")
        conflict = run(stream(token, dict(token, output_tokens=3)), 1)
        self.assertEqual(conflict["coverage"]["usage"], "conflict")
        reported = run(stream(token, messages_complete=False, buckets_complete=False), 1)
        self.assertIsNone(reported["metrics"]["cost_buckets"])
        self.assertEqual(reported["metrics"]["output_tokens"], 7)
        token.pop("bucket")
        unassigned = run(stream(token), 1)
        self.assertIsNone(unassigned["metrics"]["cost_buckets"])
        self.assertEqual(unassigned["metrics"]["output_tokens"], 7)
        run(stream(usage_complete=1), 1)

    def test_missing_worker_usage_does_not_look_like_complete_accounting(self):
        token = event("response", response_id="r", output_tokens=7, bucket="testing")
        partial = run(stream(actor("b"), token), 1)
        self.assertEqual(partial["coverage"]["usage"], "incomplete")
        self.assertIsNone(partial["metrics"]["output_tokens"])
        self.assertIsNone(partial["metrics"]["by_actor"]["b"]["output_tokens"])
        complete = run(stream(actor("b"), token, usage_complete=True))
        self.assertEqual(complete["metrics"]["output_tokens"], 7)
        self.assertEqual(complete["metrics"]["by_actor"]["b"]["output_tokens"], 0)

    def test_actor_absence_and_length_only_messages(self):
        delivery = event("message", message_id="m", delivered=True, chars=18)
        trace = run(stream(actor("b"), delivery, delivery.copy()))
        self.assertEqual(trace["metrics"]["delivered_chars"], 18)
        self.assertIsNone(trace["metrics"]["by_actor"]["b"]["delivered_chars"])
        run(stream(dict(delivery, text="secret")), 1)
        run(stream(dict(delivery, chars=-1)), 1)

    def test_process_exit_not_shell_and_wall_time_not_monotonic(self):
        cmd = event("command", task_id="j", shell_exit_code=0, exit_code=1)
        result = run(stream(cmd, clock="monotonic_ms"))
        self.assertEqual(result["events"][2]["exit_code"], 1)
        self.assertEqual(result["events"][2]["shell_exit_code"], 0)
        run(stream(dict(cmd, exit_code=None)), 1)
        wall = run(stream(cmd, clock="wall_seconds"), 1)
        self.assertIsNone(wall["metrics"]["active_seconds"])
        self.assertIsNone(wall["metrics"]["overlap_seconds"])
        self.assertEqual(wall["coverage"]["timing"], "incomplete")
        run(stream(clock="other"), 1)

    def test_turns_deltas_mirrors_and_worker_charges(self):
        a = event("response", response_id="t", output_tokens=7, bucket="implementation")
        d = event("response", "b", response_id="t", delta_id="1", output_tokens=2,
                  bucket="testing", final=False)
        rows = stream(actor("b"), a, a.copy(), d, d.copy(),
                      dict(d, delta_id="2", output_tokens=4, final=True, duplicate_work=True))
        rows.insert(-1, rows[-2].copy())  # Same event ID as well as same delta.
        trace = run(rows)
        m = trace["metrics"]
        self.assertEqual(m["turns"], 2)
        self.assertEqual(m["output_tokens"], 13)
        self.assertEqual(m["by_actor"]["b"]["output_tokens"], 6)
        self.assertEqual(m["by_actor"]["b"]["cost_buckets"]["testing"], 6)
        self.assertEqual(m["cost_buckets"]["implementation"], 7)
        self.assertEqual(m["duplicate_output_tokens"], 4)
        self.assertEqual(len(trace["events"]), 9)
        responses = [e for e in trace["events"] if e["event"] == "response"]
        self.assertEqual([e["output_tokens_delta"] for e in responses], [7, 0, 2, 0, 4])
        self.assertEqual([e["turns_delta"] for e in responses], [1, 0, 1, 0, 0])

    def test_missing_conflicting_and_unfinished_usage(self):
        a = event("response", response_id="t", output_tokens=7, bucket="other")
        for rows in ([a, dict(a, output_tokens=9)], [dict(a, output_tokens=None)],
                     [dict(a, delta_id="x", final=False)], [dict(a, bucket=None)],
                     [a, dict(a, delta_id="d", final=True)]):
            with self.subTest(rows=rows):
                self.assertIsNone(run(stream(*rows), 1)["metrics"]["output_tokens"])

    def test_delivery_counts_normalized_code_points_and_actual_resends(self):
        msg = event("message", delivered=True, message_id="m", text="秘密\r\n😀e\u0301\r")
        trace = run(stream(msg, msg.copy(), dict(msg, message_id="again"),
                           event("message", message_id="tool", delivered=False)))
        self.assertEqual(trace["metrics"]["delivered_chars"], 14)
        self.assertNotIn("秘密", json.dumps(trace, ensure_ascii=False))
        messages = [e for e in trace["events"] if e["event"] == "message"]
        self.assertEqual([e["delivered_chars_delta"] for e in messages], [7, 0, 7, 0])
        conflict = dict(msg, message_id="m", text="another")
        self.assertIsNone(run(stream(msg, conflict), 1)["metrics"]["delivered_chars"])

    def test_duration_only_matters_for_possible_wait_deductions(self):
        wait = dict(event="wait", reason="user", at=2000, until=8000)
        sync = event("command", task_id="sync", at=4000, exit_code=1, shell_exit_code=0)
        start = event("command", task_id="async", at=1000)
        end = event("exit", task_id="async", at=9000, exit_code=0)
        covered = run(stream(start, wait, sync, end))
        self.assertEqual(covered["metrics"]["active_seconds"], 100)
        self.assertEqual(covered["events"][4]["exit_code"], 1)
        after = run(stream(wait, dict(sync, at=8000)))
        self.assertEqual(after["metrics"]["active_seconds"], 94)
        partial = run(stream(start, wait, sync, dict(end, at=5000)), 1)
        self.assertIsNone(partial["metrics"]["active_seconds"])
        self.assertIn({"code": "unknown_command_duration"}, partial["coverage_gaps"])

    def test_unknown_duration_preserves_wave_overlap(self):
        trace = run(stream(actor("b"), dict(event="wait", reason="user", until=20000),
                           event("command", task_id="sync", at=1000, exit_code=0),
                           event("work", at=30000, until=40000, wave_id="w"),
                           event("work", "b", at=35000, until=45000, wave_id="w"),
                           waves={"w": ["a", "b"]}), 1)
        self.assertEqual(trace["metrics"]["overlap_seconds"], {"w": 5})
        self.assertIsNone(trace["metrics"]["active_seconds"])

    def test_bucket_gap_survives_absent_usage(self):
        trace = run(stream(buckets_complete=False), 1)
        self.assertEqual(trace["coverage"]["usage"], "unknown")
        self.assertEqual(trace["coverage"]["buckets"], "incomplete")
        self.assertIsNone(trace["metrics"]["cost_buckets"])
        self.assertEqual(run(stream())["coverage"]["buckets"], "unknown")

    def test_same_tick_callback_bounds_the_command(self):
        rows = stream(dict(event="wait", reason="user", until=8000),
                      event("command", task_id="x", at=4000),
                      event("exit", task_id="x", at=4000, exit_code=0))
        self.assertEqual(run(rows)["metrics"]["active_seconds"], 92)

    def test_only_evidenced_external_wait_minus_union_of_active_work(self):
        wait = dict(event="wait", reason="user", until=10000)
        rows = stream(wait, dict(wait, at=5000, until=20000, reason="reference"),
                      event("work", at=7000, until=12000),
                      event("work", at=9000, until=13000))
        self.assertEqual(run(rows)["metrics"]["active_seconds"], 86)
        self.assertEqual(run(stream())["metrics"]["active_seconds"], 100)
        for bad in (dict(wait, evidence_ref=None), dict(wait, reason="idle"),
                    dict(wait, until=0), dict(wait, until=100001)):
            self.assertIsNone(run(stream(bad), 1)["metrics"]["active_seconds"])

    def test_positive_overlap_scoped_to_named_actors_and_wave(self):
        rows = stream(actor("b"), actor("c"),
                      event("work", "c", wave_id="w", until=50000),
                      event("work", wave_id="w", until=5000),
                      event("work", "b", wave_id="other", until=5000),
                      event("work", at=1000, wave_id="w", until=4000),
                      event("work", "b", at=2500, wave_id="w", until=9000),
                      waves={"w": ["a", "b"]})
        self.assertEqual(run(rows)["metrics"]["overlap_seconds"], {"w": 2.5})
        rows[-2]["at"] = 5000
        self.assertEqual(run(rows)["metrics"]["overlap_seconds"], {"w": 0})
        rows[-2]["wave_id"] = "other"
        self.assertIsNone(run(rows, 1)["metrics"]["overlap_seconds"]["w"])

    def test_command_execution_restored_during_wait_but_not_wave_proof(self):
        rows = stream(actor("b"), dict(event="wait", reason="coordinator", until=20000),
                      event("command", "b", handle="j", at=2000),
                      event("work", at=3000, until=6000, wave_id="w"),
                      event("exit", "b", handle="j", at=12000, exit_code=0),
                      waves={"w": ["a", "b"]})
        metrics = run(rows, 1)["metrics"]
        self.assertEqual(metrics["active_seconds"], 90)
        self.assertIsNone(metrics["overlap_seconds"]["w"])

    def test_direct_command_cannot_stand_in_for_a_binding_or_two_tasks(self):
        cmd = event("command", task_id="x", skill="s", exit_code=0)
        named = dict(obligation_id="invoke", event="command", skill="s")
        run(stream(cmd, obligations=[named]), 1)
        selectors = [dict(obligation_id=t, event="command", task_id=t) for t in ["x", "y"]]
        trace = run(stream(cmd, obligations=selectors), 1)
        self.assertEqual([o["event_ids"] for o in trace["obligations"]], [["e2"], []])

    def test_sync_interval_and_inconsistent_usage(self):
        wait = dict(event="wait", reason="user", until=20000)
        cmd = event("command", at=1000, task_id="x", exit_code=0)
        self.assertIsNone(run(stream(wait, cmd), 1)["metrics"]["active_seconds"])
        trace = run(stream(wait, dict(cmd, until=16000)))
        self.assertEqual(trace["metrics"]["active_seconds"], 95)
        token = event("response", response_id="t", output_tokens=7, bucket="other")
        bad = run(stream(token, dict(token, output_tokens=9)), 1)
        self.assertNotIn("turns_delta", bad["events"][2])

    def test_frozen_command_selector_requires_known_matching_exit(self):
        header = dict(obligations=[dict(obligation_id="o", event="command", exit_code=0)])
        cmd = event("command", task_id="j")
        for code in (1, None):
            trace = run(stream(dict(cmd, exit_code=code), **header), 1)
            self.assertEqual(trace["obligations"][0]["event_ids"], [])
        trace = run(stream(cmd, event("exit", task_id="j", exit_code=0), **header))
        self.assertEqual(trace["obligations"][0]["event_ids"], ["e2"])

    def test_pending_exit_is_not_a_second_result(self):
        cmd = event("command", task_id="task-1", exit_code=None)
        done = event("exit", task_id="task-1", exit_code=0)
        self.assertEqual(run(stream(cmd, done))["events"][2]["exit_code"], 0)

    def test_async_scope_and_direct_commands(self):
        cmd = event("command", task_id="job", handle="h", skill="s")
        trace = run(stream(actor("b"), cmd, event("command", "b", task_id="job"),
                           event("exit", "b", task_id="job", exit_code=1),
                           event("exit", handle="h", exit_code=0),
                           event("command", task_id="sync", exit_code=2)))
        commands = [e for e in trace["events"] if e["event"] == "command"]
        self.assertEqual([c["exit_code"] for c in commands], [0, 1, 2])
        self.assertEqual(commands[0]["exit_event_id"], "e6")
        self.assertNotIn("load_event_id", commands[0])

    def test_never_promote_ambiguous_or_unknown_exit(self):
        cmd = event("command", task_id="j", handle="h")
        ok = event("exit", task_id="j", exit_code=0)
        for tail in ([], [dict(ok, exit_code=None)], [dict(ok, exit_code=False)],
                     [dict(ok, handle="wrong")], [ok, dict(ok, exit_code=1)],
                     [dict(cmd, event_id="second"), ok], [dict(ok, actor_id="b", context_id="ctx-b")],
                     [event("command", task_id="k", handle="z"), dict(ok, handle="z")]):
            with self.subTest(tail=tail):
                trace = run(stream(actor("b"), cmd, *tail), 1)
                for row in trace["events"]:
                    if row["event"] == "command":
                        self.assertIsNone(row.get("exit_code"))

    def test_bound_action_not_load_claim_or_direct_command(self):
        load = event("load", skill="s", definition_sha256=DIGEST)
        action = event("action", skill="s", definition_sha256=DIGEST, kind="check",
                       stage="test", snapshot_id="v2", effect_ref="r2")
        obligation = dict(obligation_id="o", event="action", actor_id="a", role="worker",
                          snapshot_id="v2", skill="s", definition_sha256=DIGEST, kind="check")
        header = dict(obligations=[obligation])
        trace = run(stream(load, action, **header))
        self.assertEqual(trace["events"][-2]["load_event_id"], "e2")
        self.assertEqual(trace["obligations"][0]["event_ids"], ["e3"])
        for observations in ([load], [load, dict(action, event="claim")],
                             [load, event("command", skill="s", task_id="x", exit_code=0)],
                             [action, load], [load, dict(action, snapshot_id="old")],
                             [load, dict(action, definition_sha256="b"*64)],
                             [load, dict(action, context_id="elsewhere")],
                             [actor("b"), dict(load, actor_id="b", context_id="ctx-b"), action],
                             [load, dict(action, effect_ref=None)]):
            result = run(stream(*observations, **header), 1)
            self.assertEqual(result["obligations"][0]["event_ids"], [])

    def test_missing_or_contradictory_identity(self):
        for obs in (actor("a", "reviewer"), dict(actor("b"), context_id="ctx-a"),
                    event("work", "b", until=30), dict(actor("b"), role=None)):
            run(stream(obs), 1)

    def test_access_audit_and_tool_identity(self):
        read = event("tool", call_id="i1", kind="read", scope="allowed", result="returned")
        restricted = dict(read, call_id="i2", scope="global_skill", result="denied")
        trace = run(stream(read, restricted, tools_complete=True), 1)
        self.assertEqual(trace["metrics"]["tool_calls"], 2)
        self.assertEqual(trace["metrics"]["denied_calls"], 1)
        self.assertEqual(trace["metrics"]["global_skill_reads"], 0)
        self.assertEqual(trace["metrics"]["outside_attempts"], 1)
        self.assertIsNone(run(stream())["metrics"]["tool_calls"])
        run(stream(read, read.copy(), tools_complete=True), 1)
        trace = run(stream(dict(restricted, result="returned"), tools_complete=True), 1)
        self.assertEqual(trace["metrics"]["global_skill_reads"], 1)
        self.assertEqual(trace["metrics"]["out_of_allowlist_reads"], 1)

    def test_invalid_parent_identity(self):
        run(stream(dict(actor("b"), parent_id="b")), 1)
        run(stream(dict(actor("b"), parent_id="missing")), 1)

    def test_bad_input_closed_and_redacted(self):
        for rows in ([], ["not-json PRIVATE"], ['{"event":"start","event":"stop"}'],
                     stream()[:-1], stream(dict(event="PRIVATE")),
                     stream(event("claim", raw_text="PRIVATE")),
                     stream(event("claim", event_id="e1")),
                     stream(event("work", at=500, until=700), event("claim", at=200))):
            result = run(rows, 1)
            self.assertNotIn("PRIVATE", json.dumps(result))
            self.assertIsNone(result["metrics"]["turns"])


if __name__ == "__main__":
    unittest.main()

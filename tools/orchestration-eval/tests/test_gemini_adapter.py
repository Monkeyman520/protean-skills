"""Synthetic sanitized Gemini exports only. Exercise both stdin/stdout boundaries."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
ADAPTER = ROOT / "adapters" / "gemini.py"
TRACE = ROOT / "trace.py"


def event(name, who="a", **fields):
    return dict(event=name, actor_id=who, context_id="ctx-" + who, **fields)


def stream(*events, **header):
    rows = [dict(event="start", schema_version=1, run_id="example", **header),
            event("actor", role="owner", snapshot_id="v1"),
            *map(dict, events), dict(event="stop", complete=True, at=9000)]
    for i, row in enumerate(rows):
        row.setdefault("at", 1000)
        row.setdefault("event_id", f"e{i}")
        row.setdefault("evidence_ref", f"r{i}")
    return rows


def encode(rows):
    return b"".join(json.dumps(r).encode() + b"\n" for r in rows)


def run(script, data):
    return subprocess.run([sys.executable, "-B", str(script)], input=data,
                          capture_output=True, timeout=10)


class GeminiTest(unittest.TestCase):
    def convert(self, rows, status=0):
        result = run(ADAPTER, encode(rows))
        self.assertEqual(result.returncode, status, result.stderr)
        if not status:
            self.assertFalse(result.stderr)
        wire = [json.loads(line) for line in result.stdout.splitlines()]
        reduced = run(TRACE, result.stdout)
        self.assertEqual(reduced.returncode, status, reduced.stderr)
        return wire, json.loads(reduced.stdout)

    def reject(self, data):
        result = run(ADAPTER, data)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, b"")
        self.assertEqual(result.stderr.strip(), b"unverified: invalid Gemini export")

    def test_simultaneous_reverse_callbacks_scoped_to_actor_and_context(self):
        rows = stream(event("actor", "b", role="worker", parent_id="a", snapshot_id="v1"),
                      event("launch", call_id="c", task_id="t", handle="h"),
                      event("launch", call_id="c2", task_id="t2"),
                      event("launch", "b", call_id="c", task_id="t", handle="h"),
                      event("completion", "b", at=4000, handle="h", process_exit_code=2),
                      event("completion", at=4000, task_id="t2", process_exit_code=0),
                      event("completion", at=4000, call_id="c", process_exit_code=1,
                            shell_exit_code=0))
        wire, trace = self.convert(rows)
        self.assertEqual([r["at"] for r in wire], [r["at"] for r in rows])
        self.assertEqual(wire[-2]["exit_code"], 1)
        self.assertEqual(wire[-2]["shell_exit_code"], 0)
        self.assertEqual(wire[-2]["evidence_ref"], "r8")
        commands = [r for r in trace["events"] if r["event"] == "command"]
        self.assertEqual([(r["exit_event_id"], r["exit_code"]) for r in commands],
                         [("e8", 1), ("e7", 0), ("e6", 2)])

    def test_typed_call_only_and_synchronous_process_status(self):
        rows = stream(event("launch", call_id="x", shell_exit_code=0),
                      event("launch", task_id="x", process_exit_code=1, shell_exit_code=0,
                            stage="red", until=2000),
                      event("completion", call_id="x", process_exit_code=3, at=3000))
        wire, trace = self.convert(rows)
        self.assertEqual(wire[2]["task_id"], "call:x")
        self.assertIsNone(wire[2].get("exit_code"))
        self.assertEqual(trace["events"][2]["exit_code"], 3)
        self.assertEqual((wire[3]["exit_code"], wire[3]["shell_exit_code"]), (1, 0))
        self.assertEqual(wire[3]["until"], 2000)

    def test_no_guess_for_missing_conflicting_or_reused_aliases_and_status(self):
        launch = event("launch", call_id="c", handle="h", task_id="t")
        done = event("completion", call_id="c", process_exit_code=0)
        other = event("launch", task_id="u", handle="k", process_exit_code=1)
        for tail in ([], [event("completion", call_id="c", shell_exit_code=0)],
                     [dict(done, process_exit_code=None)], [dict(done, process_exit_code=False)],
                     [dict(done, shell_exit_code=True)], [dict(done, exit_code=0)],
                     [dict(done, context_id="ctx-b")], [dict(done, call_id="C")],
                     [dict(done, task_id="unknown")], [dict(done, handle="k"), other],
                     [other, event("completion", task_id="t", handle="k", process_exit_code=0)],
                     [done, dict(done, process_exit_code=1)], [done, done],
                     [done, dict(other, call_id="c")], [done, dict(other, handle="h")],
                     [done, dict(other, task_id="t")]):
            with self.subTest(tail=tail):
                self.reject(encode(stream(launch, *tail)))
        self.reject(encode(stream(done, launch)))
        self.reject(encode(stream(event("launch", call_id="x"),
                                  event("completion", task_id="call:x", process_exit_code=0))))
        self.reject(encode(stream(event("launch", handle="h", shell_exit_code=0))))

    def test_mirrors_must_match_before_dropping_call_id(self):
        rows = stream(event("launch", task_id="t", call_id="x"),
                      event("completion", call_id="x", process_exit_code=0))
        rows.insert(3, rows[2].copy())
        wire, _ = self.convert(rows)
        self.assertEqual([r["event"] for r in wire],
                         ["start", "actor", "command", "exit", "stop"])
        rows[3]["call_id"] = "y"
        self.reject(encode(rows))

    def test_usage_lengths_load_action_and_tools_round_trip(self):
        digest = "a" * 64
        usage = event("usage", response_id="turn", output_tokens=5, bucket="testing")
        message = event("message", message_id="m", delivered=True, chars=7)
        rows = stream(event("load", skill="check", definition_sha256=digest),
                      event("action", kind="check", skill="check", definition_sha256=digest,
                            snapshot_id="v1", stage="red", effect_ref="effect"),
                      event("tool", kind="read", call_id="r", scope="allowed", result="returned"),
                      usage, dict(usage, event="response"), message, message,
                      event("work", until=2000), dict(event="wait", reason="user", until=3000),
                      tools_complete=True, clock="monotonic_ms")
        wire, trace = self.convert(rows)
        self.assertEqual(wire[5]["event"], "response")
        self.assertEqual(wire[7], rows[7])
        self.assertEqual(trace["events"][3]["load_event_id"], "e2")
        metrics = trace["metrics"]
        self.assertEqual((metrics["turns"], metrics["output_tokens"], metrics["delivered_chars"],
                          metrics["tool_calls"], metrics["active_seconds"]), (1, 5, 7, 1, 7))

    def test_duration_gap_keeps_unambiguous_process_evidence(self):
        rows = stream(dict(event="wait", reason="user", until=7000),
                      event("launch", at=2000, task_id="x", process_exit_code=1, shell_exit_code=0))
        wire, trace = self.convert(rows, status=1)
        self.assertEqual(len(wire), len(rows))
        self.assertEqual((wire[3]["exit_code"], wire[3]["shell_exit_code"]), (1, 0))
        self.assertIsNone(trace["metrics"]["active_seconds"])
        self.assertEqual(trace["coverage_gaps"], [{"code": "unknown_command_duration"}])
        self.reject(encode(stream(*rows[2:3], rows[3], event("launch", at=3000, task_id="y"))))

    def test_wall_clock_does_not_hide_out_of_bounds_intervals(self):
        self.reject(encode(stream(event("work", until=9001), clock="wall_seconds")))

    def test_coverage_and_clock_are_not_inferred(self):
        wire, trace = self.convert(stream(event("usage", response_id="t", output_tokens=2)),
                                   status=1)
        self.assertNotIn("bucket", wire[2])
        self.assertIsNone(trace["metrics"]["cost_buckets"])
        self.assertNotIn("messages_complete", wire[0])
        self.assertIsNone(trace["metrics"]["delivered_chars"])
        _, trace = self.convert(stream(usage_complete=True, messages_complete=True,
                                       buckets_complete=True))
        self.assertEqual(trace["metrics"]["output_tokens"], 0)
        self.assertEqual(trace["metrics"]["delivered_chars"], 0)
        for header in (dict(clock="wall_seconds"), dict(usage_complete=False),
                       dict(messages_complete=False), dict(buckets_complete=False)):
            rows = stream(**header)
            wire, trace = self.convert(rows, status=1)
            self.assertEqual(wire, rows)
            self.assertTrue(trace["coverage_gaps"])

    def test_reject_malformed_private_and_incomplete_without_partial_output(self):
        usage = event("usage", response_id="id", output_tokens=3, bucket="other")
        message = event("message", message_id="m", delivered=True)
        for bad in (dict(message, text="private"), dict(message, chars=2, text="ok"),
                    dict(message, chars=-1), dict(message, chars=True), message,
                    dict(usage, bucket=None), dict(usage, delta_id="d", final=False),
                    dict(usage, context_id="wrong"), dict(usage, evidence_ref="/private"),
                    event("launch", call_id="x", command="private", process_exit_code=0),
                    event("completion", stdout="private"), event("transcript", body="private"),
                    event("command", task_id="x", exit_code=0), event("private")):
            with self.subTest(bad=bad):
                self.reject(encode(stream(bad)))
        rows = stream(usage)
        for data in (b"", encode(rows[:-1]), encode(rows) + b"private\xff",
                     encode(rows) + b'{"private":0,"private":1}\n', encode(rows) + b"[]\n",
                     encode(stream(usage, dict(usage, output_tokens=4))),
                     encode(stream(usage, dict(usage, at=0))), encode(stream(clock="private")),
                     encode(rows).replace(b'"at": 1000,', b"", 1),
                     encode(rows).replace(b'"at": 1000,', b'"at": 1000, "at": 1000,', 1)):
            with self.subTest(data=data):
                self.reject(data)

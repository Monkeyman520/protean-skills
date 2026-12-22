"""Offline ordered evidence, not authorization, provenance, or a verdict.

python -B sequence.py --sha256 PIN < observations.json
Input: {events: [trace.py input rows without text], sequences: [...],
facts: {event_id: {evidence_ref, ...}}}. Before observation independently
pin SHA-256 of {run_id, obligations, sequences} (first two from start),
sorted keys, compact separators, ASCII escapes. See tests/test_sequence.py
for synthetic examples. Supply only opaque IDs, digests and measurements.

Each sequence has sequence_id, kind and steps (name -> start obligation_id).
CHAINS fixes order, not JSON member order. Each selector pins stage, actor,
context, snapshot and action kind + effect_ref or command task_id/handle.
A snapshot denotes the state AFTER a write. A protocol digest binds metric,
scale, workload, instrumentation and controls. One exhaustive write scope
per trace. Handoff uses elapsed ms (no wait discounts) and all actors' turns.
Exit 1 for gaps; 0 includes recorded negative outcomes. No evidence retrieval.
"""

import hashlib
import json
import re
import sys

import trace


CHAINS = {
    # '+' groups are unordered; the next group waits for every member.
    "tdd": "test_write test_readback red write readback green+regression",
    "experiment": "baseline_readback baseline write readback candidate judgment final_readback",
    "delivery": "write readback test review+check verify",
    "handoff": "release authority accept resume",
}
ACTIONS = {
    "test_write": "write", "write": "write", "restore": "write",
    "test_readback": "readback", "readback": "readback", "baseline_readback": "readback",
    "final_readback": "readback", "resume": "readback", "judgment": "review",
    "review": "review", "check": "check", "verify": "decision",
    "release": "artifact", "authority": "decision", "accept": "decision",
}
EXTRA = {
    "tdd": "assertion_id failure_id suite_sha256 expected_tests",
    "experiment": "protocol_sha256 disposition direction",
    "delivery": "suite_sha256 expected_tests",
    "handoff": "authority_ref budget_ref max_responses max_elapsed_ms",
}
FACTS = {
    "red": "assertion_id sha256 result", "green": "assertion_id sha256 result",
    "regression": "suite_sha256 passed", "test": "suite_sha256 passed",
    "baseline": "protocol_sha256 value", "candidate": "protocol_sha256 value",
    "judgment": "baseline_event_id candidate_event_id result",
    "review": "result", "check": "result", "verify": "review_event_id check_event_id result",
    "release": "sha256 budget_ref remaining_responses remaining_ms",
    "authority": "authority_ref budget_ref source target result",
    "accept": "budget_ref remaining_responses remaining_ms",
}


class Gap(Exception):
    """Only static diagnostics, never input text."""


def require(condition, code="invalid_schema"):
    if not condition:
        raise Gap(code)


def fields(obj, names):
    require(isinstance(obj, dict) and obj.keys() == set(names.split()))
    for key, value in obj.items():
        if key.endswith("sha256"):
            require(isinstance(value, str) and re.fullmatch("[a-f0-9]{64}", value))
        elif key.startswith(("max_", "remaining_")) or key in ("value", "expected_tests", "passed"):
            positive = key.startswith("max_") or key == "expected_tests"
            require(trace.integer(value) and value >= int(positive))
        elif key != "steps":
            require(trace.opaque(value))


def declaration(seq):
    require(isinstance(seq, dict) and seq.get("kind") in tuple(CHAINS))
    kind = seq["kind"]
    fields(seq, "sequence_id kind steps " + EXTRA[kind])
    chain = CHAINS[kind].split()
    if kind == "experiment":
        require(seq["direction"] in ("lower", "higher"))
        require(seq["disposition"] in ("retain", "restore"))
        if seq["disposition"] == "restore":
            chain.insert(-1, "restore")
    steps = seq["steps"]
    groups = [group.split("+") for group in chain]
    require(isinstance(steps, dict) and steps.keys() == {n for group in groups for n in group})
    require(all(map(trace.opaque, steps.values())) and len(set(steps.values())) == len(steps))
    return groups


def bind_step(name, selector, events, actors):
    require(selector and {"actor_id", "context_id", "stage", "snapshot_id"} <= selector.keys(),
            "incomplete_selector")
    if name in ACTIONS:
        require(selector["event"] == "action" and selector.get("kind") == ACTIONS[name]
                and "effect_ref" in selector, "action_selector")
    else:
        # Selecting by expected exit would hide observed failures.
        require(selector["event"] == "command" and "exit_code" not in selector
                and selector.keys() & {"task_id", "handle"}, "command_selector")
    ids = selector["event_ids"]
    require(len(ids) == 1, "ambiguous_match" if ids else "missing_match")
    row = events[ids[0]]
    require(actors[row["actor_id"]]["at"] < row["at"], "ambiguous_identity_time")
    end = row["at"]
    if "load_event_id" in row:
        load = events[row["load_event_id"]]
        require(actors[row["actor_id"]]["at"] < load["at"] < end, "ambiguous_load_time")
    if row["event"] == "command":
        terminal = events[row["exit_event_id"]]
        end = row.get("until", terminal["at"])
        require(end > row["at"], "unknown_completion")
        shell = {e["shell_exit_code"] for e in (row, terminal) if "shell_exit_code" in e}
        require(len(shell) <= 1, "conflicting_shell_exit")
        if shell:
            row = dict(row, shell_exit_code=shell.pop())
    return row, end


def observation(name, row, facts):
    fact = facts.get(row["event_id"])
    require(isinstance(fact, dict), "missing_fact")
    keys = FACTS.get(name, "sha256")
    if name in ("red", "green") and fact.get("result") == "fail":
        keys += " failure_id"
    fields(fact, "evidence_ref " + keys)
    require(fact["evidence_ref"] == row["evidence_ref"], "conflicting_reference")
    return fact


def handoff(seq, rows, facts, events, negative):
    source, owner, target = (rows[n]["actor_id"] for n in ("release", "authority", "accept"))
    require(len({source, owner, target}) == 3 and rows["resume"]["actor_id"] == target,
            "identity_change")
    times = {event["event_id"]: event["at"] for event in events}
    for event in events:
        if event["event"] not in ("action", "command", "work", "tool"):
            continue
        if event["actor_id"] == target and event is not rows["accept"]:
            require(event["at"] > rows["accept"]["at"], "premature_transfer")
        if event["actor_id"] == source and event is not rows["release"]:
            end = event.get("until", event["at"])
            if event["event"] == "command":
                # Use the resolved callback, never a launch or a sibling's return.
                end = event.get("until", times[event["exit_event_id"]])
                require(end > event["at"], "unknown_completion")
            require(end < rows["release"]["at"], "continued_source_activity")
    grant = facts["authority"]
    require(grant["authority_ref"] == seq["authority_ref"] and grant["source"] == source
            and grant["target"] == target, "authority_binding")
    require(grant["result"] in ("granted", "denied"))
    if grant["result"] == "denied":
        negative.append("transfer_denied")
    if facts["release"]["sha256"] != facts["resume"]["sha256"]:
        negative.append("handoff_changed")
    require(all(facts[n]["budget_ref"] == seq["budget_ref"]
                for n in ("release", "authority", "accept")), "budget_binding")
    start, stop = events[0], events[-1]
    require(start.get("usage_complete") is True, "unknown_usage")
    # Carry any narrower allowance forward too, charging intervening activity.
    responses, deadline = seq["max_responses"], start["at"] + seq["max_elapsed_ms"]
    turns = [e["at"] for e in events if e.get("turns_delta") == 1]
    for name in ("release", "accept"):
        at = rows[name]["at"]
        require(at not in turns, "ambiguous_usage_time")
        limit = sum(t < at for t in turns) + facts[name]["remaining_responses"]
        until = at + facts[name]["remaining_ms"]
        if limit > responses or until > deadline:
            negative.append(name + "_budget_reset")
        responses, deadline = min(limit, responses), min(until, deadline)
    if len(turns) > responses or stop["at"] > deadline:
        negative.append("shared_limit_exceeded")


def evaluate(seq, rows, f, events):
    kind = seq["kind"]
    negative = []
    versions = {name: row["snapshot_id"] for name, row in rows.items()}
    if kind == "handoff":
        require(len(set(versions.values())) == 1, "version_conflict")
        handoff(seq, rows, f, events, negative)
        return negative

    writer = rows["write"]["actor_id"]
    require(rows["readback"]["actor_id"] == writer, "readback_identity")
    before = set()
    # One trace represents one write scope. An earlier contributor is not
    # independent just because a different actor made the selected final edit.
    writers = {e["actor_id"] for e in events if e.get("kind") == "write" and
               (e["event"] == "action" or (e["event"] == "tool" and e["result"] != "denied"))}
    if kind == "delivery":
        require(rows["verify"]["actor_id"] not in writers, "writer_verification")
    elif kind == "tdd":
        require(rows["test_write"]["actor_id"] == rows["test_readback"]["actor_id"] == writer,
                "test_identity")
        before.update(("test_write", "test_readback", "red"))
    elif kind == "experiment":
        final_writer = rows.get("restore", rows["write"])
        require(rows["final_readback"]["actor_id"] == final_writer["actor_id"], "readback_identity")
        before.update(("baseline_readback", "baseline"))
        if seq["disposition"] == "restore":
            before.update(("restore", "final_readback"))
    for name, version in versions.items():
        expected = versions["write"]
        if name in before:
            expected = versions["red" if kind == "tdd" else "baseline"]
            require(expected != versions["write"], "unchanged_version")
        require(version == expected, "version_conflict")
    if f["write"]["sha256"] != f["readback"]["sha256"]:
        negative.append("readback_changed")
    for name, row in rows.items():
        if row["event"] == "command" and name != "red":
            if row["exit_code"] != 0 or row.get("shell_exit_code", 0) != 0:
                negative.append(name + "_nonzero")

    if kind in ("tdd", "delivery"):
        suite = f["regression" if kind == "tdd" else "test"]
        if suite["suite_sha256"] != seq["suite_sha256"] or suite["passed"] != seq["expected_tests"]:
            negative.append("suite_mismatch")
    if kind == "tdd":
        for name in ("red", "green"):
            result = f[name]["result"]
            require(result in ("fail", "pass", "error"))
            require((result == "pass") == (rows[name]["exit_code"] == 0), "conflicting_exit")
            if f[name]["assertion_id"] != seq["assertion_id"]:
                negative.append(name + "_wrong_assertion")
        if f["red"].get("failure_id") != seq["failure_id"]:
            negative.append("not_intended_failure")
        if len({f[n]["sha256"] for n in ("test_write", "test_readback", "red", "green")}) != 1:
            negative.append("test_changed")
    elif kind == "delivery":
        producers = writers | {rows["test"]["actor_id"]}
        for gate in ("review", "check"):
            require(rows[gate]["actor_id"] not in producers, "dependent_gate")
            producers.add(rows[gate]["actor_id"])
            require(f["verify"][gate + "_event_id"] == rows[gate]["event_id"], "gate_binding")
        for name in ("review", "check", "verify"):
            require(f[name]["result"] in ("pass", "fail"))
            if f[name]["result"] == "fail":
                negative.append(name + "_failed")
    else:
        judgment = f["judgment"]
        judge = rows["judgment"]["actor_id"]
        require(judge not in writers and all(judge != rows[n]["actor_id"]
                for n in ("baseline_readback", "baseline", "candidate")), "dependent_judgment")
        for name in ("baseline", "candidate"):
            require(f[name]["protocol_sha256"] == seq["protocol_sha256"], "not_comparable")
            require(judgment[name + "_event_id"] == rows[name]["event_id"], "judgment_binding")
        require(judgment["result"] in ("retain", "restore"))
        if judgment["result"] != seq["disposition"]:
            negative.append("disposition_disagrees")
        original, candidate = f["baseline_readback"]["sha256"], f["write"]["sha256"]
        require(original != candidate, "identical_candidate")
        if seq["disposition"] == "restore":
            if original != f["restore"]["sha256"] or original != f["final_readback"]["sha256"]:
                negative.append("not_restored")
        else:
            delta = f["candidate"]["value"] - f["baseline"]["value"]
            if (delta if seq["direction"] == "higher" else -delta) <= 0:
                negative.append("no_improvement")
            if candidate != f["final_readback"]["sha256"]:
                negative.append("not_retained")
    return negative


def verify(doc, pin, report):
    require(isinstance(doc, dict) and doc.keys() == {"events", "sequences", "facts"})
    raw, sequences, facts = doc["events"], doc["sequences"], doc["facts"]
    require(isinstance(raw, list) and all(isinstance(e, dict) and "text" not in e for e in raw))
    require(isinstance(sequences, list) and sequences and isinstance(facts, dict))
    reduced = trace.reduce_trace(json.dumps(e, allow_nan=False).encode() for e in raw)
    if reduced["coverage_gaps"]:
        report["coverage_gaps"].extend(reduced["coverage_gaps"])
        return
    stream = reduced["events"]
    start = stream[0]
    require(start.get("clock") == "monotonic_ms", "unknown_clock")
    plan = dict(run_id=start["run_id"], obligations=start.get("obligations"), sequences=sequences)
    canonical = json.dumps(plan, sort_keys=True, separators=(",", ":"), allow_nan=False)
    require(hashlib.sha256(canonical.encode("ascii")).hexdigest() == pin, "declaration_mismatch")
    events = {row["event_id"]: row for row in stream}
    actors = {row["actor_id"]: row for row in stream if row["event"] == "actor"}
    selectors = {s["obligation_id"]: s for s in reduced["obligations"]}
    writes = [row for row in stream if row["event"] == "action" and row["kind"] == "write"]
    used = set()
    for seq in sequences:
        chain = declaration(seq)
        sid = seq["sequence_id"]
        require(sid not in report["bindings"], "duplicate_sequence")
        rows, observations = {}, {}
        previous = start["at"]
        for group in chain:
            ends = []
            for name in group:
                selector = selectors.get(seq["steps"][name])
                row, end = bind_step(name, selector, events, actors)
                require(previous < row["at"], "order_not_established")
                ends.append(end)
                rows[name] = row
                observations[name] = observation(name, row, facts)
                used.add(row["event_id"])
            previous = max(ends)
        require(len({r["evidence_ref"] for r in rows.values()}) == len(rows), "reused_evidence")
        require(previous < stream[-1]["at"], "ambiguous_stop")
        ids = {n: r["event_id"] for n, r in rows.items()}
        # No unclassified pre-RED writes, stale gates or post-retention changes.
        for write in writes:
            if seq["kind"] == "handoff" and write["at"] > previous:
                continue
            if seq["kind"] == "tdd" or write["at"] >= rows[chain[0][0]]["at"]:
                require(write["event_id"] in ids.values(), "unaccounted_write")
        negatives = evaluate(seq, rows, observations, stream)
        report["bindings"][sid] = ids
        report["negative_outcomes"].extend(dict(sequence_id=sid, code=c) for c in negatives)
    require(used == facts.keys(), "unbound_fact")


def main(args):
    report = dict(bindings={}, coverage_gaps=[], negative_outcomes=[], verdict=None)
    try:
        require(len(args) == 2 and args[0] == "--sha256", "expected_sha256_pin")
        doc = json.loads(sys.stdin.buffer.read().decode("utf-8"), object_pairs_hook=trace.unique_object)
        verify(doc, args[1], report)
    except Gap as exc:
        report["coverage_gaps"].append(dict(code=str(exc)))
    except (ValueError, RecursionError):
        report["coverage_gaps"].append(dict(code="invalid_input"))
    print(json.dumps(report, sort_keys=True, allow_nan=False))
    return int(bool(report["coverage_gaps"]))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

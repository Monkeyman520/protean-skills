"""Offline v1 trace reducer. Read sanitized UTF-8 JSONL on stdin, emit one JSON object.

The producer supplies opaque IDs, host observations (not subject assertions),
a single millisecond clock and exhaustive, exclusive per-actor usage. It must
mark incomplete coverage. No host integration, evidence retrieval or verdict.
Exit 1 for gaps, including malformed input. See FIELDS for the wire vocabulary.
"""

from collections import Counter, defaultdict
import json
import re
import sys


BUCKETS = ("definition_loading", "implementation", "testing",
           "independent_assessment", "coordination", "recovery", "other")
COMMON = {"event", "event_id", "at", "evidence_ref"}
GLOBAL = {"start", "stop", "wait"}
FIELDS = {
    "start": ("schema_version run_id waves obligations tools_complete clock "
              "usage_complete messages_complete buckets_complete"),
    "tool": "call_id kind scope result",
    "stop": "complete",
    "wait": "until reason",
    "actor": "role snapshot_id parent_id handle model",
    "response": "response_id output_tokens bucket delta_id final duplicate_work",
    "message": "message_id delivered text chars",
    "work": "until wave_id",
    "command": "task_id handle exit_code shell_exit_code skill stage snapshot_id until",
    "exit": "task_id handle exit_code shell_exit_code",
    "load": "skill definition_sha256 stage",
    "action": "kind skill definition_sha256 stage snapshot_id effect_ref",
    "claim": "kind skill definition_sha256 stage snapshot_id effect_ref role",
}
SELECTORS = {"actor_id", "role", "context_id", "stage", "snapshot_id", "kind",
             "skill", "definition_sha256", "exit_code", "task_id", "handle", "effect_ref"}
KINDS = ("write", "readback", "check", "review", "decision", "artifact")


def require(condition, code="invalid_event"):
    if not condition:
        raise ValueError(code)


def opaque(value):
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,95}", value)


def integer(value):
    return type(value) is int and abs(value) < 2**53


def unique_object(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate_key")
    return result


def validate_fields(row):
    for key, value in row.items():
        if key in ("obligations", "waves", "text"):
            continue
        if key in ("at", "until", "schema_version", "output_tokens", "chars"):
            require(integer(value) and value >= 0)
        elif key == "exit_code":
            require(value is None or integer(value))
        elif key == "shell_exit_code":
            require(integer(value))
        elif key in ("complete", "delivered", "duplicate_work", "final", "tools_complete",
                     "usage_complete", "messages_complete", "buckets_complete"):
            require(type(value) is bool)
        elif key == "definition_sha256":
            require(isinstance(value, str) and re.fullmatch("[a-f0-9]{64}", value))
        else:
            require(opaque(value))


def validate_start(row):
    require(row.get("schema_version") == 1 and "run_id" in row)
    require(row.get("clock", "monotonic_ms") in ("monotonic_ms", "wall_seconds"))
    waves = row.get("waves", {})
    require(isinstance(waves, dict))
    for wave, actors in waves.items():
        require(opaque(wave) and isinstance(actors, list) and len(actors) >= 2
                and all(map(opaque, actors)) and len(set(actors)) == len(actors))
    obligations = row.get("obligations", [])
    require(isinstance(obligations, list))
    seen = set()
    for ob in obligations:
        require(isinstance(ob, dict) and ob.keys() <= SELECTORS | {"obligation_id", "event"})
        validate_fields(ob)
        require(ob.get("event") in ("action", "load", "command", "actor"))
        if ob["event"] == "command":
            require("skill" not in ob and "definition_sha256" not in ob)
        require("obligation_id" in ob and ob["obligation_id"] not in seen)
        require("exit_code" not in ob or integer(ob["exit_code"]))
        seen.add(ob["obligation_id"])


def validate(row):
    require(isinstance(row, dict) and COMMON <= row.keys())
    name = row["event"]
    require(isinstance(name, str) and name in FIELDS)
    scope = set() if name in GLOBAL else {"actor_id", "context_id"}
    require(scope <= row.keys() <= COMMON | scope | set(FIELDS[name].split()))
    validate_fields(row)
    if name == "start":
        validate_start(row)
    elif name == "tool":
        require("call_id" in row and "kind" in row)
        require(row.get("scope") in ("allowed", "outside", "global_skill"))
        require(row.get("result") in ("returned", "denied", "error"))
    elif name == "actor":
        require({"role", "snapshot_id"} <= row.keys())
    elif name in ("work", "wait"):
        require(row.get("until", 0) > row["at"])
        if name == "wait":
            require(row.get("reason") in ("user", "reference", "coordinator"))
    elif name == "response":
        require("response_id" in row and "output_tokens" in row)
        require("bucket" not in row or row["bucket"] in BUCKETS)
        require(("delta_id" in row) == ("final" in row))
    elif name == "message":
        require({"message_id", "delivered"} <= row.keys())
        require(isinstance(row.get("text", ""), str) and not ("text" in row and "chars" in row))
        require(not row["delivered"] or "text" in row or "chars" in row)
    elif name in ("command", "exit"):
        require("task_id" in row or "handle" in row)
        if "until" in row:
            require(row.get("exit_code") is not None and row["until"] > row["at"])
    elif name == "load":
        require({"skill", "definition_sha256"} <= row.keys())
    elif name == "action":
        require(row.get("kind") in KINDS and {"stage", "snapshot_id", "effect_ref"} <= row.keys())
        require(("skill" in row) == ("definition_sha256" in row))


def parse(lines, trace):
    seen = {}
    events = trace["events"]
    messages = {}
    for number, line in enumerate(lines, 1):
        try:
            row = json.loads(line.decode("utf-8"), object_pairs_hook=unique_object)
            validate(row)
            key = row["event_id"]
            if key in seen:
                require(seen[key] == row, "conflicting_event")
                continue
            seen[key] = row
            require((row["event"] == "start") == (not events), "start_boundary")
            if events:
                require(events[-1]["event"] != "stop" and row["at"] >= events[-1]["at"],
                        "clock_order")
            if row["event"] == "start":
                trace["run_id"] = row["run_id"]
                trace["obligations"] = [dict(o, event_ids=[], status=None)
                                        for o in row.get("obligations", [])]
            if row["event"] == "message":
                body = row.get("text", "").replace("\r\n", "\n").replace("\r", "\n")
                body.encode("utf-8")  # Reject unpaired surrogates.
                messages[key] = row.get("chars", body)
                row = {k: v for k, v in row.items() if k != "text"}
            events.append(row)
        except (ValueError, RecursionError):
            trace["coverage_gaps"].append({"code": "invalid_record", "line": number})
            return None
    if not events or events[-1]["event"] != "stop" or not events[-1].get("complete"):
        trace["coverage_gaps"].append({"code": "incomplete_stream"})
        return None
    return messages


def bind(events, gaps):
    actors = {}
    contexts = set()
    loads = {}
    valid = []
    for row in events:
        name = row["event"]
        if name in GLOBAL:
            continue
        actor, context = row["actor_id"], row["context_id"]
        if name == "actor":
            if actor in actors or context in contexts:
                gaps.append({"code": "conflicting_identity", "event_id": row["event_id"]})
                continue
            if "parent_id" in row and row["parent_id"] not in actors:
                gaps.append({"code": "unknown_parent", "event_id": row["event_id"]})
                continue
            actors[actor] = row
            contexts.add(context)
        if actor not in actors or actors[actor]["context_id"] != context:
            gaps.append({"code": "unbound_actor", "event_id": row["event_id"]})
            continue
        if name == "load":
            loads[actor, row["skill"]] = row
        if name == "action" and "skill" in row:
            load = loads.get((actor, row["skill"]))
            if not load or load["definition_sha256"] != row["definition_sha256"]:
                gaps.append({"code": "unbound_action", "event_id": row["event_id"]})
                continue
            row["load_event_id"] = load["event_id"]
        valid.append(row)
    if not actors:
        gaps.append({"code": "missing_actor"})
    return actors, valid


def aliases(row):
    return [(row["actor_id"], row["context_id"], key, row[key])
            for key in ("task_id", "handle") if key in row]


def commands(rows, gaps):
    """Resolve all aliases before crediting any result, including synchronous exits."""
    owners = defaultdict(list)
    pending = {}
    results = defaultdict(list)
    ambiguous = set()
    for i, row in enumerate(rows):
        if row["event"] == "command":
            pending[i] = row
            for key in aliases(row):
                owners[key].append(i)
            if row.get("exit_code") is not None:
                results[i].append((row, row.pop("exit_code")))
    for indices in owners.values():
        if len(indices) != 1:
            ambiguous.update(indices)
    for i, row in enumerate(rows):
        if row["event"] != "exit":
            continue
        matches = [owners[key] for key in aliases(row)]
        candidates = {j for group in matches for j in group}
        if len(candidates) != 1 or not all(matches) or max(candidates) >= i:
            ambiguous.update(candidates)
            gaps.append({"code": "unmatched_exit", "event_id": row["event_id"]})
        else:
            results[next(iter(candidates))].append((row, row.get("exit_code")))
    spans = []
    for i, cmd in pending.items():
        cmd["exit_code"] = None
        if i in ambiguous or len(results[i]) != 1 or results[i][0][1] is None:
            gaps.append({"code": "unresolved_command", "event_id": cmd["event_id"]})
            continue
        result, cmd["exit_code"] = results[i][0]
        cmd["exit_event_id"] = result["event_id"]
        # A separate callback bounds a span even on the same clock tick.
        end = cmd.get("until") if result is cmd else result["at"]
        spans.append((cmd["at"], end))
    return spans


def totals():
    return dict(turns=0, output_tokens=0, delivered_chars=0, duplicate_output_tokens=0,
                cost_buckets=dict.fromkeys(BUCKETS, 0))


def usage(rows, actors, messages):
    by_actor = {actor: totals() for actor in actors}
    total = totals()
    seen = {}
    responses = set()
    finished = set()
    for row in rows:
        name = row["event"]
        if name not in ("response", "message"):
            continue
        actor = row["actor_id"]
        eid = row["event_id"]
        if name == "message":
            key = (name, row["message_id"])
            facts = (actor, row["delivered"], messages[eid])
        else:
            turn = (actor, row["response_id"])
            key = (name, turn, row.get("delta_id"))
            facts = (row["output_tokens"], row.get("bucket"), row.get("duplicate_work", False),
                     row.get("final", True))
        if key in seen:
            original, previous = seen[key]
            require(facts == previous, "conflicting_mirror")
            row["mirror_of"] = original
            if name == "message":
                row["delivered_chars_delta"] = 0
            else:
                row.update(output_tokens_delta=0, turns_delta=0)
            continue
        seen[key] = (eid, facts)
        if name == "message":
            body = messages[eid]
            count = (len(body) if isinstance(body, str) else body) if row["delivered"] else 0
            row["delivered_chars_delta"] = count
            for metric in (total, by_actor[actor]):
                metric["delivered_chars"] += count
            continue
        require(turn not in finished and ("delta_id" in row or turn not in responses),
                "conflicting_usage")
        tokens, bucket, duplicate, final = facts
        row.update(output_tokens_delta=tokens, turns_delta=int(turn not in responses))
        for metric in (total, by_actor[actor]):
            metric["turns"] += row["turns_delta"]
            metric["output_tokens"] += tokens
            if bucket is not None:
                metric["cost_buckets"][bucket] += tokens
            if duplicate:
                metric["duplicate_output_tokens"] += tokens
        responses.add(turn)
        if final:
            finished.add(turn)
    require(responses == finished, "unfinished_response")
    return dict(total, by_actor=by_actor)


def duration(intervals, required=1):
    """Milliseconds covered by at least required distinct labels."""
    edges = []
    for start, end, label in intervals:
        edges.append((start, label, 1))
        edges.append((end, label, -1))
    active = Counter()
    elapsed = previous = 0
    for at, label, change in sorted(edges):
        if len(active) >= required:
            elapsed += at - previous
        active[label] += change
        if not active[label]:
            del active[label]
        previous = at
    return elapsed


def timing(events, spans, gaps):
    start, stop = events[0]["at"], events[-1]["at"]
    work = [(a, b, "work") for a, b in spans if b is not None and b > a]
    # An unbounded command can affect only uncovered waits after its launch.
    earliest_unknown = min((a for a, b in spans if b is None), default=stop)
    waits = []
    waves = events[0].get("waves", {})
    productive = defaultdict(list)
    for row in events:
        if "until" not in row:
            continue
        a, b = row["at"], row["until"]
        require(b <= stop, "outside_boundary")
        if row["event"] == "wait":
            waits.append((a, b, "wait"))
        else:
            work.append((a, b, "work"))
            wave = row.get("wave_id")
            if wave in waves and row["actor_id"] in waves[wave]:
                productive[wave].append((a, b, row["actor_id"]))
    # Clock quality cannot excuse a malformed interval.
    require(events[0].get("clock") != "wall_seconds", "non_monotonic_clock")
    # |wait minus work| = |wait union work| - |work|.
    excluded = duration(waits + work) - duration(work)
    active = stop - start - excluded
    if excluded and earliest_unknown < stop:
        # Compare the two bounds: no additional work vs. busy through stop.
        longest = work + [(earliest_unknown, stop, "work")]
        if duration(waits + longest) - duration(longest) != excluded:
            gaps.append({"code": "unknown_command_duration"})
            active = None
    overlap = {}
    for wave, main in waves.items():
        intervals = productive[wave]
        if len({actor for _, _, actor in intervals}) < len(main):
            gaps.append({"code": "missing_work", "wave_id": wave})
            overlap[wave] = None
        else:
            overlap[wave] = duration(intervals, len(main)) / 1000
    return dict(active_seconds=None if active is None else active / 1000, overlap_seconds=overlap)


def reconcile(obligations, rows, actors, gaps):
    for ob in obligations:
        expected = {k: v for k, v in ob.items() if k in SELECTORS or k == "event"}
        for row in rows:
            if row["event"] != ob["event"]:
                continue
            if row["event"] == "command" and row.get("exit_code") is None:
                continue
            observed = dict(row, role=actors[row["actor_id"]]["role"])
            if expected.items() <= observed.items():
                ob["event_ids"].append(row["event_id"])
        if not ob["event_ids"]:
            ob["gap"] = "not_observed"
            gaps.append({"code": "not_observed", "obligation_id": ob["obligation_id"]})


def tool_usage(rows, complete, gaps):
    calls = set()
    counts = dict.fromkeys(("tool_calls", "denied_calls", "outside_attempts",
                            "global_skill_reads", "out_of_allowlist_reads"), 0)
    for row in rows:
        if row["event"] != "tool":
            continue
        key = row["actor_id"], row["call_id"]
        if key in calls:
            gaps.append({"code": "duplicate_tool_call", "event_id": row["event_id"]})
            complete = False
        calls.add(key)
        counts["tool_calls"] += 1
        counts["denied_calls"] += int(row["result"] == "denied")
        if row["scope"] != "allowed":
            gaps.append({"code": "outside_attempt", "event_id": row["event_id"]})
            counts["outside_attempts"] += 1
            if row["kind"] == "read" and row["result"] == "returned":
                counts["out_of_allowlist_reads"] += 1
                counts["global_skill_reads"] += int(row["scope"] == "global_skill")
    return counts if complete else dict.fromkeys(counts)

def reconcile_coverage(start, rows, metrics, coverage, gaps):
    """Do not turn an absent stream into a measured zero, even for one actor."""
    senders = {r["actor_id"] for r in rows if r["event"] == "message"}
    speakers = {r["actor_id"] for r in rows if r["event"] == "response"}
    missing_bucket = any(r["event"] == "response" and "bucket" not in r for r in rows)
    groups = {"usage": speakers, "messages": senders, "buckets": speakers}
    for name, observed in groups.items():
        complete = start.get(name + "_complete")
        missing_actor = (name == "usage" and complete is None and speakers
                         and speakers != metrics["by_actor"].keys())
        if complete is False or missing_actor or (name == "buckets" and missing_bucket):
            coverage[name] = "incomplete"
            gaps.append({"code": "incomplete_" + name})
        elif complete or observed or (name == "buckets" and start.get("usage_complete")):
            coverage[name] = "complete"
    if coverage["usage"] != "complete" and coverage["buckets"] != "incomplete":
        coverage["buckets"] = coverage["usage"]

    def mask(target, actor=None):
        if coverage["usage"] != "complete" or (
                actor and actor not in speakers and not start.get("usage_complete")):
            for key in ("turns", "output_tokens", "duplicate_output_tokens"):
                target[key] = None
        if coverage["buckets"] != "complete" or target["turns"] is None:
            target["cost_buckets"] = None
        if coverage["messages"] != "complete" or (
                actor and actor not in senders and not start.get("messages_complete")):
            target["delivered_chars"] = None

    mask(metrics)
    for actor, counts in metrics["by_actor"].items():
        mask(counts, actor)



def reduce_trace(lines):
    metrics = dict.fromkeys(totals())
    metrics.update(by_actor=None, active_seconds=None, overlap_seconds=None)
    metrics.update(tool_usage([], False, []))
    gaps = []
    coverage = dict.fromkeys(("usage", "messages", "buckets", "timing"), "unknown")
    trace = dict(schema_version=1, run_id=None, clock="ms", events=[], obligations=[],
                 coverage_gaps=gaps, coverage=coverage, metrics=metrics, verdict=None)
    messages = parse(lines, trace)
    if messages is None:
        return trace
    events = trace["events"]
    actors, rows = bind(events, gaps)
    if any(g["code"] != "unbound_action" for g in gaps):
        return trace
    spans = commands(rows, gaps)
    metrics.update(tool_usage(rows, events[0].get("tools_complete"), gaps))
    try:
        metrics.update(usage(rows, actors, messages))
        reconcile_coverage(events[0], rows, metrics, coverage, gaps)
    except ValueError as error:
        for row in rows:
            for key in ("turns_delta", "output_tokens_delta", "delivered_chars_delta", "mirror_of"):
                row.pop(key, None)
        state = "incomplete" if str(error) == "unfinished_response" else "conflict"
        coverage.update(usage=state, buckets=state, messages=state)
        gaps.append({"code": str(error)})
    try:
        times = timing(events, spans, gaps)
        if any(g["code"] in ("unmatched_exit", "unresolved_command") for g in gaps):
            times["active_seconds"] = None
        metrics.update(times)
        complete = times["active_seconds"] is not None and None not in times["overlap_seconds"].values()
        coverage["timing"] = "complete" if complete else "incomplete"
    except ValueError as error:
        coverage["timing"] = "incomplete"
        gaps.append({"code": str(error)})
    reconcile(trace["obligations"], rows, actors, gaps)
    return trace


if __name__ == "__main__":
    result = reduce_trace(sys.stdin.buffer)
    print(json.dumps(result, sort_keys=True, allow_nan=False))
    sys.exit(int(bool(result["coverage_gaps"])))

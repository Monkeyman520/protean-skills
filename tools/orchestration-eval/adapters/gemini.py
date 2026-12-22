"""Convert one sanitized Gemini export on stdin to trace v1 JSONL on stdout.

This is not a native log reader or a redactor. The exporter supplies opaque IDs,
trusted host observations and millisecond timestamps in observation order.
Use trace v1 fields except:
* usage is an alias for response; messages use LF-normalized code point counts
  (chars), never text.
* launch/completion replace command/exit. Only process_exit_code reports the
  process result. shell_exit_code is independent. Omit the process result on
  pending launches. Supply one synchronous result or one later completion.
* call_id is an additional scoped alias. A launch with only call_id becomes
  task_id "call:<id>" (reserved prefix, 91 characters maximum for that ID).

Example between an actor declaration and stop:
{"event":"launch","event_id":"l","at":10,"evidence_ref":"r1","actor_id":"a","context_id":"c","call_id":"x"}
{"event":"completion","event_id":"d","at":20,"evidence_ref":"r2","actor_id":"a","context_id":"c","call_id":"x","process_exit_code":1,"shell_exit_code":0}

Exit 1 with no stdout for invalid or unresolved mappings. Fully mapped records
with evidence gaps are emitted with exit 1. Exit 0 does not imply a verdict.
"""

from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys


# Select the sibling reducer explicitly, not Python's standard library trace.
spec = spec_from_file_location("eval_trace", Path(__file__).resolve().parents[1] / "trace.py")
trace = module_from_spec(spec)
spec.loader.exec_module(trace)

PASSTHROUGH = {"start", "stop", "actor", "tool", "response", "message",
               "work", "wait", "load", "action", "claim"}
# These concern the observations, not the validity of their mapping.
EVIDENCE_GAPS = {"incomplete_usage", "incomplete_messages", "incomplete_buckets",
                 "non_monotonic_clock", "unknown_command_duration", "missing_work",
                 "outside_attempt", "not_observed"}


def map_process(row, calls):
    launch = row["event"] == "launch"
    row["event"] = "command" if launch else "exit"
    trace.require("exit_code" not in row)
    if "process_exit_code" in row:
        row["exit_code"] = row.pop("process_exit_code")
    if "task_id" in row:
        trace.require(trace.opaque(row["task_id"]) and not row["task_id"].startswith("call:"))
    if "call_id" not in row:
        return

    # Only resolve the extra alias here. trace.commands checks all task/handle
    # joins, including reuse later in the stream and multiple terminal results.
    call = row.pop("call_id")
    trace.require(trace.opaque(call))
    key = row["actor_id"], row["context_id"], call
    aliases = {k: row[k] for k in ("task_id", "handle") if k in row}
    if launch:
        trace.require(key not in calls)
        if not aliases:
            aliases["task_id"] = "call:" + call
        calls[key] = aliases
    else:
        trace.require(key in calls and aliases.items() <= calls[key].items())
    row.update(calls[key])


def convert(lines):
    calls = {}
    seen = {}
    output = []
    for line in lines:
        row = json.loads(line.decode("utf-8"), object_pairs_hook=trace.unique_object)
        trace.require(isinstance(row, dict) and "text" not in row)
        # Compare before projection: conflicting call IDs must not disappear
        # behind identical v1 task IDs. JSON distinguishes true from 1.
        original = json.dumps(row, sort_keys=True, allow_nan=False)
        eid = row["event_id"]
        if eid in seen:
            trace.require(seen[eid] == original)
            continue
        seen[eid] = original

        name = row["event"]
        if name in ("launch", "completion"):
            map_process(row, calls)
        elif name == "usage":
            row["event"] = "response"
        else:
            trace.require(name in PASSTHROUGH)
        output.append((json.dumps(row) + "\n").encode("ascii"))

    # Validate the exact wire bytes before releasing any part of the stream.
    gaps = trace.reduce_trace(output)["coverage_gaps"]
    trace.require(all(gap["code"] in EVIDENCE_GAPS for gap in gaps))
    return output, bool(gaps)


def main():
    try:
        trace.require(len(sys.argv) == 1)
        output, gaps = convert(sys.stdin.buffer)
    except (KeyError, TypeError, ValueError, RecursionError):
        print("unverified: invalid Gemini export", file=sys.stderr)
        return 1
    sys.stdout.buffer.writelines(output)
    if gaps:
        print("unverified: trace coverage gaps", file=sys.stderr)
    return int(gaps)


if __name__ == "__main__":
    sys.exit(main())

"""Pure schedule calculation. Read a single JSON request from stdin."""

import hashlib
import json
import re
import sys
from itertools import combinations

REQUEST = {
    "tasks",
    "source",
    "strategy",
    "max_parallel",
    "worker_limit",
    "operation",
    "progress",
    "waves",
    "source_fingerprint",
}
LISTS = [
    "depends_on",
    "after",
    "verification_requires",
    "conflicts_with",
    "write_targets",
    "shared_resources",
]
FIELDS = set(LISTS) | {"id", "title", "duration", "priority", "checkpoint"}
RUNTIME = {"progress", "operation", "waves", "source_fingerprint"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_fields(obj, allowed, kind):
    require(isinstance(obj, dict), "invalid " + kind)
    for key in obj:
        require(key in allowed, f"unknown {kind} field: {key}")


def integer(value, minimum=1):
    return (
        type(value) in (int, float)
        and minimum <= value <= 10**9
        and int(value) == value
    )


def parse(data):
    check_fields(data, REQUEST, "request")
    require(isinstance(data.get("tasks"), list) and data["tasks"], "invalid tasks")
    require(isinstance(data.get("source", ""), str), "invalid source")
    for key in ("max_parallel", "worker_limit"):
        require(integer(data.get(key, 1)), "invalid " + key)
    tasks = {}
    for item in data["tasks"]:
        check_fields(item, FIELDS, "task")
        key = item.get("id")
        require(
            isinstance(key, str) and re.fullmatch(r"[A-Za-z0-9_-]+", key), "invalid id"
        )
        require(key not in tasks, "duplicate: " + key)
        for field in ("title", "checkpoint"):
            if field in item:
                require(
                    isinstance(item[field], str) and item[field].strip(),
                    f"invalid {field}: {key}",
                )
        require(integer(item.get("duration", 1)), "invalid duration: " + key)
        require(integer(item.get("priority", 0), 0), "invalid priority: " + key)
        task = dict(item)
        for field in LISTS:
            values = item.get(field, [])
            require(
                isinstance(values, list)
                and all(isinstance(v, str) and v.strip() for v in values),
                f"invalid {field}: {key}",
            )
            task[field] = set(values)
        tasks[key] = task
    for item in data["tasks"]:
        key = item["id"]
        for field in LISTS[:4]:
            for ref in item.get(field, []):
                require(ref in tasks, f"missing: {key} -> {ref}")
                require(ref != key, "self: " + key)
    return tasks


def fingerprint(data):
    # Only the request and task records are objects. Their allowed keys are ASCII.
    source = {k: v for k, v in data.items() if k not in RUNTIME}
    source["tasks"] = [
        {k: int(v) if isinstance(v, float) else v for k, v in t.items()}
        for t in data["tasks"]
    ]
    for k in ("worker_limit", "max_parallel"):
        if k in source:
            source[k] = int(source[k])
    raw = json.dumps(source, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return "sha256:" + hashlib.sha256(raw.encode("utf-8")).hexdigest()


def conflict(a, b):
    if (
        a["id"] in b["conflicts_with"]
        or b["id"] in a["conflicts_with"]
        or a["shared_resources"] & b["shared_resources"]
    ):
        return True
    left = [p.replace("\\", "/").rstrip("/") + "/" for p in a["write_targets"]]
    right = [p.replace("\\", "/").rstrip("/") + "/" for p in b["write_targets"]]
    return any(x.startswith(y) or y.startswith(x) for x in left for y in right)


def graph(tasks):
    starts = {k: t["depends_on"] | t["after"] for k, t in tasks.items()}
    needs = {k: starts[k] | t["verification_requires"] for k, t in tasks.items()}
    ancestors = {}
    while len(ancestors) < len(tasks):
        layer = [
            k for k in tasks if k not in ancestors and needs[k] <= ancestors.keys()
        ]
        require(layer, "cycle: " + ",".join(k for k in tasks if k not in ancestors))
        for k in layer:
            ancestors[k] = needs[k].union(*(ancestors[p] for p in needs[k]))
    # A final check gates consumers of a result, not the producer's own start.
    release = {k: starts[k].union(*(ancestors[p] for p in starts[k])) for k in tasks}
    return starts, ancestors, release


def metrics(tasks, pending, ancestors, starts):
    weighted = bool(pending) and all("duration" in tasks[k] for k in pending)
    impact = {k: 0 for k in tasks}
    length, paths = {}, {}

    def longest(options):
        return max((p for p in length if p in options), key=length.get, default=None)

    for k in ancestors:
        for parent in ancestors[k]:
            impact[parent] += 1
        if k not in pending:
            continue
        parent = longest(starts[k])
        gate = longest(tasks[k]["verification_requires"])
        length[k] = length.get(parent, 0) + (tasks[k]["duration"] if weighted else 1)
        paths[k] = paths.get(parent, []) + [k]
        if gate and length[gate] > length[k]:
            length[k], paths[k] = length[gate], paths[gate]
    tip = max(length, key=length.get, default=None)
    return {
        "impact": impact,
        "critical_path": paths.get(tip, []),
        "critical_duration": length.get(tip) if weighted else None,
    }


def calculate(data):
    tasks = parse(data)
    operation = data.get("operation", "generate")
    require(
        operation in ("generate", "validate", "reschedule", "explain"),
        "invalid operation",
    )
    strategy = data.get("strategy", "barrier")
    require(strategy in ("barrier", "ready", "serial", "auto"), "invalid strategy")
    digest = fingerprint(data)
    warnings = []
    if "source_fingerprint" in data and data["source_fingerprint"] != digest:
        require(operation == "reschedule", "stale fingerprint")
        warnings.append("stale fingerprint replaced")

    starts, ancestors, release = graph(tasks)
    conflicts = {k: set() for k in tasks}
    for a, b in combinations(tasks, 2):
        if conflict(tasks[a], tasks[b]):
            conflicts[a].add(b)
            conflicts[b].add(a)

    state = data.get("progress", {})
    require(isinstance(state, dict), "invalid progress")
    for k, status in state.items():
        require(
            k in tasks
            and status
            in ("pending", "running", "completed", "failed", "blocked", "waiting"),
            "invalid progress: " + k,
        )
    done = {k for k in tasks if state.get(k) == "completed"}
    busy = [k for k in tasks if state.get(k) == "running"]
    stopped = {k for k in tasks if state.get(k) in ("blocked", "failed")}
    affected = {k for k in tasks if k in stopped or ancestors[k] & stopped}
    verification_blocked = [k for k in busy if k in affected]
    blocked = [k for k in tasks if k in affected and k not in busy]
    for k in tasks:
        if k in done:
            require(ancestors[k] <= done, "inconsistent progress: " + k)
        if k in busy or state.get(k) == "waiting":
            require(
                release[k] <= done and k not in blocked, "inconsistent progress: " + k
            )
    pending = {k for k in tasks if state.get(k, "pending") == "pending"} - set(blocked)
    order = sorted(tasks, key=lambda k: -tasks[k].get("priority", 0))
    checkpoints = {k: t["checkpoint"] for k, t in tasks.items() if "checkpoint" in t}
    cap = int(
        min(data.get("max_parallel", len(tasks)), data.get("worker_limit", len(tasks)))
    )
    if strategy == "auto":
        strategy = "serial" if cap == 1 else "barrier" if checkpoints else "ready"
    if strategy == "serial":
        cap = 1

    def check_group(group):
        require(len(group) <= cap, "wave over capacity")
        for a, b in combinations(group, 2):
            require(b not in conflicts[a], f"conflict: {a},{b}")

    def select(remaining, limit, active=()):
        # Revisit skipped consumers once their verification peers have a slot.
        group = []
        chosen = set(active)
        while len(group) < limit:
            before = len(group)
            for k in order:
                if len(group) >= limit:
                    break
                if k in chosen or k not in remaining or release[k] & remaining:
                    continue
                if conflicts[k] & chosen or (ancestors[k] & remaining) - chosen:
                    continue
                group.append(k)
                chosen.add(k)
            if len(group) == before:
                break
        return group

    def pack(limit):
        remaining = pending.copy()
        groups = []
        while remaining:
            group = select(remaining, limit)
            require(group, "unschedulable")
            groups.append(group)
            remaining.difference_update(group)
        return groups

    check_group(busy)
    unconstrained = pack(len(tasks))
    logical = max(map(len, unconstrained), default=0)
    supplied = operation == "validate" or (operation == "explain" and "waves" in data)
    if supplied:
        groups = data.get("waves")
        require(isinstance(groups, list), "invalid waves")
        remaining = pending.copy()
        for group in groups:
            require(isinstance(group, list) and group, "invalid wave")
            seen = set()
            for k in group:
                require(isinstance(k, str), "invalid wave")
                require(k in remaining and k not in seen, "unexpected task: " + k)
                require(not release[k] & remaining, "not ready: " + k)
                seen.add(k)
            check_group(group)
            for k in group:
                require(
                    not (ancestors[k] & remaining) - seen, "verification deferred: " + k
                )
            remaining.difference_update(group)
        require(not remaining, "incomplete schedule")
        if "source_fingerprint" not in data:
            warnings.append("source freshness not checked")
    else:
        groups = unconstrained if cap >= logical else pack(cap)

    # Preview assumes current workers finish. Only 'next' accounts for live locks.
    next_group = []
    # A live consumer retains its slot and locks until its providers can finish.
    # Ignore transient peers that can settle; allow a free slot to be reused.
    stalled = [k for k in busy if ancestors[k] & pending]
    while (
        strategy == "ready"
        and 0 < len(stalled) < cap
        and not checkpoints.keys() & set(stalled)
    ):
        locks = set().union(*(conflicts[k] for k in stalled))
        held = [k for k in stalled if ancestors[k] & (set(stalled) | (locks & pending))]
        if held == stalled:
            break
        stalled = held
    if stalled:
        warnings.append("verification stall: " + ",".join(stalled))
    elif "waiting" not in state.values() and not any(k in checkpoints for k in busy):
        if strategy == "ready":
            next_group = select(pending | set(busy), cap - len(busy), busy)
        elif not busy and groups:
            next_group = groups[0]
    result = {
        "valid": True,
        "errors": [],
        "warnings": warnings,
        "source_fingerprint": digest,
        "strategy": strategy,
        "waves": groups,
        "next": next_group,
        "blocked": blocked,
        "verification_blocked": verification_blocked,
        "checkpoints": checkpoints,
        "logical_parallel": logical,
        "effective_parallel": min(cap, logical),
    }
    result.update(metrics(tasks, pending, ancestors, starts))
    if operation == "explain":
        result["reasons"] = {
            k: {
                "requires": sorted(starts[k]),
                "verification": sorted(tasks[k]["verification_requires"]),
                "conflicts": sorted(conflicts[k]),
            }
            for k in tasks
        }
    return result


def schedule(data):
    try:
        return calculate(data)
    except ValueError as error:
        return {"valid": False, "errors": [str(error)]}


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj


def parse_input(raw):
    data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object)
    # Reject non-finite numbers and lone surrogate escapes, including inside params.
    json.dumps(data, ensure_ascii=False, allow_nan=False).encode("utf-8")
    return data


if __name__ == "__main__":
    try:
        request = parse_input(sys.stdin.buffer.read())
        result = schedule(request)
    except (ValueError, RecursionError):
        result = {"valid": False, "errors": ["invalid JSON"]}
    print(json.dumps(result, ensure_ascii=True))
    sys.exit(0 if result["valid"] else 1)

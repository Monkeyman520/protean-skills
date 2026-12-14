"""Validate a JSON workflow graph. No actions, commands, or templates are executed."""

import json
import re
import sys
from collections import deque

FLOW_KEYS = {"name", "scope", "entry", "max_steps", "steps", "required_approvals"}
STEP_KEYS = {
    "id",
    "action",
    "params",
    "on_success",
    "on_failure",
    "max_attempts",
    "requires_approval",
}
ID = re.compile(r"[A-Za-z0-9_-]+")
SUCCESS = None  # No user-supplied ID can equal this vertex.


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_keys(obj, keys, kind):
    require(isinstance(obj, dict), "invalid " + kind)
    for key in obj:
        require(key in keys, f"unknown {kind} field: {key}")


def identifier(value):
    return isinstance(value, str) and ID.fullmatch(value)


def positive(value):
    return (
        type(value) in (int, float) and 1 <= value <= 2**53 - 1 and int(value) == value
    )


def nonempty(value):
    return isinstance(value, str) and value.strip()


def parse(flow):
    check_keys(flow, FLOW_KEYS, "workflow")
    require(nonempty(flow.get("name", "workflow")), "invalid name")
    require(flow.get("scope", "task") in ("task", "wave", "run"), "invalid scope")
    require(positive(flow.get("max_steps", 50)), "invalid max_steps")
    require(identifier(flow.get("entry")), "invalid entry")
    require(isinstance(flow.get("steps"), list) and flow["steps"], "invalid steps")
    steps = {}
    for step in flow["steps"]:
        check_keys(step, STEP_KEYS, "step")
        key = step.get("id")
        require(identifier(key), "invalid id")
        require(key not in steps, "duplicate: " + key)
        require(nonempty(step.get("action")), "invalid action: " + key)
        require(isinstance(step.get("params", {}), dict), "invalid params: " + key)
        require(positive(step.get("max_attempts", 1)), "invalid max_attempts: " + key)
        steps[key] = step
    require(flow["entry"] in steps, "missing entry: " + flow["entry"])
    for key, step in steps.items():
        for field in ("on_success", "on_failure"):
            if field in step:
                target = step[field]
                require(identifier(target), f"invalid {field}: {key}")
                require(target in steps, f"missing: {key} -> {target}")
    return steps


def distances(graph, start):
    depth = {start: 0}
    queue = deque([start])
    while queue:
        key = queue.popleft()
        for target in graph.get(key, ()):
            if target not in depth:
                depth[target] = depth[key] + 1
                queue.append(target)
    return depth


def check_cycles(graph, bounded):
    # Removing capped vertices must destroy EVERY cycle, not just one per component.
    incoming = dict.fromkeys(graph.keys() - bounded, 0)
    for key in incoming:
        for target in graph[key]:
            if target in incoming:
                incoming[target] += 1
    queue = deque(k for k, count in incoming.items() if not count)
    while queue:
        for target in graph[queue.popleft()]:
            if target in incoming:
                incoming[target] -= 1
                if not incoming[target]:
                    queue.append(target)
    require(not any(incoming.values()), "unbounded cycle")


def check_approvals(flow, steps, graph, humans):
    protected = {gate: [] for gate in humans}

    def assign(gates, destination, field):
        require(
            isinstance(gates, list)
            and all(map(identifier, gates))
            and len(gates) == len(set(gates)),
            "invalid " + field,
        )
        for gate in gates:
            require(gate in protected, "invalid gate: " + gate)
            protected[gate].append(destination)

    for key, step in steps.items():
        assign(step.get("requires_approval", []), key, "requires_approval: " + key)
    assign(flow.get("required_approvals", humans), SUCCESS, "required_approvals")
    for gate, destinations in protected.items():
        require(destinations, "unassigned gate: " + gate)
        # Remove only the approval edge. A rejection can still reach an unsafe path.
        without_approval = graph.copy()
        without_approval[gate] = graph[gate][1:]
        reachable = distances(without_approval, flow["entry"])
        for target in destinations:
            require(
                target not in reachable,
                f"approval bypass: {gate} -> {target or 'success'}",
            )


def analyze(flow):
    steps = parse(flow)
    graph = {}
    reverse = {key: [] for key in [*steps, SUCCESS]}
    for key, step in steps.items():
        targets = [step.get("on_success", SUCCESS)]
        if "on_failure" in step:
            targets.append(step["on_failure"])
        graph[key] = targets
        for target in targets:
            reverse[target].append(key)

    depth = distances(graph, flow["entry"])
    unseen = [k for k in steps if k not in depth]
    require(not unseen, "unreachable: " + ",".join(unseen))
    bounded = [k for k, step in steps.items() if "max_attempts" in step]
    check_cycles(graph, set(bounded))
    can_finish = distances(reverse, SUCCESS)
    trapped = [k for k in steps if k not in can_finish]
    require(not trapped, "no success exit: " + ",".join(trapped))
    budget = int(flow.get("max_steps", 50))
    require(depth[SUCCESS] <= budget, "budget cannot reach success")
    humans = [k for k, step in steps.items() if step["action"] == "human"]
    check_approvals(flow, steps, graph, humans)
    return {
        "valid": True,
        "errors": [],
        "entry": flow["entry"],
        "scope": flow.get("scope", "task"),
        "max_steps": budget,
        "stage_count": len(steps),
        "bounded_steps": bounded,
        "human_steps": humans,
    }


def validate(flow):
    try:
        return analyze(flow)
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
        result = validate(parse_input(sys.stdin.buffer.read()))
    except (ValueError, RecursionError):
        result = {"valid": False, "errors": ["invalid JSON"]}
    print(json.dumps(result))
    sys.exit(0 if result["valid"] else 1)

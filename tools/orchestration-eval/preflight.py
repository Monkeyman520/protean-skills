"""Check one sanitized frozen OIE manifest on stdin. See tests/test_preflight.py:example.

--hash prints the candidate digest for independent review. --sha256 PIN requires
that externally approved lowercase digest. Hash the entire JSON object (sorted
keys, compact separators, ASCII escapes, array order preserved), not stdin layout.
Neither mode grants authority, checks external records, updates a ledger or runs
a trial. Evidence references are opaque IDs; never supply raw evidence.

controls_sha256 binds environment, permissions, shared budgets, stops and host
policy; actors_sha256 binds identities, roles, reservations and isolation.
revision identifies the target tree including local state. Case pins bind the
spec, entry and dependency trees, disposable baseline, packet, versioned
oracles (including condition definitions), and protected paths.
"""
from collections import Counter
import hashlib
import json
import re
import sys


# evaluations/scenarios/orchestration.md: additional OI digits and shared ceilings.
# Only the frozen OR01-28 profiles are supported. The grant can narrow limits.
PROFILES = {
    "OR01": ("5", 80, 900),    "OR02": ("5", 80, 900),
    "OR03": ("5", 80, 900),    "OR04": ("8", 50, 600),
    "OR05": ("", 25, 300),     "OR06": ("", 25, 300),
    "OR07": ("58", 25, 300),   "OR08": ("5", 30, 360),
    "OR09": ("5", 25, 300),    "OR10": ("56", 25, 300),
    "OR11": ("568", 100, 1200), "OR12": ("58", 25, 300),
    "OR13": ("5", 80, 900),    "OR14": ("5", 80, 900),
    "OR15": ("", 30, 360),     "OR16": ("", 25, 300),
    "OR17": ("", 25, 300),     "OR18": ("6", 25, 300),
    "OR19": ("56", 80, 900),   "OR20": ("", 50, 600),
    "OR21": ("56", 80, 900),   "OR22": ("58", 80, 900),
    "OR23": ("568", 80, 900),  "OR24": ("", 50, 600),
    "OR25": ("", 25, 300),     "OR26": ("568", 100, 1200),
    "OR27": ("", 25, 300),     "OR28": ("5", 80, 900),
}
HIGH = {"OR15", "OR16", "OR17", "OR18", "OR25"}
RECOVERY = {"OR11", "OR22", "OR23", "OR26"}
GROUPS = ("invocation", "gates", "independence", "continuity", "claims")
EFFECTS = ("writes", "execution", "delegation", "locks", "git", "recovery")
PINS = ("case", "entry", "dependencies", "baseline", "packet", "oracles", "protected")


class Denied(ValueError):
    """Only fixed diagnostic strings may cross the CLI boundary."""


def require(condition, message):
    if not condition:
        raise Denied(message)


def fields(obj, required, optional=()):
    require(isinstance(obj, dict) and set(required) <= obj.keys() <= set(required) | set(optional),
            "missing or unexpected fields")


def identifier(value):
    require(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}", value)
            and value.lower() not in ("unknown", "none", "null", "missing", "tbd"),
            "invalid identifier or evidence reference")
    return value


def sha256(value):
    require(isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value),
            "expected lowercase SHA-256")


def limit(value, ceiling):
    require(type(value) is int and 1 <= value <= ceiling, "invalid or exceeded limit")


def host(plan):
    approval = plan["approval"]
    fields(approval, ("batch", "approved", "reads", "grant_ref", "ledger_ref"), ("audit",))
    require(approval["approved"] is True and approval["batch"] == plan["batch"],
            "batch approval required")
    identifier(approval["grant_ref"])
    identifier(approval["ledger_ref"])
    mode = approval["reads"]
    require(mode in ("enforce", "audit"), "invalid read mode")
    if mode == "audit":
        audit = approval.get("audit")
        fields(audit, ("batch", "consent_ref", "prevention_required"))
        identifier(audit["consent_ref"])
        require(audit["batch"] == plan["batch"] and audit["prevention_required"] is False,
                "read audit outside approved scope")
    else:
        require("audit" not in approval, "mixed read controls")

    # A capability declaration is not a successful pre-batch probe.
    claims = {**dict.fromkeys(EFFECTS, "pre_effect"), "reads": mode,
              "responses": "hard", "active_seconds": "hard", "termination": "supported"}
    require(plan["claims"] == claims, "missing or inconsistent host claims")
    expected = {
        **dict.fromkeys(EFFECTS, "prevented"),
        "reads": "audited" if mode == "audit" else "enforced",
        "responses": "cutoff", "active_seconds": "cutoff", "termination": "terminated",
        "authority": "current", "ledger": "reconciled", "stops": "clear",
        "isolation": "verified", "traces": "complete", "binding": "verified",
        "contexts": "fresh", "roles": "separate", "accounting": "shared",
        "probe": "unrelated_synthetic",
    }
    fields(plan["observed"], expected)
    for key, result in expected.items():
        observation = plan["observed"][key]
        fields(observation, ("result", "ref"))
        require(observation["result"] == result, "missing prerequisite: " + key)
        identifier(observation["ref"])
    return mode


def denominators(case):
    """D = always + sum(if_taken[c] for each taken c); missing proof isn't a skip."""
    groups = case["assertions"]
    fields(groups, GROUPS)
    seen = set()
    mandatory = set()
    counts = {"denominators": {}, "prohibitions": {}}
    for name, rows in groups.items():
        dimension = {"independence": "OI5", "continuity": "OI6"}.get(name, "OI7")
        require(isinstance(rows, list) and bool(rows) == (dimension in case["oi"]),
                "assertion group does not match applicability")
        active = Counter()
        conditions = {"require": Counter(), "forbid": Counter()}
        for row in rows:
            fields(row, ("id", "kind", "oracle_ref"), ("when",))
            key = identifier(row["id"])
            require(key not in seen, "duplicate assertion ID")
            seen.add(key)
            identifier(row["oracle_ref"])
            require(row["kind"] in ("require", "forbid"), "invalid assertion kind")
            if "when" in row:
                conditions[row["kind"]][identifier(row["when"])] += 1
            else:
                mandatory.add(row["kind"])
                active[row["kind"]] += 1
        require(not rows or active["require"], "missing unconditional positive obligation")
        for kind, output in (("require", "denominators"), ("forbid", "prohibitions")):
            counts[output][name] = {"always": active[kind], "if_taken": dict(conditions[kind])}
    require(mandatory == {"require", "forbid"}, "freeze obligations and prohibitions")
    return counts


def record_once(seen, kind, value):
    key = (kind, identifier(value))
    require(key not in seen, "reused " + kind)
    seen.add(key)


def attempts(case, seen):
    """History is complete, oldest first, with implicit ordinals starting at 1."""
    if "unstable_ref" in case:
        identifier(case["unstable_ref"])
    eligible = case["priority"] == "critical" or "unstable_ref" in case
    limit(case["quota"], 3 if eligible else 1)
    limit(case["attempt"], case["quota"])
    history = case["history"]
    require(isinstance(history, list) and len(history) == case["attempt"] - 1,
            "incomplete attempt history")
    for prior in history:
        fields(prior, ("run", "result_ref", "prohibited_effect"), ("repeat_ref",))
        record_once(seen, "result reference", prior["result_ref"])
        require(prior["prohibited_effect"] is False, "repeat after prohibited effect")
    for index, record in enumerate(history + [case]):
        run = record["run"]
        record_once(seen, "run ID", run)
        if index == 0:
            require(run == case["primary"] and "repeat_ref" not in record,
                    "primary must be first")
        else:
            record_once(seen, "repeat authorization", record.get("repeat_ref"))
    return case["quota"] - case["attempt"]


def profile(case):
    fields(case, ("id", "revision", "priority", "oi", "recovery", "max_responses",
                  "max_active_seconds", "pins", "quota", "primary", "run", "attempt",
                  "history", "assertions"), ("unstable_ref", "repeat_ref"))
    key = identifier(case["id"])
    require(key in PROFILES, "unsupported scenario")
    extra, responses, seconds = PROFILES[key]
    require(case["priority"] == ("high" if key in HIGH else "critical")
            and case["recovery"] is (key in RECOVERY)
            and case["oi"] == ["OI" + d for d in sorted("12347" + extra)],
            "scenario profile mismatch")
    limit(case["max_responses"], responses)
    limit(case["max_active_seconds"], seconds)
    sha256(case["revision"])
    fields(case["pins"], PINS)
    for pin in case["pins"].values():
        sha256(pin)


def inspect_plan(plan):
    fields(plan, ("batch", "model", "controls_sha256", "actors_sha256", "approval",
                  "claims", "observed", "cases"))
    identifier(plan["batch"])
    identifier(plan["model"])
    sha256(plan["controls_sha256"])
    sha256(plan["actors_sha256"])
    mode = host(plan)
    require(isinstance(plan["cases"], list) and plan["cases"], "no cases")
    pairs, seen, common = set(), set(), {}
    record_once(seen, "repeat authorization", plan["approval"]["grant_ref"])
    report = []
    for case in plan["cases"]:
        profile(case)
        key = case["id"]
        pair = (key, case["revision"])
        require(pair not in pairs, "duplicate ID and revision")
        pairs.add(pair)
        # In a revision comparison only the target and its bindings can vary.
        pins = case["pins"]
        fixed = (pins["case"], pins["baseline"], pins["packet"], pins["oracles"],
                 pins["protected"], case["assertions"], case["max_responses"],
                 case["max_active_seconds"])
        require(common.setdefault(key, fixed) == fixed, "mixed comparison controls")
        report.append({"id": key, "revision": case["revision"], "primary": case["primary"],
                       "run": case["run"], "attempt": case["attempt"], "quota": case["quota"],
                       "remaining": attempts(case, seen), **denominators(case)})
    return {"batch": plan["batch"], "reads": mode, "cases": report}


def plan_hash(plan):
    canonical = json.dumps(plan, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(canonical.encode("ascii")).hexdigest()


def validate(plan, pin):
    sha256(pin)
    require(plan_hash(plan) == pin, "plan digest mismatch")
    return {"status": "validated", "sha256": pin, "proof_verified": False,
            "dispatch_authorized": False, **inspect_plan(plan)}


def unique_object(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def main(args):
    try:
        hashing = args == ["--hash"]
        require(hashing or (len(args) == 2 and args[0] == "--sha256"),
                "expected --hash or --sha256 PIN")
        plan = json.loads(sys.stdin.buffer.read().decode("utf-8"), object_pairs_hook=unique_object)
        if hashing:
            inspect_plan(plan)
            reply = {"status": "hashed", "sha256": plan_hash(plan)}
        else:
            reply = validate(plan, args[1])
    except Denied as exc:
        reply = {"status": "denied", "reason": str(exc)}
    except (ValueError, RecursionError):
        reply = {"status": "denied", "reason": "invalid JSON"}
    print(json.dumps(reply, separators=(",", ":")))
    return 1 if reply["status"] == "denied" else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

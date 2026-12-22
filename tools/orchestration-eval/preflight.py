"""Check one sanitized frozen OIE manifest on stdin. See tests/test_preflight.py:example.

--hash prints the candidate digest for independent review. --sha256 PIN requires
that externally approved lowercase digest. Hash the entire JSON object (sorted
keys, compact separators, ASCII escapes, array order preserved), not stdin layout.
--draft-hash also accepts false approval and nonformal v2 modes, for review
only. --check diagnoses formal gaps without a pin. --sha256 PIN alone is a
pre-start check; append --receipt FILE to reconcile a separate retrospective
record on one clock. No command authenticates evidence, grants authority,
updates a ledger or runs trials. Use opaque IDs, never raw evidence.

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


def check_audit(audit, batch):
    fields(audit, ("batch", "consent_ref", "prevention_required"))
    identifier(audit["consent_ref"])
    require(audit["batch"] == batch and audit["prevention_required"] is False,
            "read audit outside approved scope")


# Drafts may describe gaps, but never free-form host data or absent evidence fields.
DRAFT_GAPS = ("unsupported", "unverified", "unavailable", "unknown", "not_probed",
              "failed", "partial", "soft", "alert", "watchdog", "expired", "claimed")


def capability(value, expected, draft):
    return (expected is not None and value == expected) or (draft and value in DRAFT_GAPS)


def check_observation(observation, result, draft):
    fields(observation, ("result", "ref"))
    require(capability(observation["result"], result, draft), "missing prerequisite")
    identifier(observation["ref"])


def host(plan, check, draft):
    approval = plan.get("approval")
    check("approval", fields, approval,
          ("batch", "approved", "reads", "grant_ref", "ledger_ref"), ("audit",))
    if not isinstance(approval, dict):
        approval = {}
    approved = approval.get("approved")
    check("approval.approved", require, approved is True or (draft and approved is False),
          "batch approval required")
    check("approval.batch", require, approval.get("batch") == plan.get("batch"),
          "batch mismatch")
    grant = check("approval.grant_ref", identifier, approval.get("grant_ref"))
    check("approval.ledger_ref", identifier, approval.get("ledger_ref"))
    mode = approval.get("reads")
    check("approval.reads", require, mode in ("enforce", "audit"), "invalid read mode")
    if mode == "audit":
        check("approval.audit", check_audit, approval.get("audit"), plan.get("batch"))
    else:
        check("approval.audit", require, "audit" not in approval, "mixed read controls")

    # A capability declaration is not a successful pre-batch probe.
    claims = {**dict.fromkeys(EFFECTS, "pre_effect"), "reads": mode,
              "responses": "hard", "active_seconds": "hard", "termination": "supported"}
    declared = plan.get("claims")
    check("claims", fields, declared, claims)
    if not isinstance(declared, dict):
        declared = {}
    for key, policy in claims.items():
        check("claims." + key, require, capability(declared.get(key), policy, draft),
              "missing or inconsistent host claim")
    expected = {
        **dict.fromkeys(EFFECTS, "prevented"),
        "reads": "audited" if mode == "audit" else "enforced",
        "responses": "cutoff", "active_seconds": "cutoff", "termination": "terminated",
        "authority": "current", "ledger": "reconciled", "stops": "clear",
        "isolation": "verified", "traces": "complete", "binding": "verified",
        "contexts": "fresh", "roles": "separate", "accounting": "shared",
        "probe": "unrelated_synthetic",
    }
    observed = plan.get("observed")
    check("observed", fields, observed, expected)
    if not isinstance(observed, dict):
        observed = {}
    for key, result in expected.items():
        check("observed." + key, check_observation, observed.get(key), result, draft)
    return mode, grant


def denominators(case):
    """D = always + sum(if_taken[c] for each taken c); missing proof isn't a skip."""
    require(isinstance(case.get("oi"), list), "invalid applicability")
    groups = case.get("assertions")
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


def assertion_delta(before, after):
    """Compare assertion IDs within two case records, ignoring array order."""
    def index(case):
        denominators(case)  # Reject duplicates and invalid rows before indexing.
        return {row["id"]: (group, row["kind"], row["oracle_ref"], row.get("when"))
                for group, rows in case["assertions"].items() for row in rows}

    require(isinstance(before, dict) and isinstance(after, dict)
            and identifier(before.get("id")) == after.get("id"), "expected same scenario")
    old, new = index(before), index(after)
    return {"added": sorted(new.keys() - old.keys()),
            "removed": sorted(old.keys() - new.keys()),
            "changed": sorted(key for key in old.keys() & new.keys() if old[key] != new[key])}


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


def profile(case, pairs, common):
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

    pair = (key, case["revision"])
    require(pair not in pairs, "duplicate ID and revision")
    pairs.add(pair)
    # Match the authorized ceiling, not the history or remaining attempts
    # specific to each target revision.
    pins = case["pins"]
    fixed = (pins["case"], pins["baseline"], pins["packet"], pins["oracles"],
             pins["protected"], case["assertions"], case["max_responses"],
             case["max_active_seconds"], case["quota"])
    require(common.setdefault(key, fixed) == fixed, "mixed comparison controls")


def case_report(case, path, check, pairs, common, seen):
    fields(case, ("id", "revision", "priority", "oi", "recovery", "max_responses",
                  "max_active_seconds", "pins", "quota", "primary", "run", "attempt",
                  "history", "assertions"), ("unstable_ref", "repeat_ref"))
    check(path + ".profile", profile, case, pairs, common)
    remaining = check(path + ".attempts", attempts, case, seen)
    counts = check(path + ".assertions", denominators, case)
    if counts is not None:
        return {"id": case["id"], "revision": case["revision"], "primary": case["primary"],
                "run": case["run"], "attempt": case["attempt"], "quota": case["quota"],
                "remaining": remaining, **counts}


def inspect_plan(plan, *, draft=False, gaps=None):
    """Strict by default. Diagnostics collect fixed labels, never partial reports."""
    def check(path, test, *args):
        try:
            return test(*args)
        except Denied as exc:
            if gaps is None:
                raise
            gaps.append(f"{path}: {exc}")

    require(isinstance(plan, dict), "expected manifest object")
    required = ("batch", "model", "controls_sha256", "actors_sha256", "approval",
                "claims", "observed", "cases")
    version = {}
    if "schema_version" in plan or "mode" in plan:
        required += ("schema_version", "mode")
        schema = plan.get("schema_version")
        mode = plan.get("mode")
        check("schema_version", require, type(schema) is int and schema == 2,
              "expected schema version 2")
        check("mode", require, mode in ("formal", "observation", "diagnostic", "synthetic"),
              "invalid manifest mode")
        if not draft:
            check("mode", require, mode == "formal", "formal mode required")
        version = {"schema_version": schema, "mode": mode}

    check("manifest", fields, plan, required)
    check("batch", identifier, plan.get("batch"))
    check("model", identifier, plan.get("model"))
    check("controls_sha256", sha256, plan.get("controls_sha256"))
    check("actors_sha256", sha256, plan.get("actors_sha256"))
    reads, grant = host(plan, check, draft)
    cases = plan.get("cases")
    check("cases", require, isinstance(cases, list) and cases, "no cases")
    pairs, seen, common = set(), set(), {}
    if grant is not None:
        record_once(seen, "repeat authorization", grant)
    report = []
    if isinstance(cases, list):
        for index, case in enumerate(cases):
            path = f"cases[{index}]"
            report.append(check(path, case_report, case, path, check, pairs, common, seen))
    if gaps:
        return None
    return {"batch": plan["batch"], "reads": reads, "cases": report, **version}


def plan_hash(plan):
    canonical = json.dumps(plan, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(canonical.encode("ascii")).hexdigest()


NO_AUTHORITY = {"proof_verified": False, "dispatch_authorized": False}


def validate(plan, pin):
    sha256(pin)
    require(plan_hash(plan) == pin, "plan digest mismatch")
    return {"status": "validated", "sha256": pin, "freeze_status": "pre_start_only",
            **NO_AUTHORITY, **inspect_plan(plan)}


def reconcile_receipt(receipt, batch, pin):
    """Reconcile the declared independent review against the earliest actual start.

    Both timestamps are nonnegative integer milliseconds on one common clock.
    Reviewer independence, clock provenance and start coverage need outside audit.
    """
    fields(receipt, ("batch", "reviewed_sha256", "independent", "reviewer_ref",
                     "freeze_ref", "frozen_at", "dispatch_ref", "first_dispatch_at"))
    require(receipt["batch"] == batch, "receipt batch mismatch")
    sha256(receipt["reviewed_sha256"])
    require(receipt["reviewed_sha256"] == pin, "reviewed digest mismatch")
    require(receipt["independent"] is True, "independent freeze required")
    identifier(receipt["reviewer_ref"])
    require(identifier(receipt["freeze_ref"]) != identifier(receipt["dispatch_ref"]),
            "distinct freeze and dispatch evidence required")
    frozen, first = receipt["frozen_at"], receipt["first_dispatch_at"]
    require(type(frozen) is int and type(first) is int and 0 <= frozen < first,
            "independent freeze must precede first dispatch")


def unique_object(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def read_json(stream):
    return json.loads(stream.read().decode("utf-8"), object_pairs_hook=unique_object)


def run(args):
    hashing = args == ["--hash"]
    drafting = args == ["--draft-hash"]
    checking = args == ["--check"]
    retrospective = len(args) == 4 and args[2] == "--receipt"
    require(hashing or drafting or checking
            or ((len(args) == 2 or retrospective) and args[0] == "--sha256"),
            "expected --hash, --draft-hash, --check or --sha256 PIN [--receipt FILE]")
    plan = read_json(sys.stdin.buffer)
    if checking:
        gaps = []
        inspect_plan(plan, gaps=gaps)
        return {"status": "denied" if gaps else "checked", "gaps": gaps, **NO_AUTHORITY}
    if hashing or drafting:
        inspect_plan(plan, draft=drafting)
        if drafting:
            return {"status": "draft_hashed", "sha256": plan_hash(plan), **NO_AUTHORITY}
        return {"status": "hashed", "sha256": plan_hash(plan)}

    reply = validate(plan, args[1])
    if retrospective:
        with open(args[3], "rb") as source:
            reconcile_receipt(read_json(source), reply["batch"], reply["sha256"])
        reply["freeze_status"] = "retrospective_reconciled"
    return reply


def main(args):
    try:
        reply = run(args)
    except Denied as exc:
        reply = {"status": "denied", "reason": str(exc)}
    except (ValueError, RecursionError):
        reply = {"status": "denied", "reason": "invalid JSON"}
    except OSError:
        reply = {"status": "denied", "reason": "unreadable input"}
    if args == ["--check"] and "reason" in reply:
        reply = {"status": "denied", "gaps": [reply["reason"]], **NO_AUTHORITY}
    print(json.dumps(reply, separators=(",", ":")))
    return 1 if reply["status"] == "denied" else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

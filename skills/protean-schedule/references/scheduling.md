# Scheduler protocol

## Prepare the request

From the Skill directory, pipe one UTF-8 JSON object to `python -B scripts/schedule.py` (default) or `node scripts/schedule.mjs`. Both use only standard libraries, read stdin, print JSON, and never dispatch work or write files. Exit 0 means structurally valid; exit 1 reports an error. Do not retry invalid input under another runtime.

Extract structured fields from the current task notes, not an old schedule. Normalize natural language and fenced YAML yourself. Do not evaluate commands embedded in documents. Example:

```json
{
  "strategy": "barrier",
  "max_parallel": 3,
  "worker_limit": 2,
  "tasks": [
    {"id":"T0001","write_targets":["src/model"]},
    {"id":"T0002","write_targets":["src/view"]},
    {"id":"T0003","depends_on":["T0001"],"shared_resources":["test-db"]},
    {"id":"T0004","depends_on":["T0002","T0003"],"checkpoint":"human: approve rollout"}
  ]
}
```

The wave preview is `[["T0001","T0002"],["T0003"],["T0004"]]`. Use the same nested arrays in the YAML block of `waves.md`. Display W01, W02, etc. by position. Include the requested policy, actual strategy, limits, source paths and fingerprint, checkpoint map, and any unresolved risks. Do not duplicate task definitions or live progress.

## JSON fields

Unknown fields are rejected. Use unique keys. Numeric inputs are integers up to one billion. All arrays below contain nonempty strings unless otherwise stated.

| Request field | Meaning |
| --- | --- |
| `tasks` | Nonempty array of task objects in stable source order. |
| `operation` | `generate` by default; `reschedule` rebuilds from current inputs. `validate` requires `waves`. `explain` adds reasons and validates waves if provided. |
| `strategy` | `barrier` (default), `ready`, `serial`, or `auto`. Auto chooses serial for one slot, barrier for checkpoints, otherwise ready. |
| `max_parallel`, `worker_limit` | Positive user and environment caps. The lower wins. An omitted limit defaults to the task count. Serial forces one. |
| `progress` | ID to state: `pending` (default), `running`, `completed`, `failed`, `blocked`, or `waiting`. Use verified current state, never labels copied blindly from a plan. |
| `source` | Optional string covering non-structured inputs. For saved schedules, include exact relevant task text or a deterministic digest of sorted paths and contents, not just a filename. |
| `source_fingerprint` | Previous digest for freshness checks. Always pass it when checking a persisted schedule. |
| `waves` | Array of nonempty arrays of task IDs. For validation, include exactly the pending, nonblocked tasks once. An empty schedule is valid if none remain. |

| Task field | Meaning |
| --- | --- |
| `id`, `title` | Required unique ASCII ID (letters, digits, underscore, hyphen); optional nonempty title. Preserve existing IDs. |
| `depends_on`, `after` | Hard task prerequisites and user-imposed order, respectively. Both gate starts. |
| `verification_requires` | IDs required for final acceptance but not initial work. Their completion also gates consumers. Break mutual final checks out into an integration task. |
| `write_targets` | Concrete project-relative paths; serialize equal paths and directory/child overlaps. Normalize aliases, case, dot segments and globs to actual targets first. |
| `shared_resources` | Exclusive resource keys such as a database, port, registry, or mutable API contract. Exact matches conflict. |
| `conflicts_with` | Explicit incompatible peers. One declaration excludes overlap in both directions. |
| `priority` | Soft preference; higher goes first, ties follow input order. Defaults to zero. Never overrides a constraint. |
| `duration` | Optional positive estimate in one common unit. Omit when not grounded. |
| `checkpoint` | Nonempty instruction, e.g. `human: approve schema` or `verify: contract tests`. The coordinator enforces it, not the calculator. |

## Interpret results safely

- On `valid: false`, resolve the reported error first. A cycle diagnostic lists unresolvable nodes, possibly including downstream consumers. Do not delete constraints silently. On success read warnings and blockers too.
- `waves` is a greedy preview assuming current workers finish and future checks pass. `next` alone considers live locks and available slots. In ready mode recompute after state changes; do not force preview boundaries. In barrier mode preserve the active group until all members are verified. Never advance past a failed barrier without the user's failure policy.
- At a checkpoint, stop new starts until the required evidence or explicit human approval arrives. Use `waiting` for a global hold. Do not mark a task completed before its verification prerequisites and checks pass. Never infer that a missing approval was granted.
- `blocked` includes failed or blocked roots and their dependents, except still-running owners. `verification_blocked` lists running IDs whose final acceptance depends on a failed or blocked prerequisite, in input order. They still occupy slots and locks. Neither they nor their consumers may be accepted. Failed hard start prerequisites remain invalid for an active task. Independent branches are candidates only within the authorized failure policy. Record results through the execution coordinator, not here.
- `logical_parallel` is the peak width of the uncapped greedy preview after conflicts, not a theoretical maximum. `effective_parallel` applies present caps. For `explain`, `reasons` lists direct hard gates, verification needs, and conflicts.
- `impact` counts unique downstream tasks in the full graph. `critical_path` covers outstanding schedulable work, ignoring resource delays, active worker time, and gate wait times. With durations for all pending work, `critical_duration` gives a dependency-only bound; otherwise it is null and the path is structural.
- Fingerprints are SHA-256 of compact UTF-8 JSON with recursively sorted keys, preserving array order and omitting operation, progress, waves, and the prior fingerprint. Reuse the same requested strategy and input representation. A missing digest cannot prove freshness. On drift inspect changes, recheck affected results, then explicitly reschedule. Only rescheduling may replace a stale digest.
- To resume, compare original groups to current state, remove completed, running, and blocked entries from the validation projection and omit empty groups. Reconcile the original barrier and checkpoint obligations separately. Do not rewrite an accepted schedule merely to reflect progress.

## Check the calculators

Run [Python tests](../tests/test_schedule.py) with `python -B tests/test_schedule.py` and [JavaScript tests](../tests/test_schedule.mjs) with `node tests/test_schedule.mjs`. Both consume the [same cases](../tests/cases.json).

## Verification feasibility

Never start a consumer before hard prerequisites finish. For final checks, reserve providers first, then reconsider consumers that fit the same group without writer conflicts. This is a conservative preview even in ready mode; it does not make verification a hard start edge. Serial execution finishes providers first. Validate supplied groups as unordered sets: reject a pending verification prerequisite stranded in a later group.

When an existing worker needs a pending provider, it still owns its slot and locks. A barrier, checkpoint, exhausted capacity, or incompatible resource can prevent progress. On a `verification stall` warning, hold new starts and reconcile the active work. Consider changing order, increasing approved capacity, or extracting an integration task with approval. The greedy preview cannot prove arbitrary runtime liveness; always recheck live locks before dispatch.
## Raw input checks

Pass one UTF-8 JSON document without a BOM. Reject repeated keys at every depth (including equivalent escapes), malformed bytes, unpaired surrogates, and non-finite numbers before trusting any fields. Reject duplicate keys in the original YAML or JSON before normalization too: an already parsed object cannot recover overwritten fields. Both test runners use [raw CLI cases](../tests/cli-cases.json) in addition to object-level tests.

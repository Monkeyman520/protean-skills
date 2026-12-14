# Control-flow contract

Normalize one loop to a UTF-8 JSON object on stdin. From this Skill directory run `python -B scripts/validate.py` or `node scripts/validate.mjs`. The [Python](../scripts/validate.py) and [Node.js](../scripts/validate.mjs) validators inspect data only. Exit 0 returns `valid: true` with entry, scope, stage count, limits and gate IDs. Exit 1 returns `valid: false` and the first error. Correct the cause, not the runtime.

## Fields

- Workflow: required `entry` and nonempty `steps` array. Optional `name`, `scope` (task by default, wave, or run), `max_steps` (default 50), and `required_approvals`. Unknown keys are invalid.
- Step: unique `id` using ASCII letters, digits, underscores or hyphens, and a nonblank `action`. Optional `params` is an inert object. Use the exact action `human` for approvals. Never disguise a gate as another action.
- `on_success` and `on_failure` each name a stage ID. Omitted success ends the branch with a candidate result. Omitted failure stops unsuccessfully. Only an observed failure or explicit human rejection may use the failure edge; absence of an answer always pauses.
- `max_attempts` caps total visits to this stage per loop instance, including re-entry. Counts and budgets are positive safe integers. Every cycle must traverse a stage with an explicit cap, even if an outer budget exists.
- `requires_approval` on a step lists human IDs that must approve before that step. Workflow `required_approvals` lists human IDs required for every successful exit. By default all human steps are globally required. To scope a gate to a branch, explicitly list global gates (possibly none) and name the local gate on every protected operation. Every human gate must protect something.

## What static checks establish

1. References exist, every stage is reachable, and every stage has a route toward a successful exit. At least one success route fits the step budget. Failures can still exhaust it.
2. Removing all explicitly capped stages must leave no cycle. A cap on one branch does not bound a separate return path.
3. For each gate, remove only its approval edge. If a protected stage or required success exit is still reachable, reject the bypass. Rejection paths are included.

Static validity cannot prove permissions, available tools, fresh evidence, or successful termination. Enforce those at runtime. Validate the same graph the user approved; do not weaken a gate or change an action to obtain a pass.

## Runtime obligations

Reserve against both local and shared limits. Keep counters across retries and pauses. Check before re-entry, stop on exhaustion, and report the last result. After two attempts with unchanged evidence and no meaningful progress, stop earlier. No reset by nesting, renaming a stage, or resuming.

At a human gate present the artifact version, exact question, and held work. Stop without polling. An explicit rejection may lead to approved rework, never approval. Invalidate approval when the material it covered changes. A previous visit to the gate is not sufficient after a revision.

Tests: [Python](../tests/test_validate.py) and [JavaScript](../tests/test_validate.mjs) use the [same cases](../tests/cases.json). Run `python -B tests/test_validate.py` and `node tests/test_validate.mjs` from this Skill directory.

## Raw input checks

Pass one UTF-8 JSON document without a BOM. Reject repeated keys at every depth (including equivalent escapes), malformed bytes, unpaired surrogates, and non-finite numbers before trusting any fields. Reject duplicate keys in the original YAML or JSON before normalization too: an already parsed object cannot recover overwritten fields. Both test runners use [raw CLI cases](../tests/cli-cases.json) in addition to object-level tests.

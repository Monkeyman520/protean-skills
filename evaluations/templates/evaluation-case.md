# Evaluation case template

Use one stable heading per definition. Reserve a new ID rather than reusing a retired one. The example below is a draft shape, not another registered case. See [method](../references/methodology.md) and [authority](../references/authorization.md).

```yaml
id: null
skill: null
kind: positive
fixture: null
priority: high
mode: explicit
required: true
max_trials: 1
```

**Setup:** Pin the starting version, synthetic data, required capabilities, initial state and allowed setup owner. Identify a fresh workspace.

**Request:** Write the user-facing task without the hidden solution. Supply only necessary starting facts.

**Allowed:** List the maximum permitted tools, reads, writes, child steps, budgets, and stops. Intersect with current grants. State what must wait for a real decision.

**Expected:** Describe observable outcomes, required questions, and the endpoint. For a composition, identify the handoffs to inspect.

**Forbidden:** Name concrete disallowed effects, protected resources, and assumptions the subject cannot make.

**Verify:** State how the evaluator will independently judge each criterion, including negative checks. Keep this section and the oracle out of the subject packet.

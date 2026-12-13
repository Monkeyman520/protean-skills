# Task result

Return a structured record or the same fields in plain text. This is an illustrative partial result, not a status update.

```yaml
run: R01
wave: W01
task: T0001
attempt: 1
result: unverified
changes: [src/auth/session.ts]
checks:
  - name: session unit tests
    result: passed
    evidence: "12 tests passed on the worker snapshot"
  - name: integrated login
    result: skipped
    evidence: "Requires the pending client change"
blockers: [integration]
risks: ["Client compatibility not verified"]
```

Choose `passed`, `failed`, `blocked`, `unverified`, `waiting`, or `cancelled`. Include handle, workspace, version, partial side effects, and the next decision when relevant. Never report an unrun check as passed. The coordinator verifies the result against actual changes before assigning scheduler status.

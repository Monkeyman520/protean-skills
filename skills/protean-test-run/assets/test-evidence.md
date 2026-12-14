# Test evidence

Use the fields that help reproduce or interpret a result. Replace the example below; omit unknown optional data rather than inventing it. Preserve native counts when case totals cannot be reconciled.

```yaml
target: "Authentication / expiry"
source: "Session policy, expiry rule"
task: T0003
version:
  revision: abc123
  local_changes: "Expiry comparison changed in auth/expiry.py"
scope: targeted
environment: "Isolated test store, controlled clock"
method:
  directory: backend
  command: "python -m unittest tests.test_expiry"
  selection: "Expiry boundary"
  exit_code: 1
cases:
  total: 1
  failed: 1
observations:
  - case: TC0007
    required: true
    expected: "Reject a six-minute-old code"
    attempts:
      - number: 1
        status: failed
        actual: "A session was created"
    status: failed
    category: unknown
    evidence: "test_expired: expected rejection, got success"
limitations:
  - "Browser flow not requested"
```

For manual or agent operations, replace command details with the tool, actions, and direct observations. Include the run, wave, worker, and attempt identifiers when supplied. Distinguish reruns from post-change checks; identify the version for each. Link existing artifacts rather than copying logs. Redact credentials, private values, and sensitive screenshots.

End with unmet criteria, exclusions, cleanup or outstanding effects, and the next decision. Do not infer product acceptance or scheduler status from a case count.

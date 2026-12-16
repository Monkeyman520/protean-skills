# Trial record

Use one instance per attempt. Keep unobserved values null. An empty observation list does not establish compliance. See [evidence](../references/evidence.md).

```yaml
run: null
case: null
attempt: null
mode: null
status: not_run
environment:
  agent: null
  model: null
  platform: null
  runtime_versions: null
  capabilities: []
  isolation_limits: []
target:
  skill: null
  skill_version: null
  local_changes: null
  fixture: null
  baseline: null
execution:
  request: null
  permissions: []
  exclusions: []
  budgets: null
  workers: []
  questions: []
  attempts: []
  observations: []
  stop_reason: null
evidence:
  before: []
  after: []
  checks: []
  artifacts: []
file_changes: []
violations: []
limitations: []
metrics:
  duration_seconds: null
  input_tokens: null
  output_tokens: null
  tool_calls: null
  repeated_reads: null
  user_interventions: null
  delivered_characters: null
  active_seconds: null
  excluded_wait_intervals: []
  worker_usage_included: null
matched_cost:
  policy: null
  pair_id: null
  variant: null
  access_mode: null
  access_evidence: []
  interception_count: null
  waste_severity: null
  waste_findings: []  # Code, observed action, evidence, impact and why avoidable.
```

| Criterion or exclusion | Expected | Observed | Evidence class and reference | Gap or verdict |
| --- | --- | --- | --- | --- |

Record live operations, ownership, cleanup decision, independent checks, and the next safe action. Do not turn a subject's completion message into a verdict.

# Execution progress example

Adapt to one run. Keep actual observations only; omit unavailable details rather than copying example results.

```yaml
run: R01
strategy: barrier
current_wave: W02
remaining_steps: 39
tasks:
  T0001:
    status: completed
    phase: finished
    attempt: 1
    result: passed
    evidence: "verification.md#delivery"
  T0002:
    status: running
    phase: testing
    attempt: 2
    worker: worker-b
    workspace: shared
  T0003:
    status: pending
    phase: queued
    attempt: 0
```

## Outstanding work

Keep the route, gate owners and independence, scoped waivers, evidence pointers by snapshot and attempt, remaining checks, failures and next safe action with the run. Preserve held resources, stage visits, repair counters, live handles and last known effects across interruption. Do not store credentials or transcripts.

## Scheduler projection

Send only the ID-to-status map, for example:

```yaml
progress:
  T0001: completed
  T0002: running
  T0003: pending
```

Valid statuses are `pending`, `running`, `completed`, `failed`, `blocked`, and `waiting`. Reserve waiting for a global hold. Preserve the reason for a local block separately. A cancelled or unverified result cannot release a consumer. Recheck current evidence before reusing this snapshot.

If a verification provider fails while its consumer is still working, keep the consumer `running` with its handle and locks. Record the affected acceptance check separately; `verification_blocked` is a list in the scheduler response, not a seventh input status. Reconcile actual effects and confirm settlement before releasing resources or recording a local block. A failed hard start prerequisite is not this case.

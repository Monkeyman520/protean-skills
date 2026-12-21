# Failure and recovery

## Classify before acting

| Evidence | Response |
| --- | --- |
| Known pre-launch rejection | Correct arguments once within scope. Queue capacity refusals rather than spending a repair attempt. |
| Lost acknowledgement, timeout, or unknown worker state | Reserve affected paths and resources. Inspect the handle, partial changes, and external effects. No replacement until the original is confirmed stopped. |
| Missing environment, credential, authority, or mandatory capability | Report blocked and request the prerequisite. Do not install, grant permissions, or bypass checks. |
| Failing test or command | Separate baseline failure, broken check, environment issue, and change-induced defect. Preserve output and compare to an applicable baseline when permitted. |
| New defect with a known cause | Repair only if the policy and write scope allow it. Recheck the affected paths, then the combined change. |
| Unexpected shared write or contract conflict | Freeze conflicting starts. Reconcile ownership and actual diffs, including untracked files. Preserve all parties' work. Ask before a consequential replan. |
| Missing proof or integration | Mark unverified and hold consumers. Do not substitute a worker's success message for observed evidence. |
| Cancellation | Stop new starts. Safely settle or cancel in-flight workers if supported and authorized. Report uncertain effects and live handles. |

With a failed barrier, let unaffected peers finish safely and pause before another group. Under ready scheduling continue independent branches only when allowed, never through a global hold. If a required gate is impossible to satisfy, stop rather than silently dropping it.

## Resume without replay

1. Recover the run, scope, route, current user instructions, independence, gate owners, scoped waivers, attempts and remaining budget. Reconcile completed and pending gates against actual evidence. Recover a lost contract or pause; neither a saved plan nor old permission grants execution.
2. Compare task definitions, source fingerprint, workspace, dependencies, actual outputs, environment, and prior evidence. Identify changed consumers. Reuse only results that still apply.
3. Reconcile every running attempt. Distinguish not started, partially applied, fully applied but unchecked, and verified. Query an authoritative receipt for external effects. If the result is unknowable, pause rather than repeat a non-idempotent operation.
4. Keep completed items with current evidence. Preserve failed, unverified, cancelled, and paused outcomes separately from scheduler state. Reset a task to pending only after an authorized retry or reassessment and confirmed release of its prior writer.
5. Recompute outstanding eligibility. Preserve original barriers and version-bound approvals. Start at the first unmet obligation, not the beginning of the workflow.

Retries count across sessions, nested scopes, and replacement workers. Keep the same identity for the same attempt. Increment only for a new attempt. Repeated failure with no new evidence, exhausted budget, or missing authority ends automatic recovery.

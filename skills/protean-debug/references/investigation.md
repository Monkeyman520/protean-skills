# Choose an investigation method

Preserve a comparable failing observation: target, input, timing, expected outcome, actual outcome, and the first relevant error. Redact private values and keep only the necessary trace.

- **Quick:** follow the failing assertion or error to the first violated invariant. Confirm the actual inputs and caller contract; the last stack frame may only report the symptom.
- **Focused:** compare a working and failing case. Hold all but one relevant condition fixed, then narrow the input or trace the boundary where results first diverge.
- **Deep:** correlate a small number of comparable traces across components. Separate shared state, ordering, version, and environment. Stop broad collection when a smaller observation can distinguish the remaining causes.

| Situation | Useful comparison | Avoid concluding |
| --- | --- | --- |
| Failing test | Actual expectation, selected case, fixture, and product response | A failed command proves a product bug |
| Intermittent result | Same input and build with isolated versus shared state; retain every attempt | One clean rerun means fixed |
| Slow operation | Same workload, build settings, cache state, resource limits, and measurement window | Different environments establish a regression |
| Integration fault | Compare what leaves one component with what the next receives | The component reporting the error caused it |
| Version regression | Compare allowed snapshots with the same trigger and prerequisites | The most recent commit is responsible |

Prefer existing tests, logs, traces, measurements, or a permitted user interaction. Check hooks and side effects before replaying anything. Do not switch revisions in an active workspace, repeat a mutation after uncertain completion, or log credentials. If blocked, identify the smallest additional observation needed.

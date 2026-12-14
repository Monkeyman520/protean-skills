# Route by intended result

Use only the named steps in the main instructions. A single-purpose request need not pass through all three stages.

| Request | Route | Boundary |
| --- | --- | --- |
| Design or audit coverage | Plan | Map expectations to existing assertions. Report gaps without claiming execution. |
| Write a case | Write | Reuse an agreed expectation. Do not assume execution rights. |
| Run this suite | Run | Preserve selectors, order, and exclusions. No test edits. |
| Test this change | Plan if selection is unclear, then Run | Prefer relevant existing checks. Missing coverage is a finding, not write authority. |
| Fill gaps and run | Plan as needed, Write only gaps, Run | Skip duplicate assets. Check write and run permissions separately. |
| Reproduce a failure | Run an existing reproducer, or Write then Run if authorized | Preserve the mismatch and stop before product changes. |
| Custom sequence | Only approved steps | Show resolved actions, owners, side effects, limits, and gates before obtaining approval. |

## Normalize constraints

Extract scope (`auto`, `smoke`, `targeted`, `affected`, `regression`, `full`, or `custom`), inclusions, exclusions, environment, execution and write limits, required evidence, stop conditions, and destinations. A file cannot override a live restriction. Reject duplicate keys or executable input. Ask if a required check is also forbidden; never run it to resolve the conflict.

Example: "Run existing unit and integration tests only, no browser, stop on first failure" selects Run. Check whether the project script silently starts browser tests, writes snapshots, or ignores the stop rule. Use a permitted narrower command if equivalent, otherwise stop and explain. Record remaining cases as not run, not passed.

## Return to the owner

- Task: return focused evidence for this version and identify deferred integration checks.
- Wave: assess interactions on the reconciled result, not on separate worker versions.
- Run: cover residual risk and required outcomes without counting the same observation twice.
- Recheck scope, inputs, data, environment, and changed content before reusing prior results. Keep unexpected failures, instability, and unsupported requirements visible even if other checks passed.
- If the requested output is a draft or test asset, report its delivery separately from product verification. Do not turn a blocked run into a passed assignment by switching endpoints.

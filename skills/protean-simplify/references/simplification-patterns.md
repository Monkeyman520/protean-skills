# Evaluate simplification candidates

Compare what a reader must track before and after across both the changed code and its callers.

| Candidate | Prefer | Preserve or investigate first |
| --- | --- | --- |
| Nested branches | Early returns for independent guards | Error precedence, cleanup, and evaluation order |
| Repeated state | Derive a value from one authoritative source | Snapshots, intentional caching, or independent lifetimes |
| Duplicate logic | Share one rule with a stable meaning | Similar-looking rules that evolve independently |
| Wrapper or adapter | Remove a pass-through with no remaining responsibility | Compatibility, tracing, validation, and ownership boundaries |
| Unused path | Remove only with evidence it is unreachable | Configuration, runtime registration, generated consumers, and old clients |
| Tests and comments | Clarify intent and eliminate proven duplication | Distinct cases, assertions, edge conditions, and explanations of constraints |

Use the project's idioms. Prefer descriptive intermediate values over dense expressions when they clarify policy. Avoid unrelated formatting or renaming. A new abstraction should remove more concepts than it adds.

For a bounded change, report a concrete contrast such as "one derived total instead of two independently updated totals". For a quantitative goal, define the baseline, unit, exclusions, and comparable measurement. Explain remaining complexity and any shortfall; never optimize line count at the expense of behavior.

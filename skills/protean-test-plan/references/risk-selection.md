# Select tests by risk

Respect explicit choices first. A scope describes what to cover, not how to execute it. A browser journey can be a smoke test; a unit suite can be part of regression testing.

| Scope | Select |
| --- | --- |
| `auto` | Start close to the changed behavior. Widen when callers, persistent state, compatibility, or expensive failures make local evidence insufficient. |
| `smoke` | A few critical paths showing that deeper testing is meaningful. |
| `targeted` | The specified behavior, defect, or named cases. Surface adjacent risks separately. |
| `affected` | Changed contracts and their consumers, including shared fixtures and configuration. |
| `regression` | Previously working behavior at risk, known defects, and important invariants. |
| `full` | Enumerate the complete agreed suite and environments. State exclusions or missing access, not an unqualified all-clear. |
| `custom` | Follow the agreed selection, ordering, gates, and stop policy. Clarify contradictory requirements. |

## Choose an observation

1. Identify a plausible failure, its impact, how widely it can spread, and whether it is reversible. Do not score risk by line count.
2. Check whether an existing assertion would detect it. Add a scenario only for a real gap.
3. Prefer a public behavior at the narrowest reliable boundary. Cross a real boundary when that interaction is the risk. Consider invalid input, exact edges, retries, simultaneous changes, and recovery where relevant.
4. Distinguish contract tests (required behavior) from characterization (observed baseline). Do not turn an accidental behavior into an acceptance rule.

Examples: use independently calculated examples for a discount; exercise rollback against an isolated store for transactions; check both producers and consumers for a response change. For a UI change, include the real interaction when component results cannot prove navigation or focus. For a migration, check existing data, mixed versions, and recovery before suggesting any live run.

If a policy says only "expires after five minutes", the edge is ambiguous: test clearly before and after expiry, and ask which outcome is required at exactly five minutes if it changes acceptance. An explicit comparison already decides the edge: "invalid after more than five minutes" means exactly five minutes is still valid, so test that case directly. If the timing precision is unknown, do not invent the nearest neighbors; ask for the granularity instead.

# Choose review lenses

Start from the change and likely consequences. Inspect related callers, data, and tests only as far as needed to substantiate a claim. Record any required lens that was not covered.

| Lens | Inspect when | Evidence to seek |
| --- | --- | --- |
| Correctness | Rules, calculations, or transitions change | A reachable input, violated invariant, or wrong output |
| Maintainability | Branches, state, or duplication grow | A concrete change now requires inconsistent updates |
| Architecture | Ownership or dependencies move | A broken boundary, dependency cycle, or misplaced responsibility with consequences |
| Reliability | Operations can fail or be repeated | Lost cleanup, inconsistent state, or a retry that changes the result |
| Security | Permissions or sensitive data handling change | Conformance with documented access, privacy, and logging requirements |
| Performance | Work scales with input or usage frequency | Extra work on an affected path and representative measurements when needed |
| Compatibility | Public contracts, formats, or persistent data change | A consumer, existing record, or mixed-version flow no longer works |
| Concurrency | Shared state or asynchronous operations change | A possible ordering under the actual synchronization rules and its effect |
| Test quality | Behavior or coverage changes | Would a relevant assertion catch the wrong outcome? |
| Project standards | Applicable local rules exist | The precise rule, its scope, exceptions, and impact of a violation |

For a deletion, check remaining callers and registration by name as well as direct imports. For a migration, inspect compatibility during transition as well as the final schema. For a small text change, do not invent unrelated review work.

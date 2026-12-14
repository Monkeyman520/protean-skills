# Group by outcome

Read the actual deltas, not just a file list. Name the result of each group in one sentence. Ask what can be understood, verified, or reverted together without breaking the rest.

- Keep a behavior with its direct tests, necessary configuration, types, and documentation. Keep a dependency declaration with its corresponding lockfile change. Do not separate all tests from their features mechanically.
- Split independent defects, unrelated formatting, standalone documentation, and prerequisite refactoring that can stand on its own. Protect user settings. Do not invent a fixed number of groups.
- For shared files identify exact independent hunks and their starting index. If two edits depend on the same lines, combine only within approval or stop for a decision. Do not reconstruct working files to force a split.
- Order prerequisites before consumers. For an incompatible transition prefer verifiable expansion, migration, and removal steps when the actual changes support them. Combine inseparable cycles only with approval. Never silently change an explicit grouping requirement.
- Check that the union of selections covers every intended change exactly once and excludes all protected content. Re-evaluate offsets and dependencies after each actual commit.

A task can produce multiple coherent commits; a commit can span tasks. Grouping by task or wave is an explicit boundary, not evidence of correctness. Flag unsafe intermediate states even if the final tree works.

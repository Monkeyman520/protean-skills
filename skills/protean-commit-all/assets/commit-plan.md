# Commit plan

Use a short list for simple work. Replace the illustrative groups with checked selections. Include the repository, worktree, branch, actual parent or unborn state, and protected index and working changes in the handoff.

```yaml
timing: final
grouping: logical
approval: batch
verification: auto
staged_policy: preserve
commits:
  - id: C0001
    message: "refactor(time): centralize timestamp conversion"
    tasks: [T0001]
    paths: [src/time.ts, tests/time.test.ts]
  - id: C0002
    message: "fix(session): honor the configured expiry"
    depends_on: [C0001]
    tasks: [T0002, T0003]
    paths: [src/session.ts, tests/session.test.ts]
excluded:
  - path: notes.txt
    reason: pre-existing personal notes
```

For shared files identify the exact hunks, before versions, and omitted changes separately. Record required checks, isolation, order constraints, expected intermediate behavior, and approval boundaries. Pin the actual staged snapshot for each group just before committing. This plan is not permission.

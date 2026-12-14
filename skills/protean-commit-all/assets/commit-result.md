# Commit result

Use actual Git history and observations. Replace the example values. Show short IDs to people and retain full object IDs for recovery.

```yaml
id: C0002
tasks: [T0002, T0003]
branch: refs/heads/main
parent: "1234567890123456789012345678901234567890"
commit: "abcdef0123456789abcdef0123456789abcdef01"
subject: "fix(session): honor the configured expiry"
result: passed
changes:
  modified: [src/session.ts, tests/session.test.ts]
verification:
  content: passed
  behavior: unverified
remaining:
  - path: notes.txt
    reason: protected personal notes
```

Here only content was required. Report the actual gate policy, worktree, index and residual state, omitted evidence, hook effects, and outstanding groups. A created commit with unexpected content is not a passed result. Use no invented ID for an uncertain operation. A local receipt is not evidence of a push, release, or product acceptance.

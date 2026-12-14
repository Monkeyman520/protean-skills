# Git snapshot contract

Optional read-only helper. Use [Python](../scripts/git_snapshot.py) first (Python 3.12+), or [JavaScript](../scripts/git_snapshot.mjs) with Node.js 22+ when selected or Python is unavailable. From the target worktree root, run the script by its absolute path with `python -B` or `node`. Supply a single UTF-8 JSON object on stdin. No positional arguments, shell interpolation, arbitrary revision input, or workspace writes. Requires a trusted local Git with `--no-lazy-fetch` support. Do not change runtimes to override a refusal.

## Requests

Use unique keys and exactly these fields. Fingerprints and receipts are lowercase 64-digit hex strings. Keep them in trusted coordinator context, not in the working tree.

| op | Other required fields | Assertion |
| --- | --- | --- |
| snapshot | None | Observe this repository and worktree. Inspect blockers even on success. |
| compare | fingerprint | The current state still matches this prior snapshot. |
| validate | fingerprint, paths, message | The reviewed post-stage snapshot is current and its complete staged path set exactly matches the nonempty approved list. Return a receipt. |
| verify | receipt | The current commit has the expected single parent (or no parent for an initial commit), branch, complete candidate tree, and message. The index matches that tree and covered working content is unchanged. |

Use literal unique root-relative file names, forward slashes, no dot segments or Git metadata. Include both ends of a rename. Message is the exact expected text with LF separators and no terminal newline. Verification removes one final LF from the stored message. It does not validate authorship, signatures, approval, or behavior.

1. Request `{"op":"snapshot"}` before selection. Compare the fingerprint before writing. A successful compare is not a lock.
2. After separate authorized staging, snapshot again. Inspect the **actual cached content** against the approved hunks and compare protected state with the starting point. Do not bless new content just by refreshing a fingerprint.
3. Pass that reviewed fingerprint, exact paths, and message to validate. Immediately before the separate commit, recheck authority and state. Never treat a receipt as permission.
4. Verify the receipt immediately afterward. On any mismatch, reconcile history, hook changes, and residual state before proceeding. No automatic rollback or retry.

## Responses and limits

Exit 0 returns `ok: true` and `state`, plus `receipt` for validate. State contains a repository/worktree identity digest, full branch ref or null, HEAD ID or null, blocked markers, index and work digests, combined fingerprint, and UTF-8 byte-sorted path lists: staged, unstaged, untracked, partial. Partial means a staged path also differs on disk or was re-created. Trees hash sorted path, mode and blob identity; this is not a Git tree ID. The receipt binds the fingerprint and expected message, not an authentication secret.

The disk comparison reads raw regular-file bytes without applying clean filters or line ending conversions. This can conservatively flag extra differences. Windows retains the indexed executable bit. Ignored untracked files, empty directories, timestamps, and remote state are out of scope. Reading all covered files requires authority. Use a trusted installation, repository configuration and environment. No project hooks, optional locks, external diffs, text conversion, or lazy fetching are requested.

Exit 1 returns `ok: false` and an error. Treat drift, blocked operations, scope or commit mismatch, invalid input, Git or I/O errors as stops. Conflicts, alternate Git location variables, unusual index flags, gitlinks, symlinks, non-UTF-8 names, backslashes, nested repositories, files above 64 MiB, and other unsupported states may refuse the whole snapshot. Detached HEAD is observable but not eligible. Resolve unsupported states explicitly; never assume an empty change set.

Observations are not atomic. Serialize writers and check live operations separately. If neither runtime is available, disclose manual Git checks and proceed only where equivalent evidence and exact preservation are possible.

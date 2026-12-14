# Protect the index

Read machine-readable status with all relevant untracked files, then inspect staged and unstaged differences separately. Prefer NUL-delimited records where supported; never split filenames on whitespace. With no HEAD, compare against the initial empty tree using Git's staged diff without naming HEAD.

- Preserve the initial index by default, including user selections on the same path. Explicit inclusion is limited to the named content. Never unstage another change to make a group easier to commit.
- A complete file update replaces its index entry with the working version after Git conversions. Check clean filters, line endings, mode, and the entire candidate. Pass literal repository-relative paths as separate arguments, for example with Git's global `--literal-pathspecs` and an option terminator. A directory still selects a subtree.
- A separate unrelated staged entry may remain during standalone staging. Report that a subsequent whole-index commit would include it. For a batch that cannot commit its exact group, pause before changing the index.
- Do not improvise with an alternate index, stash, reset, or path-limited commit. Advancing HEAD changes what an untouched index represents. Special entries, sparse paths, and unresolved conflicts require reliable handling or a stop.

After staging, check the new cached diff against the intended delta from the original index. Also check residual work and the original branch and HEAD. A failed command may have partial effects; preserve the state for reconciliation.

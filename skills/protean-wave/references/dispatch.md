# Dispatch rules

## Before launch

- Establish each task's source version, active prerequisites, verification needs, resource locks, permitted effects, and remaining budget. Inspect actual files and contracts, including changes outside the last commit. A missing schedule is not permission to guess.
- With a saved schedule, validate the fingerprint and original checkpoint obligations. Send only the task-to-status mapping as scheduler progress. Hold any proposed start not safe in the live workspace.
- Shared is the default. One writer per mutable target, including registries, generated clients, lockfiles, and progress records. Separate outputs where possible. Serialize only unsafe overlap when permitted. Ask before changing ownership.
- For isolated workers, check the starting snapshot includes required local changes. Name the destination and integration owner. Isolation does not remove database, port, API, or merge risks. Preserve unintegrated work on failure. Never assume permission to create, merge, commit, or delete a worktree.

## Bound the group

Use the smallest of the granted parallel limit, confirmed host capacity, free slots and available work. Respect rate and stage budgets. Queue excess authorized starts; a capacity refusal is not a task failure. Serial fallback changes timing, not worker identity. Never simulate a required independent writer inline. Block if authorized isolation cannot be provided.

Dispatch all eligible workers in one concurrent batch when supported. Each gets only its packet and task-specific context, not sibling transcripts. A parent may supply a prevalidated task-stage policy, not permission to call extra Skills. Return any stage outside the worker's assignment to the parent.

## Release safely

- Record which starts actually succeeded. A rejected launch has no worker; a lost reply might hide a live writer. On timeout, query the handle, request safe cancellation when authorized, inspect changes, and keep its scope reserved until termination is confirmed.
- Barrier: retain original membership even if a fresh calculation omits failed tasks. Do not advance until all required results and integrated checks pass or the user revises the policy.
- Ready: return a completion event with outstanding ownership. Refill only after checking current results, locks, and explicit failure policy. If streaming is unavailable, settle the group and disclose reduced concurrency.
- On cancellation, stop new starts. Allow safe in-flight work to settle or stop it safely. Do not discard partial results. On a human gate pause all new starts and return control.
- Compare the combined change to the baseline and assigned scopes. A clean merge proves neither correctness nor independent review. Recheck affected contracts. Missing prerequisites block; insufficient proof stays unverified. Return pending delivery gates to the owner.

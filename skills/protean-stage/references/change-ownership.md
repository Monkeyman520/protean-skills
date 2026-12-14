# Establish change ownership

Start with the worktree and index state before the task, if available. Compare both deltas with the actual files, worker packets, approved paths, and change intent. Do not infer authorship from modification times, filenames, or a worker's file list alone.

| Class | Default action |
| --- | --- |
| owned | Consider only within the grant. |
| pre-existing | Preserve the original selection unless specifically included. |
| mixed | Separate proven independent hunks; otherwise pause. |
| external | Reconcile concurrent changes with their owner before proceeding. |
| unknown | Inspect history or ask about the smallest disputed portion. |
| excluded | Leave untouched, even when needed for another group. Raise the dependency. |

An initial snapshot can establish that something changed, not who changed it. Without a baseline, a user-named exact selection may suffice; "my work" is not enough to distinguish two edits to the same line.

Treat a rename as removal plus addition when matching paths. Inspect lockfiles with dependency changes, generated output with its source, and binary or mode changes explicitly. Local settings, dumps, logs, and credential-like files are risk signals. Inspect safely and stop on possible sensitive content without printing it. Do not force-add ignored files or enter nested repositories.

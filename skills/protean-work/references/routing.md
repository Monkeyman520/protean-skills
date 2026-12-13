# Run routing

## Select by the missing result

| Current input | Route and return |
| --- | --- |
| Existing project or interrupted session | `protean-context` returns relevant constraints; `protean-resume` reconstructs current state without executing. Recheck all permissions and active handles. |
| One clear change | `protean-implement` returns one bounded result and targeted evidence. Do not repeat it in another flow. |
| Unsequenced plan or complex goal | `protean-planning` returns only missing boundaries, tasks, and order. No automatic file creation. Stop if a product choice is unresolved. |
| Tasks, saved waves, or revised progress | `protean-schedule` checks eligibility, constraints, and drift. Explicitly reschedule only after impact review and within authority. |
| A selected workflow | `protean-loop` validates and applies stage policy for the chosen scope. Use `protean-optimize-loop` only on a specific request, never to apply a silent rewrite. |
| Eligible group | `protean-wave` dispatches independent packets and returns changes, evidence, live handles, and conflicts. |
| Requested transfer | `protean-handoff` prepares the next safe action. Select summary only unless saving is authorized. |

Pass the minimum sources, outcome, restrictions, budget, and requested result. Resolve only named local children. Nested specialists may use their own named steps only inside the current grant. Reject recursion, hidden writes, and reactivation of exclusions. A tool or child failure does not expand scope.

## Compose without duplicating work

Work owns both dimensions: Wave manages who can start; Loop governs stage order. Neither invokes the enclosing flow. Resolve one policy per selected scope before dispatch. A custom flow can use more than one scope, but never run the same change twice.

- **Task:** give each worker its own validated, bounded stage instructions. A worker handles only its permitted local actions, never delegates. When a stage requires another specialist, have the parent route that stage on the same task and snapshot after the worker returns. Keep the task reserved during the transition.
- **Wave:** after collecting and reconciling a group, run selected integrated checks once. On failure, repair only implicated tasks with permission; then refresh affected checks. Do not repeat successful work by default.
- **Run:** perform final checks on the combined result and report. A final review may share evidence with an intent check, but neither substitutes for the other.

## Admit work

Project progress into the scheduler as a flat map of task ID to status. Keep the original group and human gates separately. A valid preview assumes current workers finish; only the current eligible set, live ownership, and explicit authority together permit starts.

For `barrier` hold the group until required results pass. For `ready` recompute after each settled result using remaining locks and capacity. For `serial` allow one start at a time. With `auto` use the resolved strategy. Never consume every preview group at once.

Before dispatch check that deferred verification can complete without trapping a barrier or consuming the last worker slot. If not, propose a separate integration task and request approval before changing task boundaries. Do not invent a scheduler status or mark implementation alone complete.

# Run routing

## Select by the missing result

| Current input | Route and return |
| --- | --- |
| Existing project or interrupted session | `protean-context` returns relevant constraints; `protean-resume` reconstructs current state without executing. Recheck all permissions and active handles. |
| One clear change | `protean-implement` returns one bounded result and targeted evidence. Do not repeat it in another flow. |
| Unsequenced plan or complex goal | `protean-planning` returns only missing boundaries, tasks, and order. No automatic file creation. Stop if a product choice is unresolved. |
| Tasks, saved waves, or revised progress | `protean-schedule` checks eligibility, constraints, and drift. Explicitly reschedule only after impact review and within authority. |
| A selected workflow | `protean-loop` validates and applies stage policy for the chosen scope. Use `protean-optimize-loop` only on a specific request, never to apply a silent rewrite. |
| Core delivery | `protean-test` for applicable checks, independent `protean-review` for risk and `protean-check` for intent, then `protean-verify` for the integrated verdict. Assign each once across nested flows. |
| Eligible group | `protean-wave` dispatches independent packets and returns changes, evidence, live handles, and conflicts. |
| Authorized local Git operation | `protean-stage` returns exact index changes; `protean-commit` returns one reviewed staged-only commit; `protean-commit-all` plans or executes a bounded batch. Use one route for each effect. |
| Explicit retrospective | `protean-reflect` returns scoped findings without saving or changing the task. |
| Explicit lesson request | `protean-learn` extracts or evaluates guidance; require a separate explicit grant for project lesson writes. |
| Explicit improvement analysis | `protean-evolve` returns a bounded recommendation or effectiveness assessment, never automatic implementation. |
| Requested transfer | `protean-handoff` prepares the next safe action. Select summary only unless saving is authorized. |

Pass the minimum sources, outcome, restrictions, route, gate owners, independence, version, budget and expected proof. Resolve named children only from verified collection sources. Nested specialists stay inside the grant. Reject recursion, hidden writes and reactivation of exclusions. A tool or child failure does not expand scope.

## Compose without duplicating work

Work owns both dimensions: Wave manages who can start; Loop governs stage order. Neither invokes the enclosing flow. Resolve one policy per selected scope before dispatch. A custom flow can use more than one scope, but never run the same change twice.

- **Task:** give each worker its own validated, bounded stage instructions. A worker handles only its permitted local actions, never delegates. When a stage requires another specialist, have the parent route that stage on the same task and snapshot after the worker returns. Keep the task reserved during the transition.
- **Wave:** after collecting and reconciling a group, run selected integrated checks once. On failure, repair only implicated tasks with permission; then refresh affected checks. Do not repeat successful work by default.
- **Run:** perform final checks on the combined result and report. A final review may share evidence with an intent check, but neither substitutes for the other.

## Requested learning

- No default development route, saved workflow, completed task, or failed check activates these steps. Resolve the requested endpoint and task, wave, or run boundary before dispatch. Allow only explicitly selected steps within current limits. Use [learning conventions](../../_shared/references/learning.md) when available.
- At that boundary, reuse the reconciled results and relevant evidence. Include unresolved outcomes accurately. Never infer authority to inspect additional history, run live trials, modify Skills, or start a new cycle. Keep findings separate from scheduler and verification decisions.
- Workers return drafts. Assign one owner per effect, including any capture inside evolution. Serialize approved lesson writes after checking the destination and active writers. Verify actual changes. A missing required save or unavailable evidence remains unresolved; do not silently substitute a proposal.
- A grant to save progress or commit code does not cover saving lessons. If the user explicitly includes a lesson in a commit, capture it first and recheck the approved files, evidence, index, and timing. If saved after a commit, report the new change without staging, amending, or automatically committing it.

## Local Git checkpoints

- Before dispatch, capture the relevant baseline when possible. Reconcile owned, pre-existing, mixed, external, unknown, and excluded changes against actual task results. If attribution is unclear, ask before selection. No development policy, saved document, or verification result grants Git writes.
- Resolve timing independently from grouping. With a local batch grant default to `timing: final`, `grouping: logical`, `approval: auto`, `verification: auto`, and `staged_policy: preserve`. Accept task, wave, single, custom, or automatic grouping as agreed. Explicit inclusion of prior staged work must be bounded.
- For `task`, collect and inspect the eligible task and required dependencies first. For `wave`, wait for reconciliation and required integration checks. For `checkpoint`, use the named boundary. For `final`, check the combined target before closing. For `manual`, stop at a proposal until explicitly instructed. Clarify incompatible timing and grouping.
- Reserve the index, target ref, affected paths, and hook resources for the coordinator. Serialize writes even after parallel work. If a worker reaches a Git stage, keep the task reserved and reconcile the handoff before acting. Defer to a safe boundary only if policy permits; stop if strict timing cannot be met.
- Recheck branch, version, index, protected work, and approvals before each effect. Respect the selected content, final, or per-commit checks. Combined tests are not automatically evidence for intermediate commits. Use an existing Loop stage or direct routing, never both for the same effect.
- Reconcile history and outstanding side effects after interruption. Preserve successful groups; resume at the first verified unmet obligation. Keep full IDs, pending groups, and verification gaps in context or authorized progress records. Never feed bookkeeping edits back into the batch. See [Git conventions](../../_shared/references/git.md).

## Admit work

Project progress into the scheduler as a flat map of task ID to status. Keep the original group and human gates separately. A valid preview assumes current workers finish; only the current eligible set, live ownership, and explicit authority together permit starts.

For `barrier` hold the group until required results pass. For `ready` recompute after each settled result using remaining locks and capacity. For `serial` allow one start at a time. With `auto` use the resolved strategy. Never consume every preview group at once.

On a `verification stall` warning, hold new starts. Keep active slots and locks reserved until settlement. Before dispatch check that deferred verification can complete without trapping a barrier or consuming the last worker slot. If not, propose a separate integration task and request approval before changing task boundaries. Do not invent a scheduler status or mark implementation alone complete.

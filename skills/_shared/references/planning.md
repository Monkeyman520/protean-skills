# Planning conventions

A plan describes the approach. A task owns a testable outcome. A wave groups work that may run together. None of these grants execution permission.

## Choose the smallest useful form

- `auto` weighs ambiguity, coupling, risk, handoff needs, and verification cost. Honor a specific requested deliverable.
- `light`: describe one bounded change, its boundary, order, and check in chat.
- `standard`: outline the approach, verifiable tasks, dependencies, and grouping.
- `complex`: make contracts, migrations, shared resources, gates, and proposed waves explicit.

Use confirmed requirements from conversation or a current artifact. Do not require prior setup or call another Skill just to read a document. Ask about material gaps; never fill them with new product decisions.

## Keep one source of truth

| Owner | Contents |
| --- | --- |
| `spec.md` or confirmed brief | Intended behavior, constraints, acceptance criteria |
| `plan.md` | Approach, affected surfaces, design decisions and verification strategy |
| `tasks.md` **or** `tasks/` | Stable task definitions, prerequisites, write scopes, checks |
| `waves.md` | Derived schedule, policy, input fingerprint, checkpoints, residual risks |
| `progress.md` | Observed run state, maintained by a single execution coordinator |
| `verification.md` | Actual evidence, not proposed checks |
| `loop.md` | Execution and retry policy, not task ordering |

Follow [knowledge conventions](knowledge.md). Return results in chat by default. With explicit save authority, reuse the work directory under `.protean/work/<summary>/`. Use a short English kebab-case name without numbering or a safe user-selected name. Preserve project language, unrelated text, and stable IDs; verify writes and links. Do not create empty scaffolds or change root agent rules.

## Hand off and revise

- Trace each material criterion to an approach, task, and observable check or a named blocker. A source reference plus a brief excerpt is enough. Do not copy entire upstream documents.
- Use fenced YAML for machine fields and Markdown for intent. Give every task a stable `T0001`-style ID unique within its work item. Never reuse a retired ID. Wave labels such as `W01` describe positions, not identity.
- Distinguish completion prerequisites (`depends_on`), final check prerequisites (`verification_requires`), and scheduling constraints. A shared writer is a conflict, not automatically a dependency.
- Replan from the changed facts. Preserve unaffected work. Inspect downstream consumers and invalidate stale evidence before counting a task as complete. Flag derived schedules for regeneration rather than editing unrelated artifacts.
- For later execution, supply each worker the task, sources, allowed writes, deliverable, and checks. Workers return ID, result, changes, evidence, and blockers to one coordinator. Recheck workspace safety, approvals, and actual prerequisites before dispatch. No planning step records execution success.

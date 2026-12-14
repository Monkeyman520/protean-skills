# Document routing

Prefer the project's existing authoritative document. Otherwise use the narrowest matching destination below. One request may contain several distinct facts; route each once. Do not create every file in a row.

## Shared knowledge

Relative to `.protean/`:

| Information | Destination |
| --- | --- |
| Project background, architecture overview, or navigation | `context.md` |
| Durable project-wide principles | `constitution.md` |
| Agreed domain vocabulary | `glossary.md` |
| Explicitly supplied, verified reusable lessons with separate save authority | Existing lesson store or `lessons.md`; preserve topic layouts. See [minimum capture standard](../../_shared/references/learning.md). |
| Cross-work architectural choices and rationale | `adr/<decision-summary>.md` |

Root `AGENTS.md` is not a catch-all. Require an explicit request targeting it. Do not promote a one-off instruction into a permanent rule.

## One work item

Relative to `.protean/work/<summary>/`:

| Information | Destination |
| --- | --- |
| User need, motivation, and boundaries | `requirement.md` |
| Research findings, sources, and uncertainty | `research.md` |
| Required behavior and acceptance criteria | `spec.md` |
| Agreed implementation approach | `plan.md` |
| Individual deliverables and dependencies | `tasks.md` |
| Execution order and safe parallel groups | `waves.md` |
| Repeated steps, checks, and stop conditions | `loop.md` |
| Test strategy and expected results | `test-plan.md` |
| Current status and completed steps | `progress.md` |
| Checks actually run, results, and gaps | `verification.md` |
| Local background and constraints | `context.md` |
| Session transfer and next action | `handoff.md` |
| Local decision, rationale, and consequences | `adr/<decision-summary>.md` |

Example: “We chose short-lived codes; the expiry test still fails” is a decision and a test observation, not proof the feature is complete. Keep the rationale in the local decision record and the failure in verification. Link from progress if needed.

For a superseded decision, preserve the earlier rationale and link the replacement after confirmation. If a statement could be either a proposed change or an accepted decision, ask before treating it as settled.

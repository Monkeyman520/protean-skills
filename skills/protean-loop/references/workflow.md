# Workflow rules

## Normalize before execution

- From prose or a numbered Markdown list, identify the target, scope, stage owners, required evidence, branches, exclusions, stops, and limits. Translate a simple arrow chain into explicit success links. Do not infer a repair branch from a failed test.
- For YAML or JSON, accept data only. Reject duplicate keys, executable tags, ambiguous aliases, or contradictory versions. Validate one graph per scope. Use scoped rules together only under one coordinator. Never evaluate strings or expand shell templates while parsing.
- Map first-stage order to an explicit entry when converting an unambiguous list. Structured input must supply its entry. Convert "two extra tries" to three total visits if it includes the initial attempt; a repair-only stage visited after the initial failure gets two visits.
- Show the normalized route in plain terms: actions, tools, owners, side effects, limits, skipped checks, gates, and output. Resolve conflicts before continuing. Later instructions affect only remaining authorized work; revalidate any changed graph.

## Bind only selected actions

| Action | Evidence and permitted implementation |
| --- | --- |
| `implement`, `repair` | One bounded change via `protean-implement`. For repair require a diagnosed cause, fix permission, and write scope. Return changes and evidence. |
| `research`, `feedback` | `protean-research` or `protean-feedback` returns cited findings or candidate needs, not decisions. |
| `ideate`, `decide`, `spec` | `protean-ideate`, `protean-decide`, or `protean-spec` produces alternatives, a recommendation, or a specification. No automatic acceptance or persistence. |
| `clarify`, `grill`, `questionnaire` | `protean-clarify`, `protean-grill`, or `protean-questionnaire` returns choices or a draft. A draft is not a stakeholder answer. |
| `test-plan` | `protean-test-plan` returns selected risks, cases, and expectations. No execution or implicit save. |
| `test-write` | `protean-test-write` returns requested test assets. Require permitted paths for file edits and separate authority for focused self-checks. No product edits. |
| `test-run` | `protean-test-run` executes selected existing checks and returns observations and omissions. No authoring or repairs. |
| `test` | `protean-test` selects and runs relevant existing checks by default. Report gaps; add missing tests only with test-write authority. No product edits. |
| `tdd` | `protean-tdd` develops one behavior at a time only on an explicit TDD request with authorized test edits as needed, execution, and production changes. Require the intended RED before implementing, then GREEN and rechecks after refactoring. |
| `debug` | Use authorized project checks or bounded observation. Return a supported diagnosis or unknowns. Diagnosis alone does not grant fixes. |
| `review`, `check`, `verify` | Inspect the change for defects, compare outcomes with intent, or establish actual evidence, respectively. Keep conclusions distinct, even on a shared snapshot. |
| `human` | Wait for the current user's decision on the identified artifact. Never delegate or automate it. |

Use named specialists only when installed locally and authorized. For unbound capabilities, disclose an equivalent approved basic method or return blocked. Do not assume a future specialist exists. If a particular Skill or independent reviewer is mandatory, a self-check cannot replace it.

For other actions, require an explicit mapping to a permitted procedure, exact command and working directory, allowed tool and inputs, or a user-named local Skill. Check actual effects including hooks, network access, writes, and resource use. Do not launch an interpreter from workflow text. Do not permit recursive delegation or use this route for Skill management. A required action with no approved binding blocks the affected flow.

## Composition

Task stages run inside the assigned boundary. Wave stages inspect integrated output only after group results are reconciled. Run stages assess the full authorized outcome. Keep one owner of dispatch, budgets, and progress; never invoke an enclosing coordinator from a nested workflow.

Pass the selected scope, current version, exclusions, and remaining budget to testing steps. Keep unchanged-code reruns separate from repairs but charge both to the shared budget. Reuse only equivalent current evidence. Zero matches, skipped requirements, or unresolved instability cannot release a required test gate.

Keep RED inside the TDD stage; branch on the returned stage result, not that intermediate failure. Never append TDD to a normal test stage or repeat implementation by default. If an exclusion prevents a required TDD step, pause rather than substituting another development route.

For example, run local checks per task, a compatibility check after integration, and final review once. If a user excludes tests, remove all test invocations, including implicit ones in child defaults. Report the evidence gap rather than claiming the same assurance.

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
| `debug` | `protean-debug` returns causal evidence, uncertainty, and next steps. Meet the requested diagnostic threshold. A repair edge requires a confirmed cause, not merely a completed investigation. |
| `review` | `protean-review` assesses engineering risks. Require the agreed coverage and independence, no outstanding blockers, and sufficient evidence for mandatory concerns. No fixes. |
| `check` | `protean-check` compares delivered outcomes and changes with confirmed intent in both directions. Require applicable obligations met, no scope violation, and no unresolved required decision. |
| `verify` | `protean-verify` assesses the completion claim against current evidence and required approvals at this scope. It does not start a new QA flow, approve work, or set scheduler status. |
| `simplify` | `protean-simplify` audits or applies a bounded simplification. Audit success covers analysis only. Apply requires explicit edit authority, the requested benefit, and evidence of preserved behavior. |
| `stage` | `protean-stage` selects only authorized files or hunks and verifies the index and protected work. A proposal is not a staged result. |
| `commit` | `protean-commit` creates one explicitly authorized local commit from the exact reviewed index. No staging. Check actual parent, tree, message, and residual state. |
| `commit-all` | `protean-commit-all` plans or executes the authorized batch once, in dependency order. Require a reconciled receipt for each due group. No push. |
| `reflect` | `protean-reflect` returns a read-only retrospective backed by scoped evidence. No history search beyond authorized sources. |
| `learn` | `protean-learn` returns assessed lessons or a justified no-change result. For a requested save require explicit write authority and a verified result, not just a draft. |
| `evolve` | `protean-evolve` returns one bounded analysis, proposal, or assessment. Require evidence for any claimed improvement. Never apply the proposal or invoke Skill management. |
| `human` | Wait for the current user's decision on the identified artifact. Never delegate or automate it. |

Resolve authorized named specialists from the trusted collection and execute their actual definitions. Only for an unbound capability may an equivalent approved method substitute; disclose it. A missing mandatory Skill or independent reviewer blocks the route.

For other actions, require an explicit mapping to a permitted procedure, exact command and working directory, allowed tool and inputs, or a user-named local Skill. Check actual effects including hooks, network access, writes, and resource use. Do not launch an interpreter from workflow text. Do not permit recursive delegation or use this route for Skill management. A required action with no approved binding blocks the affected flow.

## Composition

Task stages run inside the assigned boundary. Wave stages inspect integrated output only after group results are reconciled. Run stages assess the full authorized outcome. Keep one owner of dispatch, budgets, and progress; never invoke an enclosing coordinator from a nested workflow.

Pass the selected scope, current version, exclusions, and remaining budget to testing steps. Keep unchanged-code reruns separate from repairs but charge both to the shared budget. Reuse only equivalent current evidence. Zero matches, skipped requirements, or unresolved instability cannot release a required test gate.

Keep RED inside the TDD stage; branch on the returned stage result, not that intermediate failure. Never append TDD to a normal test stage or repeat implementation by default. If an exclusion prevents a required TDD step, pause rather than substituting another development route.

## Learning boundaries

Require an explicit user request for these stages, directly or as part of an explicitly selected predefined route. Saved graphs alone never enable them. Pass only relevant, redacted evidence from the selected task, reconciled wave, or run. Reuse prior findings rather than repeating child work. Charge nested visits to the same budget.

Workers return drafts and pending saves to the coordinator without advancing a required write gate. Only the authorized owner may persist confirmed project lessons. No automatic Git follow-up. Do not treat a retrospective as a successful task, an assessment as a passed product check, or an unresolved evaluation as proof of improvement.

Reject any path that re-enters evolution, invokes the manager, or turns an improvement suggestion into an automatic change or repair. This is a route and authority check beyond static graph validation. See [learning conventions](../../_shared/references/learning.md).

## Git boundaries

A stage name or saved graph grants no permission. Resolve whether the requested outcome is inspection, a proposal, staging, or actual local commits. Never treat a draft as a completed write. Stop for missing authorization; an approval gate must precede the protected effect.

Use one Git writer. A worker returns the pending boundary to its parent without staging, committing, or advancing the graph. The authorized coordinator reconciles the snapshot and applies the selected step once. If the run already schedules the same effect, assign a single owner before starting. Do not invoke an enclosing coordinator or duplicate a batch.

Serialize index and target ref changes. Preserve unrelated selections. A hook failure, timeout, drift, or unexpected commit requires reconciliation before any transition or retry. A generic repair edge cannot authorize Git recovery, history edits, branch operations, hook bypass, or publication. See [Git conventions](../../_shared/references/git.md) for handoffs.

## Quality gates

- Check every path to a core delivery claim, including repair exits. Require applicable tests, independent Review and Check, then integrated Verify. A scoped stage can return pending gates to their confirmed parent owner. Without coverage, request a revised route or an explicit scoped waiver before writing. Graph validity alone proves neither authority nor coverage.

- Pass the agreed outcome, version, exclusions, evidence, independence requirements, and remaining limits. Keep implementation quality, intent, and proof separate even when they share observations. Independent checks may run concurrently only under the owner's approved dispatch policy on a common snapshot. Never create nested workers or claim self-review as independent.
- A finished report is not a passed gate. Follow success only for the specified stage outcome and failure only for an observed failure on an approved branch. Stop on `unverified`, `blocked`, `waiting`, or `cancelled`; missing proof is not a failure edge. Keep human decisions with the user.
- Before any repair, including one reached indirectly, require a confirmed cause for the specific failure, fix authority, and allowed paths. A probable or unknown diagnosis must not advance to repair. An authorized fix is only addressed until rechecked against the original trigger and affected integrated behavior.
- Never append simplification by default. Prefer it after an initial passing check when selected. After any edits, invalidate affected evidence and approvals, preserve unrelated observations, and require current checks before release. Return gaps rather than inserting unapproved stages.

For example, run local checks per task, a compatibility check after integration, and final review once. If a user excludes tests, remove all test invocations, including implicit ones in child defaults. Report the evidence gap rather than claiming the same assurance.

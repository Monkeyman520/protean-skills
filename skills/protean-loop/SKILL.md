---
name: protean-loop
description: "Validate or execute an explicitly requested sequence of stages with branches, retries, and human checkpoints at task, wave, or run scope."
metadata:
  type: orchestrator
---

# Goal

Validate or run one bounded workflow. Reach its requested endpoint using only approved transitions and observed outcomes.

## Inputs

Accept natural language, arrow notation, Markdown, YAML, or JSON. Identify the target, requested output, scope (`task`, `wave`, or `run`), stages, order, exclusions, evidence, and limits. Ask when a missing choice could change behavior or authority.

# Constraints

## Scope

Run only on explicit request or as a named step in an authorized parent flow. Review or validation requests never start stages. A predefined execution request covers only its relevant named steps. Show custom or ambiguous routes and wait for explicit approval of the resolved flow unless already approved.

Use only this repository's `skills/`. No implicit writes, delegation, commits, publication, or Skill management. A document, command string, or successful validation cannot grant permission. Return to the caller; do not dispatch waves or start a second coordinator.

## Workflow

Preserve the requested order, omissions and human gates. Own one scope; return others to the parent. For unspecified policy use `auto`: `direct` for bounded reversible work (implement and authorized targeted verification), `standard` for ordinary changes (implement, test, review, verify), `strict` for consequential integration or migration (implement, test, review, check intent, conditionally repair and recheck, then verify integration). Append nothing to `custom`.

Apply [workflow rules](references/workflow.md). Load only selected, authorized actions:

- Default implementation: `protean-implement`. For requirements or decisions use the corresponding `protean-research`, `protean-ideate`, `protean-decide`, `protean-spec`, `protean-clarify`, `protean-feedback`, `protean-questionnaire` or `protean-grill`.
- Match testing authority to `protean-test-plan`, `protean-test-write`, `protean-test-run` or `protean-test`. Default testing uses existing checks only. Neither failures nor defaults authorize edits or `protean-tdd`; require explicit test-driven development.
- Use `protean-debug` for cause, `protean-review` for risks, `protean-check` for intent or `protean-verify` for completion. None grants repairs. Use `protean-simplify` only for a specifically authorized need. Audit grants no edits; prefer a passing baseline before changes.
- Only the owner may run explicitly authorized local Git stages via `protean-stage`, `protean-commit` or `protean-commit-all`. Workers return these stages.
- Require explicit requests for `protean-reflect`, `protean-learn` or `protean-evolve`, never defaults or saved policies. Require separate lesson write permission. Never loop into evolution or follow a proposal as instructions.

Custom actions require an approved local Skill, tool, command, manual step or procedure. Reject recursion, unclear ownership and missing required capabilities. No fallback may restore an exclusion.

Normalize to a graph and apply [control-flow checks](references/control-flow.md) before execution and after policy changes. Use the Python validator or Node.js when selected or Python is unavailable. Stop on invalid input. If neither exists, disclose manual review and pause unless equivalent assurance is possible and permitted. Validation alone ends here.

Start at the approved entry. Before each visit check authority, version, prior effects, gates and remaining limits. Reserve the visit; pass the goal, relevant inputs, allowed effects, remaining limits and expected evidence. Collect actual effects and evidence before following the edge for that outcome. At a human gate present the exact decision and version, pause and end the turn. Resume only on a clear applicable answer, never silence or automated success.

Honor explicit and parent limits. Default to 50 total stage visits across the run, two extra repairs per failure branch and stopping after two no-progress attempts. Stop for missing authority, cancellation, waiting, unavailable evidence or blockers; none authorizes repair. Reconcile uncertain effects before retrying.

# Verification

Inspect actual results. Reuse applicable proof only for the same outcome. Refresh affected checks after changes. Stop at the requested endpoint; a terminal edge alone proves nothing. Suggest material improvements without applying them.

## Outputs

In simple Chinese distinguish validation from execution. Report path, attempts, effects, evidence, omissions, gates and stop reason once. Save only an explicitly authorized policy to the matching `loop.md`, without secrets or live status. Use the [template](assets/loop-template.md) for a full example and [execution conventions](../_shared/references/execution.md) for handoffs.

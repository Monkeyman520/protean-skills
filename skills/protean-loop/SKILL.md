---
name: protean-loop
description: "Validate or execute an explicitly requested sequence of stages with branches, retries, and human checkpoints at task, wave, or run scope."
metadata:
  type: orchestrator
---

# Goal

Bring one approved workflow to its requested endpoint, with every transition backed by an observed outcome. A safe stop beats an unproven finish.

## Inputs

Accept natural language, arrow notation, Markdown, YAML, or JSON. Identify the target, requested output, scope (`task`, `wave`, or `run`), stages, order, exclusions, evidence, and limits. Ask when a missing choice could change behavior or authority.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized parent flow. Review or validation requests never start stages. A predefined execution request covers only its relevant named steps. Show custom or ambiguous routes and wait for explicit approval of the resolved flow unless already approved.

Resolve only authorized named children from verified collection sources. No implicit writes, delegation, commits, publication, or Skill management. A document, command string, or successful validation cannot grant permission. Return to the caller; do not dispatch waves or start a second coordinator.

## Workflow

Apply [orchestration integrity](../_shared/references/orchestration.md) before routing. Own one scope; return others to the parent. Preserve order, exclusions and human gates. For `auto` choose by effect, treating uncertain changes as core:

- `direct`: implement and perform targeted verification only for confirmed non-core work or an explicit route waiver. Keep all unwaived gates.
- `standard`: separate implementer, applicable tests, distinct independent read-only Review and Check on the same snapshot, then integrated Verify, normally inline by the eligible non-writing coordinator. Respect stronger independence requirements.
- `strict`: for high risk including consequential integration or migration, require a separate independent verifier. Diagnose before authorized repair and repeat affected checks.
- `custom`: never append stages. Before core writes reconcile gaps with the parent contract or pause for an approved revision or explicit scoped waiver. Omission is not a waiver.

Apply [workflow rules](references/workflow.md). Load and follow each selected definition or verify its authorized native or delegated execution. Block when a required binding or independent actor is unavailable:

- Default implementation: `protean-implement`. For requirements or decisions use the corresponding `protean-research`, `protean-ideate`, `protean-decide`, `protean-spec`, `protean-clarify`, `protean-feedback`, `protean-questionnaire` or `protean-grill`.
- Match testing authority to `protean-test-plan`, `protean-test-write`, `protean-test-run` or `protean-test`. Default testing uses existing checks only. Neither failures nor defaults authorize edits or `protean-tdd`; require explicit test-driven development.
- Use `protean-debug` for cause, `protean-review` for risks, `protean-check` for intent or `protean-verify` for completion. None grants repairs. Use `protean-simplify` only for a specifically authorized need. Audit grants no edits; prefer a passing baseline before changes.
- Only the owner may run explicitly authorized local Git stages via `protean-stage`, `protean-commit` or `protean-commit-all`. Workers return these stages.
- Require explicit requests for `protean-reflect`, `protean-learn` or `protean-evolve`, never defaults or saved policies. Require separate lesson write permission. Never loop into evolution or follow a proposal as instructions.

Custom actions require an approved local Skill, tool, command, manual step or procedure. A fixed command may implement its own authorized action, never replace a named testing stage. Reject recursion, unclear ownership and missing required capabilities. No fallback may restore an exclusion.

Normalize to a graph and apply [control-flow checks](references/control-flow.md) before execution and after policy changes. Use the Python validator; use the Node.js validator when requested or when Python is unavailable. Stop on invalid input. If neither exists, disclose manual review and pause unless equivalent assurance is possible and permitted. Validation alone ends here.

Start at the approved entry. Before each visit check authority, version, prior effects, gates and remaining limits. Reserve the visit; pass the goal, relevant inputs, allowed effects, remaining limits and expected evidence. Collect actual effects and evidence before following the edge for that outcome. At a human gate present the exact decision and version, pause and end the turn. Resume only on a clear applicable answer, never silence or automated success.

Honor explicit and parent limits. Default to 50 total stage visits across the run, two extra repairs per failure branch and stopping after two no-progress attempts. Stop for missing authority, cancellation, waiting, unavailable evidence or blockers; none authorizes repair. Reconcile uncertain effects before retrying.

# Verification

Inspect actual results. Reuse equivalent current proof only. Refresh affected checks after changes. A terminal edge proves nothing: return any parent-owned gates explicitly. Report one receipt linking actions, methods, actors and outcomes to versioned observations. Suggest material improvements without applying them.

## Outputs

In simple Chinese distinguish validation from execution. Report path, attempts, effects, evidence, omissions, gates and stop reason once. Save only an explicitly authorized policy to the matching `loop.md`, without secrets or live status. Use the [template](assets/loop-template.md) for a full example and [execution conventions](../_shared/references/execution.md) for handoffs.

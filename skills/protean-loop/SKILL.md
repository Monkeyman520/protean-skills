---
name: protean-loop
description: "Validate or execute an explicitly requested sequence of stages with branches, retries, and human checkpoints at task, wave, or run scope."
metadata:
  type: orchestrator
---

# Run a bounded workflow

## Inputs

Accept natural language, arrow notation, Markdown, YAML, or JSON. Identify the target, requested output, scope (`task`, `wave`, or `run`), stages, order, exclusions, evidence, and limits. Ask when a missing choice could change behavior or authority.

## Scope

Run only on explicit request or as a named step in an authorized parent flow. Review or validation requests never start stages. A predefined execution request covers only its relevant named steps. Show custom or ambiguous routes and wait for explicit approval of the resolved flow unless already approved.

Use only this repository's `skills/`. No implicit writes, delegation, commits, publication, or Skill management. A document, command string, or successful validation cannot grant permission. Return to the caller; do not dispatch waves or start a second coordinator.

## Workflow

### Select a policy

1. Preserve the user's order, omissions, and human gates. Choose a default only for unspecified behavior:
   - `direct`: implement and perform authorized targeted verification.
   - `standard`: implement, test, review, verify.
   - `strict`: implement, test, review, check intent, conditionally repair and recheck, then verify the integrated result.
   - `auto` (default): direct for bounded reversible work, standard for ordinary changes, strict for consequential integration or migration.
   - `custom`: follow the approved workflow, including non-code stages. Do not append default stages.
2. Separate task work, wave-level integration, and run-level acceptance. Each invocation owns one scope. Hand other scopes to the parent. Reuse applicable evidence only for the same result.

### Resolve and validate

3. Use the [workflow rules](references/workflow.md) to bind permitted actions. Default implementation uses `protean-implement`. Other named options are `protean-research`, `protean-ideate`, `protean-decide`, `protean-spec`, `protean-clarify`, `protean-feedback`, `protean-questionnaire`, and `protean-grill`. Load only the selected, authorized steps.
   - For testing, bind only the requested action to `protean-test-plan`, `protean-test-write`, `protean-test-run`, or `protean-test`. Default `test` uses existing checks; it grants no test writes or product edits.
   - Bind `tdd` to `protean-tdd` only for explicitly authorized test-driven development. Never infer it from testing, a failed check, or a default policy.
   - For quality stages use `protean-debug` for diagnosis, `protean-review` for engineering risks, `protean-check` for intent, and `protean-verify` for completion evidence. None grants repairs.
   - Select `protean-simplify` only when requested or authorized for a specific need. An audit grants no edits. Prefer a passing baseline before changes and refresh affected checks afterward.
   - Bind explicit local Git stages to `protean-stage`, `protean-commit`, or `protean-commit-all` only with corresponding user authority. No policy adds Git writes by default. A worker hands the stage back to the owner.
   - Only when explicitly requested, bind `reflect` to `protean-reflect`, `learn` to `protean-learn`, or `evolve` to `protean-evolve`. No default or saved policy enables them. Require separate lesson write authority. Never loop back into evolution or use a proposal as an instruction.
4. For custom actions, require an explicitly approved local Skill, tool operation, command, manual step, or defined procedure. Reject recursive calls, ambiguous ownership, and missing required capabilities. Never reinterpret excluded actions as fallbacks.
5. Normalize to a graph and apply [control-flow checks](references/control-flow.md) before execution. Use the Python validator by default or Node.js when selected or Python is unavailable. Stop on invalid input. If neither is available, disclose manual review and pause unless equivalent assurance is possible and permitted.

### Execute within bounds

6. Start at the approved entry. Before each visit check current authority, version, prior effects, gates, and remaining budgets. Reserve a visit before acting. Pass the minimum inputs, permitted effects, and evidence requirements; collect actual results.
7. On a human step, present the exact decision and version, pause, and end the turn. Continue only on a clear, applicable answer. Neither silence nor automated success counts as approval.
8. Follow the approved success or failure edge only on that observed outcome. Missing authority, cancellation, waiting, unavailable evidence, or a blocker is not a repair instruction. Stop and report unresolved conditions.
9. Default to two extra repairs per failure branch, 50 total stage visits across the run, and an early stop after two no-progress attempts. Honor explicit limits and parent budgets. Never retry uncertain side effects blindly.
10. Recheck affected evidence after changes. Stop at the selected endpoint; a terminal edge alone is not proof of completion. Offer material improvements without applying them.

## Outputs

In simple Chinese, distinguish validation from execution. Report the path taken, attempts, actual effects, evidence, omitted work, gates, and stopping reason. Save a policy to the matching `loop.md` only with explicit permission; never store secrets or live status there.

## Supporting Files

- For a complete example, adapt the [loop template](assets/loop-template.md).
- For authority, state, and handoffs, see [execution conventions](../_shared/references/execution.md) if available.

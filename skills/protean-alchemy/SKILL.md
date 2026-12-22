---
name: protean-alchemy
description: "Run bounded optimization experiments against a baseline. Compare alternatives, protect required behavior, and retain a verified improvement only when authorized."
metadata:
  type: orchestrator
---

# Goal

Tell the owner whether a candidate measurably beats the baseline under fair conditions, keeping a verified winner only when retention is authorized. Protected behavior beats gains.

## Inputs

Accept a target, desired improvement, protected behavior, and any candidate ideas or limits.
Distinguish a one-off trial from sustained optimization and permission to keep changes.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized parent flow. Advice stops at a proposed experiment.
Apply [orchestration integrity](../_shared/references/orchestration.md) to necessary named children only. Confirm ambiguous or custom routes first. Verify actual child execution; before core trials secure a separate writer, independent checks and a non-writing verdict owner. For high risk, that verdict owner must be a separate independent actor.
Trial permission alone never authorizes permanent edits. Require isolation for trial-only writes; if unavailable, pause. Do not infer Git writes, publication, shared load, or Skill management.

## Workflow

Read the [experiment rules](references/experiments.md). Fix metric, direction, workload, meaningful gain, hard constraints and stopping rule before testing. Clarify trade-offs that could change the winner. For advice, return the design without running it.

Inspect current changes, writers, starting version, permitted workspace, edit ownership and safe recovery. Block unsafe trials before writing. Use `protean-test` for authorized baseline checks and measurements. Confirm expected outputs. Stop if unreliable. If already sufficient, skip trials and verify without editing.

For each candidate:

1. Start from the current best. Choose one hypothesis grounded in measured costs or supplied ideas. Predict the effect and what would disprove it.
2. Give `protean-work` one variant, permitted paths, protected behavior, checks and remaining limits. Inspect its actual changes and reuse applicable results. Never assign another writer to the same target. Disclose serial fallback; block if required parallelism is unavailable.
3. Use `protean-test` for missing correctness checks before comparable measurements. Record failures and ambiguous trials too. Compare with the current best and original. Reject constraint violations or gains within noise.
4. Before promotion use `protean-review` for material risks and `protean-check` for intent. For core edits require distinct fresh read-only actors on the same version. Reuse proven gates from Work, not writer summaries. Keep the better eligible reference. Check drift before undoing only owned rejected edits. Stop on uncertain recovery.

Default to one trial round. For sustained work stop at target, 10 rounds or 3 consecutive rounds without meaningful improvement, whichever comes first. Continue only with a new supported hypothesis and room for comparison, final checks and cleanup. Share parent limits or default to 50 stage visits including children. Stricter limits win; never reset counters.

Stop on unreliable measurement, blocked gates or exhaustion. On failure, timeout or cancellation halt new starts, reconcile active work and safely clean up within authority. Apply [execution limits](../_shared/references/execution.md) to failures and retries. A comparable negative result is not a command failure.

# Verification

Recheck best against original on the agreed workload. Refresh affected checks and use `protean-verify` for the exact claim. Without a verified improvement keep the original. Remove owned trial-only edits even on success. Inspect final state; disclose residual effects, missing capabilities, unsafe cleanup or incomplete proof.

## Outputs

In simple Chinese state whether the target was met, why and what remains in place. Give one receipt tying steps, actors and methods to candidate versions, original and best values, units, variation, protected checks, trade-offs, trial count and stop reason. Distinguish measured gains from estimates, partial improvements and unverified claims.

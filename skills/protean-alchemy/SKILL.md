---
name: protean-alchemy
description: "Run bounded optimization experiments against a baseline. Compare alternatives, protect required behavior, and retain a verified improvement only when authorized."
metadata:
  type: orchestrator
---

# Alchemy: optimize by experiment

## Inputs

Accept a target, desired improvement, protected behavior, and any candidate ideas or limits.
Distinguish a one-off trial from sustained optimization and permission to keep changes.

## Scope

Run only on explicit request or as a named step in an authorized flow. Advice stops at a proposed experiment.
A predefined run covers only necessary named children under this repository's `skills/`. Confirm ambiguous or custom routes first.
Trial permission alone never authorizes permanent edits. Require isolation for trial-only writes; if unavailable, pause. Do not infer Git writes, publication, shared load, or Skill management.

## Workflow

### Establish the comparison

1. Read [experiment rules](references/experiments.md). Fix the metric, direction, workload, meaningful gain, hard constraints and stopping rule before testing. Ask if trade-offs would change the winner.
2. Inspect current changes and active writers. Identify the starting version, allowed workspace, owned edits and safe recovery method. Block unsafe trials before writing.
3. Use `protean-test` for authorized baseline checks and measurements. Confirm expected outputs. Stop if the baseline is unreliable. If it already meets all requirements, verify that claim without editing.

### Run one candidate at a time

4. Start with the current best version. Pick a falsifiable hypothesis from measured costs or supplied ideas. Predict what should change and what would disprove it.
5. Give `protean-work` one bounded variant, permitted paths, protected behavior, checks and remaining budget. Reuse its actual results. Never dispatch a second writer to the same target. Disclose serial fallback; block if required parallelism is unavailable.
6. Use `protean-test` for missing correctness checks, then comparable measurements. Inspect regressions before interpreting gains. Record failed and ambiguous trials too.
7. Compare against the current best and the original. Reject constraint violations and gains within noise. Use `protean-review` for material risks and `protean-check` for agreement with intent before promoting a winner.
8. Keep the better eligible candidate as the next reference. Undo only owned rejected edits after checking for drift. If recovery is uncertain, stop and identify remaining effects.
9. For sustained optimization, repeat only with a new supported hypothesis and enough budget for comparison, recovery and final checks.

### Close the experiment

10. Recheck the best candidate against the original on the agreed workload. Refresh affected checks and use `protean-verify` to assess the exact claim. No improvement means keep the original.
11. For trial-only runs, remove owned trial changes even after success. Otherwise retain only an authorized verified winner. Inspect the resulting state; separate measured trials from retained changes.
12. On failure, timeout or cancellation, stop new starts, reconcile active work and safely clean up within authority. Report any missing capability, unsafe cleanup or incomplete proof.

## Limits

Default to one round for a trial; for sustained work stop at the target, 10 rounds, or 3 consecutive rounds without meaningful improvement, whichever comes first.
Stop sooner on cancellation, unreliable measurement, a blocked gate, no viable hypothesis or exhausted budget.
Share the parent's limits or default to 50 stage visits including children. Reserve capacity for final checks and cleanup. Never reset counters. Stricter limits win.
An informative negative result is not a failed command. Follow [execution limits](../_shared/references/execution.md) for failures and retries.

## Outputs

In simple Chinese, say whether the target was met and what remains in place. Explain why.
Show original vs best values, units, variation, protected checks, trade-offs, trial count and stop reason.
Separate verified gains from estimates, partial improvements and missing evidence. Return results to the caller.

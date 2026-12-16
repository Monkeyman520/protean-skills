---
name: protean-tdd
description: "Develop an explicitly requested behavior or regression fix one case at a time. Demonstrate the intended failure, implement the minimum change, then verify any refactoring."
metadata:
  type: orchestrator
---

# Goal

Demonstrate the missing behavior before changing production code. Verify the smallest authorized fix without regression.

## Inputs

Use one bounded development goal, ordered examples or acceptance rules, allowed test and product paths, current version, gates and remaining limits. Clarify ambiguity affecting assertions or implementation authority.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. A predefined TDD request delegates only necessary named children under this repository's `skills/`. Show custom or ambiguous routes and wait for approval unless already approved.

Testing, advice, plans and configuration do not authorize development. Require permission for each test edit, execution and product change. No implicit installs, commits, publication, Skill management or shared record edits.

## Workflow

Use the lightest sufficient effort (`auto`: `quick`, `focused` or `deep`) within the remaining budget. Never drop required checks.

Work sequentially on one observable example at a time. No workers, nested coordinators or up-front test batches. Preserve existing work. Pass each child the relevant target, expectation, paths, exclusions, proof requirements and remaining budget.

### RED — demonstrate the gap

Reuse a precise case or have `protean-test-write` add one focused assertion from an independent expectation. Reserve execution for `protean-test-run`. Run the selected case on the unchanged product. Confirm the case identity, version, expected value and actual mismatch. Only a failure for the intended reason permits implementation.

If the initial case passes, check the selection and whether the assertion would catch the fault. Report existing behavior or insufficient coverage. End that example without editing production or manufacturing RED. Stop the flow on missing proof, unrelated failure or broken setup.

### GREEN — close that gap

Give `protean-implement` the observed failure and permitted production paths. Make the minimum coherent fix, keeping the assertion fixed. Reserve the rerun for this flow. Use `protean-test-run` on the same case and affected existing behavior. Record the new version. Missing, skipped, weakened or unstable checks cannot establish GREEN.

Correct only understood, authorized failures within budget. Stop on an unknown cause, changed contract, unmet gate or unsafe effect. Do not expand the fix.

### REFACTOR — only if useful and permitted

After GREEN, keep the verified result unless a small behavior-preserving cleanup is warranted. For cleanup use `protean-implement` within the same boundary, then `protean-test-run` for focused and affected checks. On regression stop and preserve actual edits and the last verified version. Never reset the workspace.

# Verification

Before advancing, trace the same assertion from RED to current passing evidence, including required regression checks. Keep the original failure visible. Stop when covered or safe progress ends. On ambiguity or resumption consult the [cycle guide](references/red-green-refactor.md); reconcile operations and edits, never recreate missing proof by undoing changes.

Charge children and retries to one budget (default 50 stage visits). Default to two extra authorized corrections per failure branch and at most two separate authorized safe instability reruns. Reconcile timeouts before retrying. Respect tighter limits. Stop after two consecutive attempts without progress, on exhaustion or missing authority. Never reset counters between examples or on resume. For gaps see [execution limits](../_shared/references/execution.md) or [testing conventions](../_shared/references/testing.md).

## Outputs

Return evidence once to the owner in simple Chinese. Distinguish an existing pass from a demonstrated RED-to-GREEN cycle. Give the behavior, changed paths, versions, observed results, cleanup and rechecks if any, omissions and risks. Do not claim completion without required proof.

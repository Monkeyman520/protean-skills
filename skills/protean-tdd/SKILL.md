---
name: protean-tdd
description: "Develop an explicitly requested behavior or regression fix one case at a time. Demonstrate the intended failure, implement the minimum change, then verify any refactoring."
metadata:
  type: orchestrator
---

# Develop one behavior at a time

## Inputs

Use a bounded development goal, ordered examples or acceptance rules, and the permitted test and production paths. Identify execution rights, current version, caller gates, and budget. Ask about any ambiguity that would change an assertion or the allowed implementation.

## Scope

Run only on explicit user request or as a named step in an authorized flow. A predefined TDD execution request covers only necessary named children under this repository's `skills/` within the approved development boundary. Show custom or ambiguous routes and wait for explicit approval unless already approved.

Testing alone never authorizes TDD. Require authority for each test edit, execution, and production change. Advice, plans, and saved workflows are not execution permission. No implicit installs, commits, publication, Skill management, or shared record edits.

## Workflow

### Prepare one example

1. Select the smallest unproven observable behavior in scope. Preserve existing work. Pass target, expected outcome, allowed paths, exclusions, evidence requirements, and remaining limits to each child.
2. Keep cycles sequential. Do not dispatch workers, invoke another coordinator, or batch all tests before implementation. Use the [cycle guide](references/red-green-refactor.md) for ambiguous outcomes and resumption.

### RED — demonstrate the missing behavior

3. Reuse a precise existing case or ask `protean-test-write` for one focused assertion from the independent expectation. Keep production untouched. Reserve execution for the next step.
4. Ask `protean-test-run` to run that case on the unchanged product. Inspect selection and the actual mismatch. Advance only if the expected behavior is missing for the intended reason. Keep this failed observation as RED evidence, not a passing test.
5. If it already passes, verify the assertion and selection. Report existing behavior or a coverage gap; never force a failure or change the product for that case. Stop on missing proof, unrelated failure, or a broken environment.

### GREEN — make the example pass

6. Give `protean-implement` the demonstrated gap, failing evidence, and permitted production paths. Make only the minimum coherent change. Keep the assertion fixed and leave the controlled rerun to this flow.
7. Run the same case with `protean-test-run` and check relevant existing behavior. Record the new version. A missing, skipped, weakened, or unstable check is not GREEN.
8. On failure, retry only an understood and authorized correction within budget. Stop on unknown cause, a changed contract, an unmet gate, or unsafe effects. Return evidence rather than widening the fix.

### REFACTOR — preserve the behavior

9. Only when useful and permitted, ask `protean-implement` for a small behavior-preserving cleanup within the same boundary. Otherwise keep the verified implementation.
10. After any cleanup, use `protean-test-run` for the focused and affected checks. Stop on regression; preserve actual changes and the last verified version. Do not reset the workspace.
11. Continue to the next approved example only with current passing evidence for this change. Stop when the requested behaviors are covered or no safe progress is possible.

### Limits

Charge every child visit and retry against the shared budget (default 50 visits). Default to two extra authorized corrections per failure branch and at most two separate safe instability reruns. Honor explicit limits. Stop after two consecutive attempts without progress, at exhaustion, or on missing authority. Never reset counters between examples or on resume.

## Outputs

In simple Chinese, report the behavior, actual RED failure, GREEN result, cleanup and rechecks, changed paths, omissions, and remaining risks. Return evidence to the owner. Distinguish an existing pass from a demonstrated RED-to-GREEN cycle; do not claim completion with missing required proof.

## Supporting Files

- For shared execution limits and worker handoffs, see [execution conventions](../_shared/references/execution.md) if available.
- For shared selection and evidence rules, see [testing conventions](../_shared/references/testing.md) if available.

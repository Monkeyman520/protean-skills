---
name: protean-test-plan
description: "Design or audit a test plan for a requirement, change, bug, or release. Identify risks, existing coverage, gaps, and observable pass criteria without running tests."
metadata:
  type: atomic
---

# Design a test plan

## Inputs

Start with a goal, defect, diff, task, specification, or existing plan. Accept prose, Markdown, YAML, JSON, and project rules. Identify the target version, constraints, test data, available environments, and required evidence. Default to `auto`.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Design or audit only. Do not run tests, write test code, change product behavior, or treat configuration as permission. Ask about conflicting requirements or missing expectations that affect the result. Mark other assumptions.

## Workflow

1. Establish the behavior and source of truth. For a change, identify the comparison point, direct and indirect consumers, state transitions, and plausible regressions. For an audit, retain valid cases and flag obsolete or missing ones.
2. Inspect existing tests, fixtures, scripts, and relevant prior evidence. Separate intended coverage from checks actually run on this version. Reuse effective cases.
3. Choose the [scope and depth](references/risk-selection.md): `auto` by risk, `smoke` for viability, `targeted` for one concern, `affected` for its impact, `regression` for preserved behavior, `full` for the authorized suite, or `custom` for an agreed selection.
4. For each material risk, choose the simplest reliable observation. State the starting conditions, action, independently justified expectation, test level, and required evidence. Include counterexamples and boundary conditions when they affect confidence.
5. Identify prerequisites, safe data, isolation needs, required versus optional checks, exclusions, entry and exit conditions, and what remains unproven. Do not weaken a requirement to fit available tools.
6. Return the plan or audit findings. Stop before authoring or execution.

## Outputs

Lead in simple Chinese with the highest risk, proposed checks, existing coverage, gaps, and decisions needed. Link requirements, task IDs, and stable case IDs only when useful.

Default to an inline result. Only with explicit save authority as owner, update the matching `.protean/work/<summary>/test-plan.md`, preserve unrelated content and verify the edit. Use project language or else conversation language. Workers return the draft.

## Supporting Files

- For a reusable plan or coverage matrix, adapt the [plan template](assets/test-plan-template.md).
- For shared selection and evidence rules, see [testing conventions](../_shared/references/testing.md) if available.

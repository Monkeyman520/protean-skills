---
name: protean-test-plan
description: "Design or audit a test plan for a requirement, change, bug, or release. Identify risks, existing coverage, gaps, and observable pass criteria without running tests."
metadata:
  type: atomic
---

# Goal

Give the owner the smallest reliable set of checks for the material risks. Show which expectations still lack proof.

## Inputs

Use the request, defect, diff, task, spec or existing plan in prose, Markdown, YAML, JSON or project format. Identify the target version, acceptance sources, constraints, available data and environments. Ask about missing or conflicting expectations that change acceptance; never invent a threshold. Label other assumptions.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Design or audit only. Do not run checks, write tests or change the product. Configuration is not permission.

## Workflow

Use the lightest sufficient effort (`auto`: `quick`, `focused` or `deep`) within the remaining budget. Never drop required checks.

Match the requested behavior to relevant assertions, fixtures, scripts and prior evidence within scope. Reuse adequate cases. For an audit, flag obsolete or missing checks. For a change, consider affected consumers, state transitions and regressions.

Honor the requested selection: `auto` by risk, `smoke`, `targeted`, `affected`, `regression`, `full` or `custom`. Use [risk selection](references/risk-selection.md) for difficult tradeoffs. Choose the simplest reliable observation per risk. Give starting conditions, action, test level, independent expectation and required proof. State shared prerequisites, safe data and isolation once.

# Verification

Would the checks catch a plausible fault without breaking protected behavior? Include relevant boundaries and counterexamples. Separate required checks from optional ones, intended coverage from actual runs on this version. Note entry and exit conditions, exclusions and gaps. Never weaken acceptance to fit available tools.

## Outputs

In simple Chinese lead with the highest risk, coverage, missing checks and decisions needed. Use stable IDs where helpful. Return one inline answer; use the [template](assets/test-plan-template.md) only for a reusable plan or matrix.

Workers return drafts. Only an explicitly authorized owner may save the matching `.protean/work/<summary>/test-plan.md`. Preserve unrelated text, use project or conversation language and read back edits. See [testing conventions](../_shared/references/testing.md) for unclear selection or evidence rules.

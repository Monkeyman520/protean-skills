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

Use confirmed facts. Resolve only gaps affecting selection, safety, authority or proof. Honor `auto` by risk, `smoke`, `targeted`, `affected`, `regression`, `full` or `custom`.

- For a clear behavior, reuse relevant assertions and give the simplest reliable check for each uncovered risk: starting conditions, action, test level, independent expectation and evidence.
- For an audit, compare requirements with existing assertions. Report gaps and obsolete cases rather than rebuilding the plan.
- If a decision is missing, draft only the independent part and name the blocker.

For changes, consider affected consumers, state transitions and regressions. Consult fixtures, scripts and prior evidence within scope as needed. Use [risk selection](references/risk-selection.md) only for difficult tradeoffs.

# Verification

Check boundaries, counterexamples and protected behavior against plausible faults. For a material threshold with known discrete precision, cover the threshold and its nearest valid neighbors on both sides. An explicit comparison such as "more than" or "at most" already fixes the threshold's own outcome; test it even when the precision is unknown, and ask only for the granularity of its neighbors. Never guess the unit. Combine cases only if each fault stays detectable.

Distinguish required from optional checks and proposed coverage from actual runs on this version. Stop when the requested decision is supported. Never weaken acceptance to fit available tools.

## Outputs

Reply once in simple Chinese, inline by default. For simple plans give scenarios, inputs and expected observations directly. Load the [template](assets/test-plan-template.md) only for a reusable plan or matrix. Show risks, coverage, gaps and open decisions once. Group relevant prerequisites, safe data, isolation, entry and exit conditions and exclusions. Use stable IDs where helpful.

Workers return drafts. Only an explicitly authorized owner may save the matching `.protean/work/<summary>/test-plan.md`. Preserve unrelated text, use project or conversation language and read back edits. See [testing conventions](../_shared/references/testing.md) for unclear selection or evidence rules.

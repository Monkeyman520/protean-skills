---
name: protean-test-write
description: "Write or strengthen behavior-focused tests, fixtures, or manual cases for a known expectation, coverage gap, or regression. Keep production code out of scope."
metadata:
  type: atomic
---

# Write a test that can catch the fault

## Inputs

Use a behavior, confirmed example, defect, test plan, or task. Identify the expectation and its independent source, allowed paths, requested format, local conventions, and any execution limits. Ask if ambiguity would change the assertion.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Author only requested test assets. Draft inline unless file edits are authorized. Never edit production code, install dependencies, or change build or runner settings. Do not run tests without execution authority; a request to write is not a request to run.

## Workflow

1. Inspect nearby tests and the public behavior. Reuse valid coverage, project fixtures, and established tools. If coverage already suffices, point to the assertion instead of duplicating it.
2. Choose a [test pattern](references/test-patterns.md) that observes the actual risk. Use independent expected values and a meaningful failure case. Distinguish current behavior from required behavior.
3. Write the smallest readable scenario, data, and assertions. Keep setup isolated and cleanup safe. Prefer stable public outcomes over incidental implementation details. Preserve unrelated work.
4. Inspect the diff and [challenge the test](references/fault-detection.md). Would a plausible incorrect result fail for the right reason? Do not weaken assertions, skip failing cases, or refresh snapshots just to pass.
5. Only when permitted, perform a focused self-check using existing tools after checking hooks and side effects. Respect caller exclusions, order, and budget. If the caller owns the run, leave execution to it.
6. Correct only diagnosed test defects within write authority and remaining limits (default at most two extra attempts; stop after two without progress). Preserve unexpected failures for investigation. Stop before broad QA or product fixes.

## Outputs

In simple Chinese, report the assets or reusable coverage, behavior protected, expected failure signal, and actual self-check results or "not run". Identify missing proof and the next useful check. A new test is not evidence that the product passed.

Use project language or else conversation language for manual cases. Return paths and case IDs to the owner; do not edit shared records.

## Supporting Files

- For shared selection and evidence rules, see [testing conventions](../_shared/references/testing.md) if available.

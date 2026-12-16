---
name: protean-test-write
description: "Write or strengthen behavior-focused tests, fixtures, or manual cases for a known expectation, coverage gap, or regression. Keep production code out of scope."
metadata:
  type: atomic
---

# Goal

Protect the requested behavior with the smallest test that can distinguish it from a plausible fault.

## Inputs

Use a rule, example, defect, plan or task. Identify the independent expectation, allowed paths, format, execution limits and project conventions. Clarify ambiguity that would change the assertion.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Draft inline unless authorized to edit the requested test assets. Writing does not authorize execution. No product edits, installations, runner or build changes, or shared record updates.

## Workflow

Use the lightest sufficient effort (`auto`: `quick`, `focused` or `deep`) within the remaining budget. Never drop required checks.

Inspect relevant permitted tests and public behavior. If an existing assertion covers the risk, point to it and stop. Otherwise reuse local fixtures and tools. Derive expected values from the requirement or an independent example, never from the operation under test.

Write one readable scenario per gap. Prefer stable public outcomes, isolated data and safe cleanup. Preserve unrelated work. Consult [patterns](references/test-patterns.md) only for a difficult test boundary.

# Verification

Read back edits and inspect the diff. What incorrect result would fail this assertion, and why? Use [fault detection](references/fault-detection.md) if unclear. Never weaken assertions, skip failures or refresh snapshots to pass.

Run a focused self-check only if authorized and not reserved for the caller. Check hooks and effects first; honor exclusions, order and remaining budget. Correct only diagnosed test defects within scope (default at most two extra attempts; stop after two without progress). Preserve unexpected failures and stop before broad QA or product repair.

## Outputs

In simple Chinese give the asset or existing assertion, protected behavior, failure signal and observed result or "not run" once. Identify missing proof and the next useful check. Authoring is not a product pass. Return paths and case IDs to the owner. Use project or conversation language for manual cases. See [testing conventions](../_shared/references/testing.md) for evidence handoffs.

---
name: protean-test-run
description: "Run selected existing tests or approved manual checks with project or agent tools. Collect versioned observations, distinguish failures from missing proof, and report gaps without repairing."
metadata:
  type: atomic
---

# Goal

Establish what actually ran, what happened and what remains unverified for the requested version.

## Inputs

Use the target, selection, plan or task. Keep required checks, exclusions, order, environment, effect limits and stops. Without a selection, prefer relevant existing checks over the full suite.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Execute only authorized checks. No new tests, fixes, snapshot acceptance, installs, environment changes or unapproved writes. Plans and available tools grant no permission. Do not broaden a selector or restore exclusions through defaults or hooks.

## Workflow

Use the lightest sufficient effort (`auto`: `quick`, `focused` or `deep`) within the remaining budget. Never drop required checks.

Check the working directory, version including local edits, relevant scripts, filters, settings, hooks and prerequisites. Confirm data, isolation, resource caps, cleanup and effects on accounts, network, artifacts and shared state. Pause before unsafe or unauthorized operations.

Use the specified method. If unspecified, choose the most reliable permitted project or agent tool. Disclose substitutions and limits; block if a required method is unavailable. Consult only relevant guidance for [browser](references/browser.md), [API](references/api.md) or [performance](references/performance.md) checks.

Reserve budget, run the selection and observe actual matches, assertions, results and exit status where applicable. Respect timeouts and stop rules. Reconcile live processes and effects after timeout before further action.

Never retry deterministic failures or automatically repeat real effects. Only for suspected instability, rerun unchanged safe checks with permission (default two extra attempts maximum). Retain every attempt. Count reruns separately from repairs against the same budget. Stop on sufficient evidence, a gate, exhaustion or two attempts without progress.

# Verification

Compare expected and observed behavior per case. Distinguish `passed` from `failed` assertions, execution `error`, `blocked` prerequisites, `skipped` or `not_run` cases and `flaky` results across comparable attempts. Zero matches, skips, missing proof, human instructions or exit zero alone cannot establish success. Separate case counts from attempts.

Distinguish suspected product, test, environment or dependency faults from instability and unknowns. Cite observations and uncertainty, not just exit codes. A baseline claim needs comparable prior evidence. See [testing conventions](../_shared/references/testing.md) for ambiguous status or handoffs.

## Outputs

In simple Chinese give the outcome once, with version, method, counts, attempts, expected vs actual behavior, failures, omissions and next decision. Return redacted evidence inline. Use the [template](assets/test-evidence.md) only for structured handoffs.

Only an authorized standalone owner may update the matching `verification.md`. Preserve unrelated text, use project or conversation language and read back edits.

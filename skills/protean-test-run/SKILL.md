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

For a specified method, verify its scope and safety without surveying alternatives. Otherwise choose the smallest reliable existing check and permitted tool for the goal. Disclose substitutions and limits; block if a required method is unavailable.

Reuse confirmed facts for the current version and environment. Verify remaining prerequisites: working directory, local edits, scripts, filters, settings, hooks, data, isolation, resource caps, cleanup and effects on accounts, network, artifacts and shared state. Pause before unsafe or unauthorized operations. Consult [browser](references/browser.md), [API](references/api.md) or [performance](references/performance.md) guidance only for relevant gaps.

Reserve budget and run the selection. Capture matches, assertions, results and applicable exit status. Honor timeouts and stops. Reconcile live processes and effects after timeout before further action.

Never retry deterministic failures or automatically repeat real effects. Only for suspected instability, rerun unchanged safe checks with permission (default two extra attempts maximum). Retain every attempt. Count reruns separately from repairs against the same budget. Stop at a gate, exhaustion or two attempts without progress.

# Verification

Zero matches leave the requested behavior unverified. Report the selector, count and exit status; do not widen the search. Skips, missing proof, human instructions or exit zero alone cannot establish success.

Compare expected and observed behavior per case. Keep `passed`, `failed`, `error`, `blocked`, `skipped` and `not_run` distinct. Mark conflicting comparable outcomes `flaky`. Count cases separately from attempts.

Stop on sufficient evidence. Separate suspected product, test, environment or dependency faults from instability and unknowns; do not expand into debugging. Baseline claims need comparable prior evidence. See [testing conventions](../_shared/references/testing.md) for ambiguous status or handoffs.

## Outputs

Give one redacted result in simple Chinese. Group matching outcomes; include version, method, counts, attempts, expected vs actual behavior, failures, omissions and any needed decision. Default to inline; use the [template](assets/test-evidence.md) only for structured handoffs.

Only an authorized standalone owner may update the matching `verification.md`. Preserve unrelated text, use project or conversation language and read back edits.

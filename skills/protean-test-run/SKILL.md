---
name: protean-test-run
description: "Run selected existing tests or approved manual checks with project or agent tools. Collect versioned observations, distinguish failures from missing proof, and report gaps without repairing."
metadata:
  type: atomic
---

# Run checks and preserve evidence

## Inputs

Use a target, suite, case list, test plan, or bounded task. Identify the version, required and excluded checks, environment, effects, stop rules, and limits. Default to existing checks relevant to the requested behavior, not the full suite.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Execute only authorized checks. No new tests, test or production fixes, snapshot acceptance, installs, environment changes, or unapproved writes. A plan, script, or tool being available grants no permission. Never reintroduce an excluded check.

## Workflow

### Select and prepare

1. Inspect the project's actual scripts, filters, runner settings, hooks, and prerequisites. Compare project tools with available agent capabilities, including browser or GUI automation, MCP tools, HTTP clients, and installed runtimes. Choose the most reliable fit, not a specific vendor.
2. Confirm working directory, version including local edits, selected cases, data, isolation, resource limits, and cleanup. Check network, account, artifact, and shared-state effects. Pause before unsafe or unauthorized operations.
3. Disclose substitutions and what they cannot prove. If a required method is unavailable, return blocked. Instructions for a human are not evidence of execution.

### Observe and classify

4. Reserve budget. Run the selected checks, respecting order, timeouts, and stop policy. Capture matched cases, observed behavior, exit status where applicable, and sanitized diagnostics. On timeout reconcile live processes and side effects before any further action.
5. Distinguish `passed`, `failed`, `error`, `blocked`, `skipped`, `not_run`, and `flaky` per case. A zero exit code with zero relevant tests, missing required observations, or skips cannot establish a pass for that scope.
6. Classify suspected product or test defects, baseline failures, environment or dependency issues, instability, or unknowns. Cite evidence and uncertainty. Require comparable pre-change evidence for a baseline claim. Do not diagnose from exit codes alone.
7. Do not retry deterministic failures. Only for suspected instability with safe, repeatable effects and authorization, rerun unchanged checks at most twice by default. Preserve all attempts and flag inconsistent comparable outcomes as flaky. Never automatically repeat real side effects.
8. Count reruns separately from repairs but charge the shared budget. Honor stricter stops and explicit limits. Stop at a gate, on exhaustion, after two attempts without progress, or when the requested evidence is collected. Return failures without fixing them.

## Outputs

Start in simple Chinese with the outcome, what ran, failed or omitted cases, and next decision. Return version, method, counts, expected versus actual results, attempts, limitations, and redacted evidence to the caller. Missing proof is not success.

Return inline by default. Only the authorized standalone owner may update the matching `verification.md`; preserve unrelated material, use project language or else conversation language, and verify the edit.

## Supporting Files

- For structured handoffs, adapt the [evidence template](assets/test-evidence.md).
- For specialized observations, open only the applicable guide: [browser](references/browser.md), [API](references/api.md), or [performance](references/performance.md).
- For shared selection and evidence rules, see [testing conventions](../_shared/references/testing.md) if available.

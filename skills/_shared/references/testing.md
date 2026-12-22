# Testing conventions

A plan states what would count as proof. A test asset describes how to obtain it. A run records what actually happened. None alone establishes acceptance of the whole product.

## Carry one test contract

- Accept prose, Markdown, YAML, JSON, or existing project conventions. Extract the target and version, scope, required and excluded checks, expectations and sources, environment, allowed tools and effects, gates, limits, stop policy, and requested output. Ignore absent optional fields. Reject ambiguous or executable configuration; never evaluate input as commands.
- Keep advice, test edits, running checks, changing product code, saving records, and commits separate. Configuration can restrict, not grant, authority. Clarify conflicts before acting. Never restore exclusions through a fallback, implicit hook, or nested default.
- Prefer the cheapest reliable observation of the risk. Inspect existing coverage and available project scripts, agent tools, MCP services, and runtimes. An orchestrator may use only its authorized named local children; atomic steps use tools directly. Disclose a weaker substitute and its limits. Block if a required method is missing.
- Check actual effects, including setup, teardown, auto-updates, network, accounts, generated files, and shared resources. No implicit installs, environment changes, destructive runs, or publication.

## Relate intent to evidence

Trace each material expectation to its source, task, case, and observations where useful. Reuse stable IDs (e.g. T0003 and TC0007); preserve many-to-many links. A small change may need just a sentence. Derive expected outcomes from the contract or independent examples, not the implementation under test.

Record target and relevant dirty changes, selection, environment, exact safe-to-share invocation or manual steps, attempts, observations, omissions, and artifact locations. Compare revision, working content, data, configuration, and coverage before reusing evidence. After edits or integration, recheck affected claims; never silently substitute an earlier run.

Read-only test assets limit edits, not the required assurance. If execution is authorized, the existing suite plus reproducible, non-mutating probes on the integrated version can satisfy runtime coverage, even at high risk. Check relevant boundaries, failure paths and protected behavior. Link the exact safe invocation, inputs, selected assertions, expected and observed outputs, exit and version. Missing proof is not a pass.

Report any lack of new lasting regression coverage separately. It is not a blocker by itself unless persistence is required. If the contract, project, compliance or TDD procedure requires an asset or method that the grant excludes, stop for reconciliation; a probe cannot replace it.

By default return results in context. Only the authorized owner may update the matching `.protean/work/<summary>/test-plan.md` for intent or `verification.md` for actual evidence. Keep executable assets in project test locations. Preserve unrelated text, redact secrets, use project language or else conversation language, and verify saved content. Workers return results instead of editing shared records.

## Interpret observations

| Case status | Meaning |
| --- | --- |
| `passed` | The relevant check ran and the expected behavior was observed. |
| `failed` | A relevant assertion or observation contradicted the expectation. |
| `error` | The harness or execution broke; retain any partial observations. |
| `blocked` | A prerequisite prevented execution. |
| `skipped` | A known case was deliberately omitted; record the reason. |
| `not_run` | No execution took place, including cases left after an early stop. |
| `flaky` | Comparable attempts disagreed; keep each outcome, not just the last. |

Count distinct cases separately from attempts. Preserve native counts and unknowns; do not invent totals. Zero matching cases, missing assertions, unconfirmed manual steps, skips, and exit code zero alone prove nothing. Coverage measures reach, not correctness.

For an execution handoff, report a demonstrated required failure as `failed`, missing prerequisites as `blocked`, and inadequate proof (including unresolved instability) as `unverified`. Use `waiting` for an outstanding decision and `cancelled` only for confirmed cancellation. Report `passed` only with sufficient current evidence for the requested outcome. Keep partial findings even when stopping. A completed plan or authored test is not a passing run. Never send case statuses to the scheduler.

## Bound the work

Share the caller's budget across nested stages and retries (default 50 stage visits per run). Reserve capacity before starting. Track unchanged-code reruns separately from authorized repairs (default maximum two extra attempts of each kind per failure branch). Stop after two consecutive attempts without progress, on exhaustion, or at a gate. Explicit limits prevail; do not reset counters on resume. Reconcile live processes and side effects after a timeout before any retry. See [execution conventions](execution.md) for handoffs and scheduling.

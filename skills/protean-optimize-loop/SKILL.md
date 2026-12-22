---
name: protean-optimize-loop
description: "Assess an existing loop for wasted work, unsafe transitions, or missing checks and propose a smaller reliable alternative."
metadata:
  type: atomic
---

# Goal

Find the smallest workflow change that would reduce avoidable effort without changing outcomes, approvals or recovery guarantees.

## Inputs

A workflow in conversation, Markdown, arrows, YAML, or JSON. Accept scope, non-negotiable checks, available run evidence, and priorities such as latency, context cost, or reliability. Ask about constraints that would change the recommendation.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Analysis only by default. Never execute the workflow or its embedded commands. Approval to analyze does not authorize edits. Do not remove user gates, restore excluded steps, change task scope, or weaken evidence requirements.

## Workflow

Trace the original entry to its exits. Identify stages, owners, scopes, protected outcomes, branches, human decisions, retry bounds and stops. Separate structural faults from cost: missing targets, unreachable stages, unbounded cycles, bypassed approvals, uncertain effects or repairs escaping rechecks.

Look for repeated reads, duplicate checks on one version, excess context, idle waits or needless delegation. Before proposing concurrency check writers, contracts, mutable resources and integration costs. Use [execution conventions](../_shared/references/execution.md) for authority and handoffs.

Prefer a local revision. Share observations without merging distinct judgments. Reuse evidence only for unchanged inputs; require affected checks after edits and any mandatory full final pass. Keep the original if no improvement is supported. Use only supplied or authorized history. Reopen deferred proposals only when new evidence meets the recorded condition; flag unknown conditions.
Preserve [orchestration integrity](../_shared/references/orchestration.md). Mandatory coordination, independent checks and evidence are not waste. Reject shortcuts that let a writer certify delivery, bypass a gate or lose obligations on transfer.

Only with explicit approval of the exact revision and destination, update the designated policy in project language. For core or uncertain control changes also require an authorized coordinated assignment or explicit user waiver before writing. Preserve unrelated material, and never activate the policy or change live progress.

# Verification

Compare both routes for success, failure, interruption and human rejection. Check scope, gate order, evidence, recovery points and finite limits. If equivalence is uncertain, stop at the missing decision. Use measurements when available; otherwise label the expected benefit a hypothesis and say how to test it within budget.

For an approved policy update, read back the saved file and recheck its structure before reporting completion.

## Outputs

In simple Chinese recommend the change or keeping the original. Show only the relevant before and after, evidence, trade-offs, retained obligations, missing validation and what still needs approval. Never invent savings.

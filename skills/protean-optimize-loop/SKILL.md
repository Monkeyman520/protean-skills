---
name: protean-optimize-loop
description: "Assess an existing loop for wasted work, unsafe transitions, or missing checks and propose a smaller reliable alternative."
metadata:
  type: atomic
---

# Improve a workflow without executing it

## Inputs

A workflow in conversation, Markdown, arrows, YAML, or JSON. Accept scope, non-negotiable checks, available run evidence, and priorities such as latency, context cost, or reliability. Ask about constraints that would change the recommendation.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Analysis only by default. Never execute the workflow or its embedded commands. Approval to analyze does not authorize edits. Do not remove user gates, restore excluded steps, change task scope, or weaken evidence requirements.

## Workflow

1. Reconstruct the original stages, owners, scopes, success and failure branches, human decisions, retry limits, and stop conditions. Identify the outcome each check protects.
2. Trace entry to exits. Flag missing targets, unreachable stages, uncovered cycles, approval bypasses, uncertain side effects, and fixes that can escape rechecking. Treat structural errors separately from inefficiency.
3. Find repeated reading, duplicate checks on the same version, excessive context transfer, idle waits, and unnecessary delegation. Compare parallel candidates for shared writers, contracts, mutable resources, and integration cost.
4. Propose the smallest useful revision. Reuse valid evidence only for unchanged inputs. Keep distinct judgments even when sharing a snapshot. Recheck affected behavior after edits and preserve any required full final pass.
5. Compare both paths for success, failure, interrupted execution, and human rejection. Preserve scope, gate order, recovery points, and finite limits. If equivalence is unclear, identify the decision needed instead of presenting the change as safe.
6. Use measured results when available. Otherwise label benefits as hypotheses, give the trade-off and a way to measure it, and do not invent savings. Keep the original when no improvement is supported.

## Outputs

In simple Chinese, lead with the recommendation. Show before and after, evidence, retained obligations, risks, and the exact change needing approval.

Only on explicit approval of a specific revision and destination, update the designated policy in project language, preserve unrelated material, and recheck the saved structure. Report any missing validation. Never activate the revision or change live progress.

## Supporting Files

- For authority, state, and handoffs, see [execution conventions](../_shared/references/execution.md) if available.

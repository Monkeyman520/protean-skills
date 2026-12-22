---
name: protean-check
description: "Compare an implementation or deliverable with user intent, approved requirements, and exclusions. Identify missing outcomes, deviations, and unauthorized extras in both directions."
metadata:
  type: atomic
---

# Goal

Tell the owner which agreed outcomes are present, missing or different, and whether the delivery exceeds its authority.

## Inputs

Use the original request and applicable decisions, acceptance criteria, specification, ticket, or task. Identify the actual deliverable, version, comparison point, required constraints, and exclusions. A clear conversation is enough; no formal spec is required.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Assess alignment only. Do not repair, change requirements, approve deviations, or update project status. Do not expand into a general code review. Use only permitted observations and current evidence. A plan is neither permission nor proof.
For core delivery apply [orchestration integrity](../_shared/references/orchestration.md). Require a fresh read-only context distinct from the writer and risk reviewer. Return the checker identity, inspected version and evidence. If required isolation is unavailable, report blocked to the owner; never substitute the writer's assessment.

## Workflow

Use confirmed requirements, not incidental design choices or drafts. Resolve disputed scope with [intent matching](references/intent-matching.md). Keep source references, exclusions and protected behavior. Ask about material conflicts and proceed only on unaffected criteria.

- From request to result: trace each material obligation to observable behavior, including collaborators and integration where needed. Passing checks prove only their assertions.
- From result to request: map each material change to an approved outcome or necessary in-scope support. Mark unexplained additions as `extra`, outside the criteria count. Distinguish unclear authority from a proven violation.

Reuse current evidence within budget. Stop at the requested boundary; do not invent or relax criteria. For a short check of undisputed facts, skip optional reading; open a reference only when its condition applies.

# Verification

Classify each criterion once. Use `satisfied` only when evidence supports the full required scope. Use `partial` for a proven subset with a confirmed shortfall, `unverified` when proof is insufficient. State what a sample proves without extending it to unseen cases.

Use `missing` for confirmed absence, `deviation` for contrary behavior, `conflict` for incompatible sources or `not_applicable` with justification. Link duplicate evidence without merging distinct obligations.

Pass only when every applicable mandatory criterion is satisfied with no proven scope violation or unresolved required decision. Local success cannot prove an integrated result. This judgment is not user acceptance.

## Outputs

In simple Chinese give the verdict once. Connect each source and expectation to the actual result, evidence and finding. Separate extras, exclusions, unknowns and the smallest next check or decision. Use the [matrix](assets/acceptance-matrix.md) when it clarifies multiple obligations or versions; then state each criterion only there and add prose only for what the rows lack. Follow [quality conventions](../_shared/references/quality.md) only for handoffs or tracked findings.

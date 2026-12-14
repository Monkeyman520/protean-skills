---
name: protean-check
description: "Compare an implementation or deliverable with user intent, approved requirements, and exclusions. Identify missing outcomes, deviations, and unauthorized extras in both directions."
metadata:
  type: atomic
---

# Check the result against the request

## Inputs

Use the original request and applicable decisions, acceptance criteria, specification, ticket, or task. Identify the actual deliverable, version, comparison point, required constraints, and exclusions. A clear conversation is enough; no formal spec is required.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Assess alignment only. Do not repair, change requirements, approve deviations, or update project status. Do not expand into a general code review. Use only permitted observations and current evidence. A plan is neither permission nor proof.

## Workflow

### Establish the obligations

1. Reconstruct the agreed scope using [intent matching](references/intent-matching.md). Separate confirmed requirements, mandatory constraints, alternatives, assumptions, and incidental implementation details.
2. Break material obligations into observable criteria, including exclusions and preservation of existing behavior where required. Keep source references. Ask about conflicts that change the verdict; continue only on unaffected criteria.

### Compare in both directions

3. Forward: trace every scoped criterion to the delivered result and relevant evidence. Inspect the behavior and its collaborators, not just matching names, tasks, or tests. Passing checks cover only their assertions.
4. Reverse: map each material change to an authorized outcome or necessary in-scope support. Flag an unexplained addition as an `extra` for assessment; distinguish a proven scope violation from unclear authority. Keep extras outside the requirement count.
5. Classify each criterion once: `satisfied` with appropriate proof, `partial` for a demonstrated subset, `missing` for confirmed absence, or `deviation` for contrary behavior. Use `unverified` for insufficient proof, `conflict` for incompatible sources, and `not_applicable` only with a supported reason.
6. Check the integrated result when the obligation spans tasks. Do not infer global compliance from local success. Link duplicate observations without hiding distinct unmet criteria.
7. Stop at the requested scope. Report unresolved source questions, inaccessible evidence, and the smallest next observation. Never invent acceptance criteria or silently relax a requirement.

## Outputs

In simple Chinese, lead with whether the scoped requirements are met. Show source, expectation, actual result, evidence, and verdict for each material criterion. List extras, exclusions, uncertainties, and next decisions separately.

Pass only with all applicable mandatory criteria satisfied and no proven scope violation or unresolved required decision. Distinguish a demonstrated failure from missing proof. Finishing the comparison does not grant user acceptance. Return the result to the owner.

## Supporting Files

- For multiple obligations or versions, adapt the [acceptance matrix](assets/acceptance-matrix.md).
- For finding status and handoffs, see [quality conventions](../_shared/references/quality.md) if available.

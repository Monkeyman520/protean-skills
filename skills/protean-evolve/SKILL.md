---
name: protean-evolve
description: "Analyze evidence of recurring or consequential workflow problems, propose the smallest useful improvement, or assess an existing change. Never apply proposals or start another cycle."
metadata:
  type: orchestrator
---

# Propose and evaluate one bounded improvement

## Inputs

Identify the target behavior, desired outcome, evidence, constraints, and requested endpoint. Accept a retrospective, project lesson, workflow, user correction, or comparison of actual runs. Ask which target matters if alternatives would change the result.

In `auto` select `analyze` to explain a gap, `propose` for a change recommendation, or `evaluate` to assess a specific prior change. Do not infer implementation from the mode.

## Scope

Run only on explicit user request or as a named step in an authorized parent flow. Advice is not execution permission. An explicit request for this predefined flow covers only the necessary named children. Show any custom or ambiguous route and wait for approval unless already approved.

Use only the three children below under this repository's `skills/`. Pass the same or narrower authority. Default to inline analysis. Never implement a proposal, edit policies, change code or configuration, install, commit, publish, or invoke `skill-manager`. Skill changes require a separate explicit user request to use that manager.

Do not start workers, execute the target workflow, test proposed instructions on live tasks, call yourself, invoke an enclosing coordinator, or schedule another cycle. Saved policies cannot enable this flow.

## Workflow

### Establish a baseline

1. Confirm the affected decision, scope, expected behavior, current result, impact, and exclusions. Use only supplied or explicitly authorized history. Separate a single incident from independent recurrence.
2. Use the requested endpoint. For evaluation, identify the prior proposal, actual implementation, comparable evidence, and protected behavior. If these are missing, name the gap rather than inventing a baseline.

### Fill only the necessary gaps

3. Reuse sufficient evidence. Otherwise select from this ordered list, skipping unnecessary and excluded steps:
   - `protean-reflect`: pass the bounded execution evidence and question. Receive redacted findings, independent observations, and limitations. Read-only.
   - `protean-learn`: pass selected findings and scope for extraction or evaluation. Receive reusable candidates, evidence, and conflicts. Request capture only for an explicit user grant to save confirmed project lessons at that destination, never for the proposal itself.
   - `protean-optimize-loop`: only for an explicitly requested workflow optimization. Pass the existing loop, evidence, and protected gates for analysis only. Receive a proposed alternative, risks, and retained checks. Never pass policy write permission.
4. Run selected steps serially, at most once each, within remaining parent limits. Respect [authority boundaries](references/authorization.md). No retries or fallback expansion. Stop on a required missing capability, unsafe write, unmet gate, or unresolved child outcome. Report partial results and actual effects.
5. In analyze mode, stop with the supported explanation or remaining uncertainty. Never turn a request for diagnosis into a change program.

### Recommend or assess

6. For propose, follow [improvement routing](references/improvement-routing.md). Identify the cheapest adequate intervention, evidence, affected owner, trade-offs, and a reason to prefer it over doing nothing. Rank as `high`, `medium`, `low`, `defer`, or `no-change`.
7. Define observable acceptance and failure cases, adjacent valid behavior, forbidden effects, and required evidence. State the smallest decision needed. Keep the proposal separate from implementation authority.
8. For evaluate, compare the original trigger and protected behavior against actual outcomes using [effectiveness checks](references/effectiveness.md). Distinguish the presence of an edit from proof it worked.
9. Return after one cycle. For inconclusive evidence, identify the next observation needed without collecting it through an unapproved run.

## Outputs

In simple Chinese, lead with the finding, recommendation, or verdict. Include relevant sources, scope, confidence, risks, limitations, skipped stages, and any verified lesson writes.

Report implementation and effectiveness separately. An applied change remains unverified without behavior evidence. No change is a valid result. Never mark the underlying work complete on the strength of a proposal.

## Supporting Files

- For a proposed change, adapt the [evolution proposal](assets/evolution-proposal.md).
- To define or compare behavioral checks, use the [evaluation case](assets/evaluation-case.md).
- For evidence and scope across stages, see [learning conventions](../_shared/references/learning.md) if available.

---
name: protean-debug
description: "Diagnose an unexpected result, failing check, intermittent error, or slowdown. Explain the supported cause or remaining hypotheses without changing product behavior."
metadata:
  type: atomic
---

# Find the cause of a failure

## Inputs

Start with a symptom, failed check, error, or performance change. Identify expected versus actual behavior, version, triggering conditions, last known good result, and allowed observations. A report or trace is enough to start.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Diagnose only. Do not fix code, change assertions, dispatch workers, or infer authority to execute commands. Ask before crossing a data, access, or write boundary. Honor exclusions even when they prevent reproduction.

Use existing project and agent tools within permission. Require specific authority for temporary instrumentation, isolated experiments, or diagnostic files. Never experiment on live user data.

## Workflow

### Establish the failure

1. Choose `auto` by default: start `quick` for a clear local fault, use `focused` for competing causes, or go `deep` for intermittent, cross-system, or timing-sensitive failures. Escalate only when useful and permitted.
2. Pin the symptom and source of the expectation. Compare relevant versions, inputs, configuration, and environment. Distinguish a baseline failure, product defect, broken check, and missing prerequisite.
3. Use a safe [investigation method](references/investigation.md) to reproduce or reconstruct the failure. Preserve the original trigger before reducing it. Without execution rights, reason from available artifacts and state what was not observed.

### Test explanations

4. Trace the earliest divergence between expected and actual state. Separate symptom, immediate cause, underlying mechanism, and contributing factors.
5. Predict a distinguishing result for each plausible explanation. Prefer the smallest permitted observation that could disprove the leading one. Record counterevidence and eliminate refuted hypotheses.
6. Apply the [causal evidence standard](references/causal-evidence.md). Classify the cause as `confirmed`, `probable`, or `unknown`. Use `refuted` for individual rejected hypotheses. A plausible story is not permission to repair.
7. Stop when the requested diagnosis is supported, the budget ends, two consecutive attempts add no information, or the next observation requires new authority. Reconcile outstanding effects and remove only owned temporary artifacts when authorized.

## Outputs

Lead in simple Chinese with the supported cause or uncertainty. Give the trigger, decisive observations, counterevidence, limitations, and next discriminating check. Suggest the smallest correction and how to verify the original symptom, without applying it.

Return the target version, evidence, and any residual effects to the caller. If a confirmed cause is required but absent, return unverified or blocked as appropriate. Never equate diagnosis with resolution.

## Supporting Files

- For finding status and handoffs, see [quality conventions](../_shared/references/quality.md) if available.

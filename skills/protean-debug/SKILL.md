---
name: protean-debug
description: "Diagnose an unexpected result, failing check, intermittent error, or slowdown. Explain the supported cause or remaining hypotheses without changing product behavior."
metadata:
  type: atomic
---

# Goal

Explain the observed failure well enough to guide the next decision. Prefer an honest gap to a confident guess.

## Inputs

Start with a symptom, failed check, error, or performance change. Identify expected versus actual behavior, version, triggering conditions, last known good result, and allowed observations. A report or trace is enough to start.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Diagnose only. Do not fix code, change assertions, dispatch workers, or infer authority to execute commands. Ask before crossing a data, access, or write boundary. Honor exclusions even when they prevent reproduction.

Use existing project and agent tools within permission. Require specific authority for temporary instrumentation, isolated experiments, or diagnostic files. Never experiment on live user data.

## Workflow

Use the original trigger and a trusted expectation. Compare the relevant versions, inputs, settings and environment. Distinguish an existing failure, product fault, broken check and missing prerequisite. Preserve the trigger before reducing it. Without execution rights reconstruct from permitted artifacts, marking unobserved steps.

Default to `auto`: a decisive local trace can be `quick`; use `focused` contrasts for competing causes or go `deep` for intermittent, timing or cross-system failures within budget. Choose a safe [investigation method](references/investigation.md) when reproduction is difficult.

Locate the earliest divergence. For each plausible explanation predict what would differ. Prefer the smallest permitted observation that could disprove the leading explanation. Stop once supported, at a gate or limit, or after two consecutive attempts without new information. Reconcile outstanding effects; clean up only owned artifacts with permission.

# Verification

Apply the [causal evidence standard](references/causal-evidence.md). A `confirmed` cause links trigger, incorrect transition and effect while ruling out material alternatives. Use `probable` for a favored mechanism with a gap, `unknown` if unresolved and `refuted` for rejected hypotheses. Separate contributing factors from the immediate failure and underlying mechanism.

## Outputs

In simple Chinese give the cause or uncertainty once, with version, trigger, decisive evidence, counterevidence, limits and residual effects. Suggest the next distinguishing check or smallest correction and how to verify the original symptom. Diagnosis is not resolution. If confirmation is required but absent, return unverified or blocked per [quality conventions](../_shared/references/quality.md).

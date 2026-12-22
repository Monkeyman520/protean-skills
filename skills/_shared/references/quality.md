# Quality conventions

Keep five decisions separate: what caused the symptom, what risks the change introduces, whether it meets the request, whether completion is proven, and whether a simpler equivalent exists. A report can be complete while its subject fails a gate.

## Scope and authority

Carry the task, wave, or run identity, source of expectations, baseline and target (including local edits), exclusions, required coverage, permitted effects, independence, and remaining limits. Respect the caller's endpoint. Do not infer writes, execution, delegation, credentials, external disclosure, or publication from available tools or saved instructions. Never restore an excluded check under a different name.

For independent change assessments, give each reviewer the original task and exclusions, the pre-write baseline or a trustworthy exact diff against it, the same integrated result and relevant test observations. Include additions, deletions and protected scope. Prefer accessible versioned pointers to duplicate content; disclose only permitted material. If comparison evidence is incomplete, identify the affected claims; do not infer compliance from the final file alone.

Use project or agent tools only within authority. Inspect side effects first. Respect gates and the shared budget; stop on exhaustion, unsafe effects, or two consecutive attempts without progress. Do not reset counters, retry uncertain effects, or start a second coordinator. See [execution conventions](execution.md) for worker and scheduler boundaries.

## Findings

A short observation is enough for a small issue. For tracked work, keep a stable ID (e.g. F0001), source and version, location, expected and observed behavior, evidence, impact, recommendation, and the check that could settle it. Preserve contrary evidence. Separate three judgments:

- **Severity** if true: `critical` for catastrophic consequences, `high` for substantial harm, `medium` for material local impact, `low` for minor impact, `info` for context.
- **Confidence** in the claim: `confirmed`, `probable`, or `uncertain`. State the basis, not a made-up percentage.
- **Disposition** now: `blocking` for a demonstrated unmet obligation, `needs-verification` for an unresolved question, `suggestion` for an optional improvement, or `informational` for context. A serious hypothesis can require more evidence without becoming a confirmed defect.

Merge only findings with the same demonstrated cause or violated obligation. Retain affected locations, independent observations, source IDs, and disagreements. Do not turn repeated opinions into evidence.

## Lifecycle

- Start `open`; use `investigating` while checking a claim. A change makes it `addressed`, not `resolved`. Resolve only after appropriate current evidence shows the original issue is gone.
- Use `dismissed` for a refuted claim with reasons. Use `deferred` or `accepted-risk` only on an explicit, authorized decision; record who, when, scope, version, and any revisit condition. Neither proves a fix nor silently waives a gate.
- Reopen when a failure recurs. Reassess stale evidence or decisions without erasing history. Keep finding state separate from case outcomes, worker results, and scheduler status.

## Evidence and handoff

For a delivery verdict, derive required gates from the request, [orchestration integrity](orchestration.md) and stricter project rules, not just the supplied checklist. Compare each gate with actual evidence, the integrated snapshot, actor identities and any scoped waiver. Self-checks cannot discharge independent gates. An authorized waiver limits the claim; it is not a pass.

Link each claim to the version, method, conditions, actual observations, and limitations. Reuse applicable [test evidence](testing.md) rather than rerunning everything. Check the combined result after integration; a worker's declaration is not proof.

Return the requested scope, verdict, blockers, coverage gaps, and next decision. Use `failed` for a demonstrated failure, `unverified` for insufficient proof, `blocked` for missing prerequisites, `waiting` for a required decision, and `cancelled` only after confirmed cancellation. Reserve `passed` for a supported stage outcome. Only the coordinator assigns scheduler status.

Default to inline results. Workers never edit shared records. Only an authorized owner may update the matching `.protean/work/<summary>/verification.md` for findings and evidence or link pending work from `progress.md`. Preserve unrelated content, redact sensitive data, use project language or else conversation language, and verify saved changes. Do not create a separate report by default.

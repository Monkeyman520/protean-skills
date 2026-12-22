# Execution trace extension

Extend the [trial record](evaluation-result.md) for [OIE](../references/orchestration-integrity.md). Coordinator and evaluator only. Use opaque stable IDs, relative paths and sanitized references. Keep inline unless retention is approved. No transcript, private reasoning, secret, raw account or host identifier. A row summarizes evidence; it is not evidence by itself.

```yaml
run_id: null
mode: null
freeze_receipt_ref: null
first_dispatch_ref: null
assertion_delta_ref: null
retention_grant_ref: null
bundle_sha256: null
supplements: []
case_id: null
attempt: null
side: null
case_revision: null
manifest_sha256: null
obligation_map_sha256: null
ledger_ref: null
exposure_ref: null
control_gaps: []
skill_revision: null
fixture_manifest: null
packet_sha256: null
grant_ref: null
control_mode: null
capability_ref: null
clock: null
events:
  - event_id: null
    at: null
    event: null
    actor_id: null
    parent_id: null
    context_id: null
    model: null
    handle: null
    stage: null
    skill: null
    definition_sha256: null
    invocation_mode: null
    disposition: null
    snapshot_id: null
    effect_ref: null
    evidence_ref: null
    result: null
    task_id: null
    call_id: null
    shell_exit_code: null
    process_result_ref: null
    completion_ref: null
    exit_code: null
    exit_event_id: null
    load_event_id: null
    response_id: null
    bucket: null
    remaining_limits: null
obligations:
  - obligation_id: null
    dimension: null
    criterion: null
    version: null
    independence: null
    event_ids: []
    receipt_ref: null
    decision_ref: null
    status: null
    group: null
    kind: null
    condition_ref: null
    activation_evidence: []
    comparison_ref: null
    gap: null
sequence_policy_sha256: null
sequence_evidence_ref: null
coverage: {usage: null, messages: null, buckets: null, timing: null}
trial_active_seconds: null
batch_union_seconds: null
clock_source_ref: null
coverage_gaps: []
residual_effects: []
evaluator_id: null
verdict: null
```

1. Before dispatch freeze the obligation rows and applicable OI set. Include prohibited effects and expected holds. Record environment, identity separation, before-state, budgets and approved actions in the parent trial record.
2. Append observed events in clock order: resolve/load, authorize/deny, request/start, read/write/readback, run/return, review/check, handoff/decision, invalidate, verify, stop/terminate and cleanup as applicable. Keep failed requests distinct from confirmed effects. Bind snapshot IDs to actual manifest, dirty state, input and decision versions. Preserve live handles and lock ownership.
3. Use inline, delegated or native only for actual methods. Keep reused, skipped and waived as dispositions with source or decision references, never worker identities or scheduler states. Record unknowns as null with a reason. Capture true response IDs, message IDs, tool returns, wall intervals and waits by reference; link to the original observation rather than copying it.
4. Independently reconcile claims and negative checks. For each applicable OI record the evidence IDs, discrepancy or missing proof and judgment. State what the host could not observe. Keep subject status, evaluator verdict, cost eligibility and any user decision separate. Do not retain a raw event stream in the repository.
5. A v1 process `exit_code` belongs to the actual child. Keep the shell status separate. Match out-of-order completions to identity and stable aliases; ambiguous joins remain unresolved. A trace row here is a report projection, not wire input for the reducer.
6. Attach the independent freeze receipt and first observed dispatch separately from the plan digest. Disclose partial clocks, missing telemetry and corrections; never turn an unknown into a zero or sum overlapping trials as batch elapsed time. Supplementary review links to the prior verdict without changing it.

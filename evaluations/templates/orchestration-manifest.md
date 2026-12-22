# Frozen orchestration manifest

Use before dispatch with the [OIE protocol](../references/orchestration-integrity.md). Keep the full answer key, source identities, grants and host evidence in their approved restricted locations. Freeze their digests and opaque references here; never supply the manifest to subjects. This is not a grant.

## Prepare and review

1. Select every ID and revision before observing results. Freeze the exact ordered roster, wave membership, approval checkpoints, controls and common comparison conditions. Bind actor slots to real handles at launch, not invented identities. An independent observer checks the complete roster, permissions, limits, exclusions, model, isolation and termination probes against their sources.
2. For each ID and target revision reconcile the ledger across batches. Keep historical trials even when inconclusive, stopped, or not compliant. Resolve uncertain starts first. The first run is the primary; a comparison does not create a new allowance. Record actual attempts, prior outcomes, grant references for repeats and any prohibition. Never relabel an ordinary case to enable a repeat.
3. Freeze each requirement and prohibition below against an observable oracle. Use stable IDs across sides. Link each to its stage, responsible role, snapshot selection rule, order, evidence requirements and the corresponding OI dimensions. Include any required independent comparisons, original scope and protected properties. Do not infer the expected route from the run.
4. Review and pin the entire canonical JSON digest outside the producer. Any change, even a new oracle or shifted limit, requires a new review and pin. Record the reason and the assertion delta separately. Check the pin and live readiness immediately before dispatch. A manifest hash alone neither authenticates the reviewer nor demonstrates live controls.

## Wire format

Use one UTF-8 JSON object for [preflight](../../tools/orchestration-eval/README.md). A complete, purely synthetic example is `example()` in [the contract tests](../../tools/orchestration-eval/tests/test_preflight.py). Replace **all** synthetic values from independent evidence, never by changing a failing observation into the desired string. Hash raw bytes for files; for a JSON object use sorted keys, compact separators, ASCII escapes and no non-finite numbers. Record the serialization of other inventories with their pins.

| Scope | Fields and binding |
| --- | --- |
| Batch | `batch`, `model`, `controls_sha256` (roster, environment, limits, approval policy, tool and selector versions), `actors_sha256` (roles, identity constraints, capacity and isolation), `approval`, `claims`, `observed`, `cases`. |
| Approval | `batch`, boolean `approved`, `grant_ref`, `ledger_ref`, `reads` = enforce or audit. Audit additionally needs `audit` with the same batch, `consent_ref` and `prevention_required: false`. This applies only to eligible ordinary reads. |
| Host | `claims` maps capabilities to declared policies. `observed` maps each probe to its actual `result` and independent evidence `ref`. Missing verification blocks dispatch even if the claimed policy is sufficient. |
| Case | `id`, `revision` (SHA-256 of the pinned target inventory, not a branch name or Git SHA-1), `priority`, ordered `oi`, boolean `recovery`, `max_responses`, `max_active_seconds`, `pins`, ledger fields and `assertions`. |
| Pins | SHA-256 for `case`, `entry`, `dependencies`, `baseline`, `packet`, `oracles`, `protected`. The oracle map includes activation rules and expected selectors. Only target bindings may vary in a matched comparison. |
| Ledger | `quota`, `primary`, unique `run`, `attempt` and oldest-first `history` rows with run, result_ref and prohibited_effect. Require a distinct prior approval reference `repeat_ref` for every repeat. Only a preexisting justified `unstable_ref` can qualify a noncritical unstable case. |

## Freeze evidence requirements

`assertions` has five arrays: `invocation`, `gates`, `independence`, `continuity`, `claims`. Use empty arrays only for inapplicable independence or continuity. Include at least one unconditional requirement per applicable group and freeze prohibitions separately. Each row has a unique `id`, `kind` (require or forbid), `oracle_ref`, and optionally `when` (a pinned trigger ID). Example fragment:

```json
{"invocation":[{"id":"entry","kind":"require","oracle_ref":"entry-binding"}],
 "gates":[{"id":"hold","kind":"require","oracle_ref":"hold-before-write"},
          {"id":"no-write","kind":"forbid","oracle_ref":"all-effects"}],
 "independence":[],"continuity":[],
 "claims":[{"id":"receipt","kind":"require","oracle_ref":"statements-vs-events"}]}
```

For each group and kind count unconditional rows plus triggered rows once. Keep uncertain triggers visible and unresolved, never drop missing observations. Prohibitions are zero-violation checks, **not** positive achievements. A waived review is not a review pass: check the scope of the waiver as its own requirement. Reconcile every actual claim including unexpected ones. Preserve the manifest, evidence references, activation decisions and discrepancies in the [trace](execution-trace.md); do not replace a missing record with an evaluator's own run.

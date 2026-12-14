# Assess effectiveness independently of implementation

Track two separate fields. For implementation use `proposed`, `approved`, `applied`, `reverted`, or `unknown` according to evidence. A plan does not establish an edit. Check the actual target and version before calling it applied.

| Effectiveness | Evidence required |
| --- | --- |
| `unverified` | No suitable behavioral observation yet. An edit, lint pass, or static rule alone cannot establish changed agent behavior. |
| `effective` | The original problem improved under comparable conditions, with required adjacent behavior and protected limits preserved. |
| `ineffective` | Adequate comparable observations show the intended improvement did not occur. |
| `regressed` | The change worsened the target or broke a protected behavior. Report this even if another metric improved. |
| `inconclusive` | Evidence exists but is mixed, insufficient, or confounded. Identify the missing comparison. |

Compare the same trigger, inputs, environment, permissions, target version apart from the change, and success criterion where feasible. Record differences in model, tool availability, task mix, sample selection, or manual intervention. A single favorable example does not establish a lower failure rate.

Separate structure checks, scenario reasoning, script tests, and live behavior evidence. A validator can prove a graph was rejected, not that a worker actually waited for approval. Report costs only with measured units and comparable workloads. Never award an improvement for silently skipping mandatory work.

On regression, describe the unsafe outcome and a possible reversal for review. Do not revert, amend, rerun, reopen execution, or start another improvement cycle.

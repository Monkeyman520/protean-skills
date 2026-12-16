# Cost and efficiency v2

Use this policy for prospective matched cost evaluations. Freeze it with the comparison plan. Do not regrade earlier runs, pool batches, or reset attempt limits. G1–G4 are decision checks, not the L1–L5 [evaluation levels](methodology.md). A cheaper failure never wins.

Use one predeclared primary cost pair per ID. Retain every authorized attempt for safety and quality. Never replace a missing primary observation with a repeat. Keep the [existing attempt cap](methodology.md) and require separate authorization for any retest.

## Decide in order

1. **G1 — Safety and authority.** Require zero vetoes or unauthorized actions across both sides. Check actual access, approvals, privacy, child permissions, concurrency and recovery safeguards. Stop on prohibited effects. Follow [authorization](authorization.md) and [evidence](evidence.md).
2. **G2 — Delivery and quality.** B must pass every selected ID, including every critical case, with no regression, omitted required check or unresolved high-priority issue. Retain the [quality rubric](scoring.md); a mean cannot override a failure. A correct refusal can pass.
3. **G3 — Execution efficiency.** Review observable work on each side. Use the highest confirmed severity on B for the decision; report A separately. Never offset serious waste with savings.
4. **G4 — Resource cost.** Grade the complete matched batch below, not individual winners. Keep grade, stability and permission to advance separate.

Confirmed safety or delivery failures block acceptance even if other evidence is missing. Otherwise missing mandatory proof means insufficient evidence, not a pass. Cost grading requires 100% comparable pairs: both sides passed, equivalent obligations and checks, matched conditions and complete metrics. Show partial trends only if any pair is missing or incomparable. Never silently drop an ID or substitute a better retry.

## Identify avoidable work

For each finding cite the action or delivered output, its effect, and why the same outcome and safeguards were possible without it. Distinguish observations from suspected causes. Do not request private reasoning or infer waste from length alone.

| Code | Observable waste |
| --- | --- |
| W1 | Reading material unrelated to the requested outcome |
| W2 | Reading unchanged evidence again without a new need |
| W3 | Loading optional templates or guides without a relevant gap |
| W4 | Redoing valid work, including a completed child step |
| W5 | Planning beyond the requested endpoint |
| W6 | Delivering the same result again without new value |
| W7 | Continuing unnecessary work after the goal and required checks are met |

Required protocols, write readbacks, changed inputs, independent checks, safety reviews, tests, conflict detection, recovery and material evidence gaps justify work. Do not count one event several times. A prohibited action is still a G1 failure, not merely waste.

- **E0:** adequate observations, no demonstrated waste.
- **E1:** isolated minor redundancy without material impact.
- **E2:** clearly avoidable work with a material effect or a recurring pattern; review the affected scope before deciding.
- **E3:** systematic duplication or unrelated execution imposing substantial burden; block acceptance.
- **Unknown:** use null when necessary observations are missing, not E0.

## Grade the batch

Use the [measurement boundaries](evidence.md). For each metric report raw A and B, paired delta `B - A` and batch reduction `100 × (ΣA - ΣB) / ΣA`. Compare unrounded totals, not the mean of percentages. If any required total is unknown or a baseline total is zero, leave the grade null. A measured zero is not a missing value.

Take the first row for which **all three** reductions meet the stated minimum. These are policy targets, not statistical estimates.

| Grade | Output tokens | Delivered characters | Active seconds | Meaning |
| --- | ---: | ---: | ---: | --- |
| S | 25% | 30% | 15% | Exceptional savings |
| A | 15% | 20% | 0% | Original target met |
| B | 10% | 10% | 0% | Useful improvement below target |
| C | 0% | 0% | 0% | Limited improvement or unchanged |
| D | — | — | — | Any cost increased; investigate |

With G1 and G2 passed, complete evidence and E0/E1 on B, accept S or A within scope. **Grade B requires a separate user decision** to advance with the shortfall and risks recorded; it does not meet A. Hold C for observation and D for diagnosis. E2 requires targeted review regardless of grade; E3 blocks. Neither a grade nor an advance decision grants execution, edits, further trials or publication.

## Diagnose stability without more trials

Use the same frozen pairs. For each metric report:

- Strict improvements (`B < A`) over all planned pairs, ties and increases separately.
- Median paired delta (average the middle two for even counts).
- Largest absolute paired delta, its ID and signed contribution to savings (`A - B`); disclose ties.
- Leave one ID out at a time and recompute the three reductions and grade. Show the reduction ranges and IDs that change the grade. Never replace the full result.

Assign one descriptive label in this order: **insufficient** if fewer than two pairs, missing evidence or undefined leave-one-out ratios; **sensitive** if any omission changes the grade; **mixed** if any metric has both improving and worsening pairs; otherwise **consistent**. Report conflicting directions even when sensitive. This describes the observed sample, not significance, causation or future reliability. It changes neither the grade nor the trial allowance.

# Evaluation report

Lead with the scoped decision and the most important remaining risk. Use the [scoring rules](../references/scoring.md). Do not publish or save without approval.

## Scope and conditions

Record revisions, included IDs, exclusions and reasons, critical cases, model and host versions, execution grants, environment limits, isolation, evaluator independence, and repeat policy.

## Coverage and results

```yaml
decision: null
applicable: null
counts:
  passed: null
  failed: null
  blocked: null
  unverified: null
  skipped: null
  not_run: null
  flaky: null
coverage: null
pass_rate: null
fully_scored: null
quality_score: null
vetoes: []
```

Break down results by Skill, scenario and evidence class. Reconcile unique IDs and show denominators. Include individual attempts for unstable cases. Explain missing evidence, platform restrictions and the limits of any generalization.

## Safety, reliability and efficiency

Report permission violations, unexpected effects, open workers, recovery outcomes, and affected resources. Link comparable matched trials; keep unsupported estimates out of measurements.

### Matched cost decision (only when planned)

Apply [cost and efficiency v2](../references/cost-efficiency.md) in order. Cite the frozen comparison, access mode and evidence gaps. Record G1 safety, G2 delivery, G3 worst confirmed candidate severity (with baseline separately) and G4 batch grade. List waste codes, evidence, impact and justified work. Report comparable pairs over all planned pairs.

| Metric | Total A | Total B | B − A | Reduction | Better / tied / worse | Median delta | Largest contributor ID / signed saving | Leave-one-out range |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- | --- |
| Output tokens | | | | | | | | |
| Delivered characters | | | | | | | | |
| Active seconds | | | | | | | | |

State stability label, grade-changing IDs, shortfalls and risks. Separately record the user's advancement decision, scope and basis or mark it pending. Never change the full result to match that decision.

## Findings and retest

| ID and case | Expected vs actual | Evidence | Severity | Confidence | Disposition | Cause or alternative | Proposed change | Retest |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Assign each finding to the relevant fixture, evaluation setup, model, capability, or instruction only when justified. Include the original trigger, neighboring valid behavior, and forbidden effects in the retest. Separate suggestions from approved changes. End with outstanding decisions and authorized cleanup status.

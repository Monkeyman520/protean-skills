# Completion evidence

Use a short verdict for a single claim. Otherwise replace the example with the scoped outcome and observations. Link existing artifacts instead of copying logs.

```yaml
claim: "The integrated export is ready for acceptance"
scope: wave
target: "Build C, combined client and service"
result: unverified
obligations:
  - criterion: "Return the selected rows"
    evidence: "TC0004, build C, isolated fixture"
    validity: current
    observation: "CSV contained just the two selected rows"
  - criterion: "Download from the final page"
    evidence: "Browser observation on build B before navigation changed"
    validity: stale
    next: "Observe the download from the updated page on C"
```

Include required review independence, approvals, open findings, exclusions, and any explicit waiver with authority, scope, and limits. Distinguish missing proof from an observed failure. Keep unresolved effects and the next decision visible. Do not mark the stale observation as evidence of a failure or count it as a pass.

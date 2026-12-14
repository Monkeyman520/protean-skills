# Check fault detection

For each important assertion, state a plausible wrong implementation and the signal that would expose it. If none comes to mind, strengthen the observation or remove the duplicate.

1. Obtain the expected result independently: a confirmed rule, a hand-calculated example, a trusted reference, or a stable invariant. Never compute both sides with the same operation.
2. Check that the selected case reaches the behavior, awaits completion, and distinguishes the failure. A broad exception handler, an empty loop, or a non-null assertion can hide an incorrect result.
3. For a regression, prefer running the exact case against a known failing input before the fix. When permitted, compare with an isolated known-bad version or controlled counterexample. Do not reset the user's workspace, inject faults into shared state, or launch a mutation suite by default.
4. Record the observed mismatch, version, and matched case. A missing dependency, broken harness, unrelated failure, or zero selected cases is not the intended failure. After a fix, compare the same assertion against the new result.
5. If a safe comparison is unavailable, state the limit: a passing check does not establish that it catches the original defect. Do not claim a demonstrated regression guard from inspection alone.

Example: a discount of 20% on 100 should yield 80. Expecting 80 catches an implementation that returns the discount amount (20); asserting a positive total does not.

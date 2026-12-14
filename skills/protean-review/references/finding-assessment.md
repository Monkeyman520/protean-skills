# Assess findings

1. Pin the exact target and explain the expectation using a contract, invariant, or applicable project rule. Attribute a regression only when comparison supports it. Label existing and uncertain origins separately.
2. Establish the trigger, reachable path, relevant guard, and effect. Check whether another layer already enforces the rule. Drop refuted claims. Include the smallest observation that would decide an unresolved concern.
3. Rate **severity** by consequence if true: critical, high, medium, low, or info. Rate **confidence** by evidence: confirmed, probable, or uncertain. Choose **disposition** independently: blocking, needs-verification, suggestion, or informational.
4. Reserve blocking for a confirmed violation of an applicable obligation. A serious unresolved possibility can hold a required evidence gate without being reported as a proven defect. Optional suggestions do not fail the gate.
5. Merge reports only for the same cause or violated obligation. Keep distinct triggers, locations, impact, and dissent. The number of reviewers is not proof.

Example: two callbacks appear able to overwrite the same state. Check their actual scheduling and ownership. If ordering is enforced, drop the concern. If the enforcement is unknown, request that specific observation. If an allowed ordering demonstrably loses an update, report the incorrect result with the relevant paths.

After a correction, check the current trigger and affected callers. A patch alone is only addressed, not resolved.

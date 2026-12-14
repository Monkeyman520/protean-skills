# Establish equivalence

Before editing, identify which guarantees could change and how to observe them. Match the risk: a local rename may need reference inspection, while a stateful rewrite may require comparable runtime evidence. Existing behavior is the baseline for simplification, not permission to codify a suspected bug.

1. Pin the relevant before state and existing failures. Reuse only applicable evidence. If an essential baseline cannot be established, defer risky edits and explain what is missing.
2. Compare public inputs and outputs, exceptions and their order, call timing, side effects, data format, and relevant performance or concurrency constraints. Include boundary and failure paths when they distinguish implementations.
3. Inspect the full resulting diff, including affected callers and supporting assets. For permitted focused checks use the same selection and equivalent conditions before and after. If execution is excluded, do not replace it with a renamed check or claim runtime proof.
4. Stop on a changed contract, unexplained failure, conflicting edit, or uncertain effect. Preserve evidence, identify remaining modifications, and return control. Recovery must not overwrite someone else's work.
5. Reassess the benefit and associated proof after integration. An earlier passing result cannot cover a later change to the behavior it observed.

Example: replacing nested conditions with an early return can bypass cleanup or change which error is reported first. Compare both the rejected path and resource release, not only the successful result.

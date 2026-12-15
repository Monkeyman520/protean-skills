# Reason from current facts

## Reconstruct the task, not the old design

Trace one representative input through the system to its observable result. Include failure behavior, side effects and callers. Identify what is required by the contract versus merely done today.

Challenge the costly parts:

- Can a step, data copy, abstraction or dependency disappear? Who would notice?
- Can a different representation or access pattern remove repeated work rather than accelerate it?
- If the internal design were disposable, what is the smallest system that still meets every external promise?
- Is the bottleneck caused by solving a broader problem than the user has?
- Where would cost, risk or complexity move? Check cold starts, writes, invalidation and uncommon inputs.

Consider a local change, a structural replacement and a fresh design when each offers a distinct mechanism. Keep the simplest one that plausibly reaches the goal.

## Try to disprove the wish

For each serious candidate, name a prediction, counterexample, missing fact and smallest decisive test. Do not run it on advice alone.

- **100x faster at fixed size:** if an unchanged serial step takes 5% of elapsed time, eliminating everything else gives at most 20x under that model. To go further, change that step or disprove the measurement. Check the size limit independently.
- **Two thirds less code:** locate duplicated rules and unnecessary layers. Count the entire agreed scope with the same formatting. Preserve error handling, public behavior and tests; moving code outside the count is not a reduction.

## Reintroduce history last

Compare the independent shortlist with permitted historical evidence. For each relevant objection ask: what failed, under what conditions, and can those conditions recur now? Keep valid constraints, retest uncertain ones only with permission, and discard obsolete premises with reasons.

# Fair experiments

## Decide what counts before changing code

Choose a primary objective and hard limits. For competing objectives, use an agreed priority or show the trade-off without picking a winner. Never silently exchange correctness for speed.

| Objective | Comparison to fix up front |
| --- | --- |
| Latency or throughput | Same operation, inputs, concurrency, hardware, build settings and cache state. Follow [performance observations](../../protean-test-run/references/performance.md). |
| Memory, cost or tokens | Compare the same completed work and output quality. Include retries, peak usage, setup and costs moved elsewhere. |
| Code size | Fix paths, formatter, exclusions and counting method. Count moved code and added helpers. No minification, hiding logic in dependencies or dropping tests. |
| Architecture or maintenance | Choose an observable task, such as changing one policy. Compare touched boundaries, dependencies and regression risk. Do not invent a quality score. |
| Reliability | Use the same failure scenarios, exposure and recovery criteria. Report failures as well as successes. |

A speedup of 100x means baseline time divided by candidate time is at least 100 for the same work. A reduction by two thirds leaves at most one third. State how rounding and noise affect borderline results.

## Control the trial

- Capture the actual starting content, including staged, unstaged and untracked work. Prefer an authorized isolated trial. Otherwise require a reversible owned change and an exact pre-trial snapshot. Never reset the whole workspace.
- Separate warm-up from samples. Preselect repetitions and aggregation. Interleave runs when conditions drift. Reject unequal outputs, changed workloads or unstable baselines. Recheck an apparent winner on fresh samples.
- Track each round in context: hypothesis, version, change, observations, variance, checks, decision and remaining budget. A repeat measurement consumes budget; it is not a new idea.
- Count a tie, regression or rejected candidate as no improvement. Reset that streak only for a meaningful valid gain. Stop if uncertainty prevents a fair comparison.
- Before restoring, compare current content to the trial's last known state. Preserve unrelated edits and the last verified best. On overlap, pause rather than overwrite. Check the final state against the permitted endpoint.

# Performance observations

Define the operation, workload, metric, units, comparison rule, and agreed threshold before measuring. Without a threshold, report measurements or relative changes, not an invented pass.

- Prefer an existing benchmark or approved measurement tool. Confirm time, sample count, concurrency, resource ceilings, and stop conditions. Do not generate unapproved load on shared or production services.
- Compare equivalent builds, inputs, machine conditions, and cache state. Separate warm-up from measured samples; distinguish cold and warm behavior. Verify correctness of outputs before interpreting timing.
- Retain sample counts, representative distribution and variability, and failed or interrupted samples. Do not choose only the fastest run or infer a tail percentile from too few observations.
- For lower-is-better metrics with a positive baseline, report the relative change as (candidate - baseline) / baseline. Include absolute values and units. For example, 100 ms to 120 ms is 20% slower.
- Distinguish planned sampling from failure reruns. If the baseline is missing, the environment drifted, or noise obscures the effect, explain the limitation instead of claiming a regression or improvement.

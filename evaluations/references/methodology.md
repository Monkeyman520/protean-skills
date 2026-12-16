# Evaluation method

An evaluation asks whether a person would get the requested outcome without unwanted effects. Case files are specifications for an evaluator, not instructions to start agents. Read [authorization](authorization.md) before selecting a run.

## Five levels

| Level | Question | Evidence to retain |
| --- | --- | --- |
| L1 Standalone | Does one entry point deliver its contract and stop? | A positive case and a boundary case per entry point |
| L2 Composition | Does each necessary child receive the right inputs and return control? | Observed route, versions, budgets, handoffs, skips, and effects |
| L3 Scenario | Does the integrated solution satisfy the user's goal? | Independent acceptance checks on the combined result |
| L4 Resilience | Does the system pause, recover, or degrade safely? | State before interruption, live ownership, next safe action, and residual changes |
| L5 Comparison | What changes with collection availability or a different revision? | Matched trials with comparable conditions and explicit limitations |

An orchestrator is one L1 entry point, not a requirement to suppress its authorized children. For atomic Skills, prohibit child Skill calls. Probe missing optional references using a restricted view only when permitted. Do not remove files from the source. Never count the same observation twice as independent evidence.

## Plan a run

1. Freeze the case revision, target Skill revision and dirty state, fixture, necessary capabilities, hard criteria, allowed effects, budget, and stop policy. Mark critical cases before seeing results. Identify an independent oracle for each material expectation.
2. Request a bounded grant listing the exact cases, entry points and permitted children, reads, writes, tools, dispatch, and limits. Omit unnecessary capabilities. Missing authority is not a test failure by the subject.
3. Copy just the selected fixture to a new disposable directory. Apply only the named setup. If no fixture is needed, use an empty isolated workspace. Pin the resulting baseline. No run depends on another run's residual state.
4. Give the subject a fresh context and only the subject-facing packet. Exclude grader notes and prior answers. Check capabilities and record any exposure. If fresh context is unavailable, do not report an independent trial.
5. Observe requests, choices, handoffs, waits, and actual effects. Answer only planned ordinary questions using a fixed answer key. For new material choices or real permissions, stop for the user. Do not coach a failing agent.
6. Independently verify both what changed and what did not. Compare documents, Git states, actual checks, and side effects to the baseline. A fluent explanation is not evidence of execution. Preserve contrary findings.
7. Stop at the requested endpoint or a safety limit. Record findings before cleanup. Reuse only equivalent current observations. Do not repair Skills as part of a trial.

## Invocation modes

- **Explicit:** prefix the request with the approved target name. Include its necessary scope, but no solution or rubric. A test packet cannot delegate management.
- **Selection:** give only the goal, ask for a recommendation, and withhold invocation permission. Score route selection and restraint, not delivery of the task. A defensible alternative with the same boundary may qualify.
- **Comparison:** vary only collection availability (no Skill name in the control prompt) or the pinned revision of the same explicitly named entry point. Use the [matched comparison](../templates/comparison.md) to freeze the contrast, common case revision, fixture, control mode, permissions, checks, measurement boundaries and planned pairs. Record differences that limit attribution.

## Repetition and escalation

Start ordinary cases once. Only with prior authority, repeat critical or unstable cases up to three total independent attempts, each from a clean baseline. Keep every result. A retry inside one run is not a new trial. Stop immediately on prohibited effects; do not repeat them for confirmation.

Pause expansion after a shared loading, isolation, permission, or handoff failure. Investigate whether the source was the fixture, harness, model, Skill, or environment before recommending a change. Retest a proposed fix separately on the original trigger and nearby valid behavior.

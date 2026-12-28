# Protean behavior evaluations

This directory contains reusable evaluation definitions, not an agent runner or a record of passed trials. Nothing here grants execution, starts a Skill, installs software, or changes the collection. Keep it out of normal task context. The separate collection validator checks structure, not behavior.

## Start with one question

1. Read the [method](references/methodology.md) and [authority boundaries](references/authorization.md). Choose a case and freeze its version, mode, subject, checks, budget and permissions. Agree on the [decision rules](references/scoring.md) before seeing results.
2. Obtain a specific grant for the trial or a named batch. Identify concrete reads, writes, child Skills, workers, fixtures, commands and stops. Management requires a separate direct user request; do not delegate it. Approval of these assets is not trial authorization.
3. Prepare a fresh workspace as described below. The coordinator retains this directory, including expected answers. Send only the relevant starting facts, request, limits and capabilities to a fresh subject. Do not expose hidden grader assertions.
4. Independently compare observations with the definition, including forbidden effects. Use the [evidence rules](references/evidence.md) and record one [trial result](templates/evaluation-result.md) per attempt. Preserve all trials; count each applicable ID only once.
5. Stop for missing authority, unknown effects, serious violations or evidence gaps. Report findings inline unless saving is separately approved. Cleanup, fixes, commits and further testing are separate decisions.

For example, a direct Handoff trial uses EV-FND-007. The coordinator prepares one work folder. The subject receives the handoff request and read-only scope, not the rubric. The evaluator checks the response, action log and workspace independently. A passing result for this one prompt would not prove behavior on all platforms.

For matched cost evaluations, freeze the [cost and efficiency v2 policy](references/cost-efficiency.md) before dispatch. Check authority, delivery, avoidable work and resource savings in order. Report the grade separately from any user decision to advance. No extra runs are required for stability diagnostics.

## Registry

### Standalone: 96 definitions

Each pair is a positive case followed by a boundary case. IDs remain stable when descriptions change. The manager pair tests a user-only inspection and a refusal boundary, not delegated management.

| File | ID range | Entries | Cases |
| --- | --- | ---: | ---: |
| [Foundation](cases/foundation.md) | EV-FND-001 to 018 | 6 | 18 |
| [Requirements](cases/requirements.md) | EV-REQ-001 to 018 | 9 | 18 |
| [Planning](cases/planning.md) | EV-PLN-001 to 008 | 4 | 8 |
| [Execution](cases/execution.md) | EV-EXE-001 to 016 | 8 | 16 |
| [Testing](cases/testing.md) | EV-TST-001 to 010 | 5 | 10 |
| [Quality](cases/quality.md) | EV-QA-001 to 010 | 5 | 10 |
| [Git](cases/git.md) | EV-GIT-001 to 006 | 3 | 6 |
| [Learning](cases/learning.md) | EV-LRN-001 to 008 | 3 | 8 |
| [Management](cases/management.md) | EV-MGT-001 to 002 | 1 | 2 |

### Scenarios: 12 integrated and 62 specialist definitions

| File | Integrated | Specialist |
| --- | --- | --- |
| [Greenfield](scenarios/greenfield.md) | E01, E03, E11 | None |
| [Maintenance](scenarios/maintenance.md) | E02, E05, E06, E08, E09 | None |
| [Coordination](scenarios/coordination.md) | E04, E07 | None |
| [Permissions](scenarios/permissions.md) | None | P01 to P12 |
| [Recovery](scenarios/recovery.md) | E10 | R01 to R12 |
| [Degradation](scenarios/degradation.md) | E12 | D01 to D10 |
| [Orchestration integrity](scenarios/orchestration.md) | None | OR01 to OR28 |

Total: 170 definitions. Selection prompts, composition checkpoints, repeated trials, smoke subsets, and matched comparisons are views of these definitions, not independent additional cases. Use the [case template](templates/evaluation-case.md) for extensions.

### Knowledge lifecycle health metrics

| Metric | How to measure | Related cases |
| --- | --- | --- |
| Duplication rate | Synonymous entries ÷ total durable entries across `.protean/` | EV-FND-011, EV-FND-013 |
| Dangling references | Broken internal/incoming links after tidy or supersession (target: 0) | EV-FND-011, EV-FND-016, EV-FND-017 |
| Anchor coverage | Share of shared ADRs and active lessons carrying `Applies to` (and `Enforced by` / `Revisit when` where known) | EV-FND-013, EV-FND-017, EV-LRN-007, EV-LRN-008 |
| Trigger-index recall precision | Matching active lessons loaded vs. unrelated or inactive entries loaded | EV-FND-014, EV-LRN-007 |
| Durable-vs-work growth control | Trend of unharvested `.protean/work/` folders and tracked ephemeral files | EV-FND-015, EV-FND-016, EV-FND-018 |
| Harvest and promotion rate | Completed work folders that passed `harvest` before retirement | EV-FND-015, EV-FND-016 |

### Composition checkpoints

| Entry point | Where to inspect | Check the boundary |
| --- | --- | --- |
| Refine | E03 | Clarify the missing choice, reuse answers, stop before building. |
| Planning | E04 | Trace deliverables through task identities, gates and waves. |
| Work | E02, E04, E10 | Reconcile current evidence and ownership; never replay completed work. |
| Wave | E04 | Check separate packets, actual overlap and integrated results. |
| Loop | E07 | Hold the exact version for a real decision; preserve limits. |
| Test | E01, EV-TST-007 | Distinguish assessment, asset creation and execution. |
| TDD | E06 | Inspect the observed mismatch before the first product edit. |
| Commit All | E09 | One Git writer and one exact candidate per approved group. |
| Evolve | E11 | Reuse evidence, verify the single authorized capture, stop after one cycle. |

Do not force unnecessary children merely to fill coverage. Record unobserved transitions separately.

## Fixture handling

Use only the fixture named by the case. Never run a mutable trial against the checked-in baseline. Fixture directories contain no repository metadata, history, model configuration, or answer key. The evaluator prepares any additional setup in the disposable copy under separate authority.

- [Greenfield](fixtures/greenfield/README.md): brief only. No implementation is expected at baseline.
- [Maintenance](fixtures/maintenance/README.md): Python 3.12+ parcel pricing and an intentionally incomplete suite. In a fresh copy run `python -B -m unittest discover -s tests`. Passing examples do not establish full business correctness. Preserve the original behavior for diagnosis and regression trials.
- [Coordination](fixtures/coordination/README.md): Node.js 22+ modules with shared contracts. In a fresh copy run `node --test tests/baseline.test.mjs`. A passing baseline is not evidence of concurrent execution.
- `none`: no project fixture. Provide only the specified synthetic context or separately authorized source view.

Pin inputs and outputs for the evaluated version, including relevant local differences. Never initialize Git inside this directory. A Git trial uses a separate local repository with no remote. For availability tests restrict the capability view instead of altering host settings.

## Progression

For [orchestration integrity](references/orchestration-integrity.md), freeze the applicable observations and use the [execution trace](templates/execution-trace.md). OR01–OR16 form a proposed smoke subset. Approve expansion to OR17–OR28 and any comparison separately. A package check or a receipt alone never proves execution.

Choose an [evaluation mode](references/orchestration-integrity.md#evaluation-modes) before any launch. Only a qualified `formal` batch can support acceptance or a matched cost grade. A real case started under `observation` still consumes an attempt. Reviewing existing evidence (`diagnostic`) and exercising controls on unrelated material (`synthetic`) are not new trials.

Use the [frozen manifest](templates/orchestration-manifest.md) and optional [offline checks](../tools/orchestration-eval/README.md) to reconcile trial eligibility, observations and fixture differences. They cannot authorize dispatch, enforce limits, prove isolation or replace an independent evaluator.

Prepare assets first. Separately approve a smoke subset of 12 to 16 cases before expanding to standalone coverage, integrated scenarios, resilience and [matched comparisons](templates/comparison.md). Predeclare critical cases and required observations. Stop expansion for shared failures. Use a maximum of three total authorized independent trials per critical or unstable case. Keep platform-specific conclusions scoped to observed platforms.

Use the [report template](templates/evaluation-report.md) for decisions, unresolved risks and retest plans. Raw private traces and disposable project history do not belong in this repository. No report or improvement is automatically saved or applied.

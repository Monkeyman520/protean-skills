# Wish-driven programming: rollout status

All **43 business Skills** now use the [wish-driven design](../skills/_shared/references/wish-driven.md). Of these, **18** passed formal acceptance, **9** advanced by explicit user decision, and **16** await behavioral evaluation. The standalone `skill-manager` is outside these counts.

## Stage ledger

Names omit the `protean-` prefix. Each revision identifies the last business change for that stage, not a new evaluation of every Skill in the repository. The pilot counts once across its iterations.

| Stage | Skills | Revision | Evaluation basis | Decision |
| --- | --- | --- | --- | --- |
| Pilot (2-5.4) | research, ideate, implement, review, work, learn, evolve | `d42fa57` | T4-COST-v2 | Formally accepted |
| 6.1 Requirements | clarify, grill, questionnaire, feedback, decide, spec | `bbfd648` | T5-REQ-v1 | Formally accepted |
| 6.2 Project knowledge | init, context, record, resume, tidy | `6558c94` | T8-FND-v1 | Formally accepted |
| 6.3 Planning | plan, slice, schedule, planning | `f2028d4` | T11-PLN-v1 | Manual advancement |
| 6.4 Testing | test-plan, test-write, test-run, test, tdd | `7268103` | T12-TST-v1 and T13-TST-v1, separately | Manual advancement |
| 6.5 Quality | debug, check, verify, simplify | `bf6ff54` | Static checks only | Pending |
| 6.6 Local Git | stage, commit, commit-all | `6d59259` | Static checks only | Pending |
| 6.8 Continuity | handoff, reflect | `e499b02` | Static checks only | Pending |
| 6.7 Execution | refine, optimize-loop, wave, loop, alchemy, wish, genesis | `4fe3ff8` | Static checks only | Pending |

Stage 6.8 precedes 6.7 in Git because an explicitly requested Loop step can use Reflect. The last four stages have separate commits after `7268103`. Their static checks cover structure, not behavior or runtime savings.

## Evidence and exceptions

- **Pilot, 6.1 and 6.2:** T4, T5 and T8 met the criteria in effect for those batches. T8 verified project provenance independently. It did not resolve the project-label discrepancy in T7.
- **6.3:** T11 remains `cost_gate_failed`. All eight candidate cases passed, but output tokens fell 11.26%, below the original 15% threshold. The user approved advancement without rescoring. T11 used approved read auditing, not preventive enforcement. The T9 case-level access question remains open. EV-PLN-001 through 008 have used all three attempts.
- **6.4:** T12 evaluated `f6d929e`; T13 evaluated `7268103`. Both candidates passed 10/10. A baseline communication failure in T12 and a baseline turn overrun in T13 left each batch with 9/10 comparable pairs. Both remain `evidence_insufficient`: G4 grade `null`, stability `insufficient`. Improvements in each comparable subset supported the user's decision, not a formal cost grade. The batches cannot be combined. EV-TST-001 through 010 have one of three attempts left, reserved.

The [cost evaluation rules](../evaluations/references/cost-efficiency.md) introduced at `f2dc6d8` separate measurement from advancement. They do not change earlier verdicts. This ledger records decisions without replacing the original reports.

## Before evaluating pending stages

- Obtain separate batch approval. Freeze each stage's baseline, candidate and shared dependencies so unrelated changes do not affect the comparison.
- Address missing direct cases for Genesis, Alchemy and Wish before claiming full execution coverage. Include plan-only behavior, trial cleanup and independent proposal boundaries.
- Confirm recipient routing, enforceable limits and termination evidence. Distinguish read auditing from prevention, and alerts from enforced stops. Preserve required write and execution controls.

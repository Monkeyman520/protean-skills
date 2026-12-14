# Interpret a development cycle

Keep one example, one stable assertion, and versioned evidence through the cycle. The expected RED mismatch is internal to this procedure. The parent receives the overall result, not a repair request for every RED.

| Observation | Decision |
| --- | --- |
| The intended case ran and exposed the exact missing behavior | Record the case, expected and actual values, and pre-change version. Proceed within implementation authority. |
| No matching case, failed setup, compilation error, or unrelated exception | Not RED. Resolve only a known, permitted test setup issue and repeat RED within budget, or return the blocker. |
| The first run passed | Check that the assertion can detect a wrong result. If the requirement is already met, report it without changing production. Do not claim test-first proof. |
| The requirement or assertion was wrong | Stop for clarification. If corrected with approval, establish a fresh RED before implementing. |
| The new case passes but another required check fails | Compare with a reliable baseline. Preserve both outcomes. Do not silently accept a regression or fix unrelated code. |
| A retry passes without an explained change | Retain all attempts. Investigate instability before claiming GREEN. |

## Example

A confirmed rule says that a redeemed voucher cannot be used again. Redeem a test voucher once, try again, and check both the rejection and the unchanged balance. If the second use succeeds, preserve that observation. Implement only the missing single-use behavior. Run the same case and the first-use case. Only then consider simplifying the change, and rerun both after any edit.

## Interrupted work

Before continuing, check authority, outstanding operations, current edits, case identity, and remaining limits. If implementation has already started, do not repeat it or recreate RED by undoing user changes. Reuse a recorded RED only when the original behavior, assertion, and versions are traceable. Otherwise report the missing proof and ask before switching to a different workflow.

# Test patterns

Match the local framework and test layout first. Without a framework, consider a standard-library assertion, a small existing harness, or precise manual steps. Ask before introducing dependencies.

## Pick a boundary

- Pure rule: table of representative examples with explicit expected values. Include the relevant boundary and one value on either side.
- Stateful workflow: begin from a known state, perform a public action, and check the outcome and durable state. Exercise invalid transitions or recovery where they matter.
- Integration: use an isolated real dependency when it is the behavior being tested. Check a consumer-visible effect, not just the response status.
- Interface: act through stable user-facing controls and check the visible result. For a manual case provide prerequisites, actions, expected observations, and cleanup. Leave the actual result blank.
- Characterization: label the observed baseline and its version. Do not preserve a suspected defect as a requirement.

## Control only what matters

Prefer a fast, reliable real dependency. Use a stub for a fixed response, a fake for a working substitute, and a mock only for an interaction that is itself contractual. Do not mock the behavior under test. Use synthetic fixtures and unique namespaces, a controlled clock or seed, and condition-based waits. Avoid real secrets, sleep-based timing, global resets, and dependencies on order.

Example: for single-use codes, redeem once and confirm a session exists. Redeem the same code again and verify rejection and no second session. Counting calls to a private validator cannot establish either outcome.

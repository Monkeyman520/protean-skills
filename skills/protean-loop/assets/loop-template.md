# Task loop example

Use only after the user approves the concrete actions, checks, and edit boundaries. Replace the example policy with the selected one. Keep actual attempts in progress, not here.

```yaml
name: checked-change
scope: task
entry: build
max_steps: 12
required_approvals: [accept]
steps:
  - id: build
    action: implement
    on_success: test
  - id: test
    action: test
    on_success: accept
    on_failure: diagnose
  - id: diagnose
    action: debug
    on_success: fix
  - id: fix
    action: repair
    max_attempts: 2
    on_success: test
  - id: accept
    action: human
    params:
      question: Accept the tested change at this version?
    on_success: verify
  - id: verify
    action: verify
    requires_approval: [accept]
```

After a successful test, wait for the user before final verification. A failed test may lead to at most two authorized repairs. A missing prerequisite or unknown side effect stops the branch instead. Final verification must evaluate the approved version.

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
    on_success: review
    on_failure: diagnose
  - id: diagnose
    action: debug
    on_success: fix
  - id: fix
    action: repair
    max_attempts: 2
    on_success: test
  - id: review
    action: review
    on_success: check
  - id: check
    action: check
    on_success: accept
  - id: accept
    action: human
    params:
      question: Accept the tested change at this version?
    on_success: verify
  - id: verify
    action: verify
    requires_approval: [accept]
```

Assign a separate writer and distinct fresh read-only risk and intent reviewers. After both checks pass on the tested version, wait for the user before non-writing verification. Use a separate verifier for high risk. A failed test may lead to at most two authorized repairs. A missing prerequisite or unknown side effect stops the branch.

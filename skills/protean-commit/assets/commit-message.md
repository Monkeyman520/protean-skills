# Message examples

For a single outcome with an obvious reason, the subject is enough:

```text
feat(export): support CSV downloads
```

When the prior failure or design choice matters:

```text
fix(cart): preserve the item count when a request is retried

Reuse the existing line identity so retrying a timed-out request
does not add the same item twice.
```

Only when a breaking change and its migration are confirmed:

```text
feat(export)!: return a download reference for large reports

BREAKING CHANGE: Clients must read the download URL instead of
expecting report bytes in the response.
```

Adapt to the repository. Do not copy example claims into an unrelated message.

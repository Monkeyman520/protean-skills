# API observations

Start from a documented contract or an agreed example. Select an existing integration test, project client, or approved HTTP tool. Confirm the environment, account, data scope, and effect of each operation. A local stub can establish client behavior, not a live service result.

1. Use known synthetic inputs and a dedicated test namespace. Check whether setup, redirects, automatic retries, or the request itself could trigger external effects.
2. Compare the status, relevant headers, response shape, and contractual values or errors. A successful status alone is insufficient. When required, confirm the resulting state through a separate authorized read.
3. For a rejected operation, check the expected error and absence of unintended changes where observable. Do not replay mutations after a timeout; reconcile the original effect first.
4. Report the environment, method, route pattern, case, observations, and cleanup. Omit tokens, cookies, identifying payloads, and sensitive query parameters. Mark unobservable effects as unverified.

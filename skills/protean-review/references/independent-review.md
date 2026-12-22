# Independent review

Choose the least costly strategy meeting the requested assurance. Context, model, and concurrency are different properties; state what actually happened.

- **Self:** inspect in the current context only where permitted. A second reading or role change never satisfies an independent gate.
- **Independent:** compare the actual result with the baseline or exact diff, original request, constraints, relevant standards and test observations. Report inaccessible evidence; the author's summary is not a substitute.
- **Parallel:** split independent lenses or areas across fresh reviewers, then check interactions separately. Parallel execution is not itself cross-model review.
- **Cross-model:** use distinct approved models only with authority for the specific code, data, and providers. Minimize disclosed material. Never assume another model or human decision is available.
- **Auto:** for a core delivery gate, require a fresh read-only reviewer distinct from the writer and intent checker. For other bounded assessments self-review can suffice unless impact, uncertainty or an explicit gate requires stronger isolation. Never widen permissions.

Only the authorized owner can dispatch. Inside a worker, return the need for independent review to the parent. Never spawn nested workers. Before starting, check dependencies, conflicting writes, shared tools and resources, privacy, and remaining budget. Prefer native subagents, then equivalent independent workers. Disclose sequential fallback when allowed; stop if required concurrency, model diversity, or isolation cannot be met. A human gate requires a human.

Give each reviewer a read-only assignment, exclusions, time or effort limit, and output contract: snapshot, inspected scope, evidence, contrary evidence, gaps, and proposed findings. No fixes, shared record writes, delegation, or publication.

Reconcile all handles, including timeouts, before redispatch. Check actual findings against the common version; do not vote. Resolve disputes using the relevant source and observation or return the exact unresolved question. Partial coverage remains partial.

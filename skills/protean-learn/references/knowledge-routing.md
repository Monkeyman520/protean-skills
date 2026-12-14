# Choose one authoritative destination

Identify the target project's root, not the installation directory. Work in the existing project layout. If the project has no lesson store and the user explicitly requests capture, create only the necessary parent and `.protean/lessons.md` for meaningful content. Reject paths outside the project, symlink or junction escapes, ambiguous destinations, and case collisions.

| Material | Owner or destination |
| --- | --- |
| One-session preference or temporary workaround | Current context only |
| Work-specific outcome or failed check | Relevant work evidence, normally `verification.md` |
| Pending task or handoff | Existing progress or transfer record |
| Confirmed reusable project guidance | Project lesson store |
| Terms, principles, architecture decisions | Glossary, constitution, or decision record |
| Discovery problem | Existing project navigation or documentation |
| Mechanically enforceable behavior | Relevant test, lint rule, or validator |
| General change to an agent procedure | Improvement proposal, not a project lesson by default |

Only the project lesson store is writable here. Recommend other destinations without editing them. See [knowledge conventions](../../_shared/references/knowledge.md) if available.

For an existing topic layout, follow the relevant entry from `lessons.md` or the project's own index. Maintain one authoritative body. Update only explicitly authorized lesson files and necessary approved pointers. Do not duplicate a topic in the index, automatically split a large file, or migrate the store. If the right topic or scope is uncertain, return a draft and ask.

# Optional agent registration

For `none`, skip registration. For `minimal`, offer this entire block at the project root in `AGENTS.md`:

```markdown
<!-- PROTEAN:START -->
Project knowledge: consult `.protean/context.md` when relevant.
<!-- PROTEAN:END -->
```

Match the document language on the middle line only. Keep the markers literal. The pointer neither requires reading every file nor grants permission to run Skills.

For `custom`, agree on the project-local target, pointer, and placement. Check that its format supports the markers. Do not edit every discovered agent file or assume the host reads one just because it exists.

## Decide before writing

| Observed state | Proposed action |
| --- | --- |
| Target missing | Offer creation separately. Without consent, leave it absent. |
| Equivalent unmarked pointer | Reuse it unchanged. Do not claim ownership. |
| No pointer or markers | Preview an append, including a separating newline if needed. |
| One matching block | No change. |
| One customized block | Show current and proposed text. Keep by default; merge or replace only with approval. |
| Multiple complete blocks | Propose consolidation; preserve all intervening text. |
| Missing, reversed, nested, or ambiguous markers | Stop. Show the affected region and request explicit repair boundaries. Never guess or append around it. |

Treat examples in code fences as examples, not managed markers. For removal, require an explicit request and show the exact complete block to remove. Never delete the host file or unmarked content.

## Apply and verify

Recheck the target against the preview. If its contents changed or it resolves outside the project, stop. Preserve encoding, line endings, and all bytes outside the approved edits. If preservation is uncertain, show the proposed patch without applying it.

After a change, verify exactly one approved block remains (zero after removal), the destination exists for a new pointer, and unrelated content is unchanged. Report any failure without retrying a broader edit.

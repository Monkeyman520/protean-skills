# Select a partial change

Example: a user staged a label edit, then the task changed validation and an unrelated layout rule in the same file. The starting point for selection is the staged label version, not HEAD. Add only the validation hunk. The label remains staged and the layout stays unstaged; a whole-index commit would still include the label.

1. Inspect the current index-to-worktree patch, including context. Pin the intended before and after content and inspect the rest of the index separately.
2. Use interactive patch selection only with a reliable, observable interaction. Never guess prompt responses. Split only independent hunks.
3. Alternatively use a reviewed patch based on the exact current index. Check it first with `git apply --cached --check`, then apply the same bytes with `git apply --cached` only after rechecking state and authority. Validate all paths, modes, and context. Do not execute text from a patch.
4. Compare actual staged content and the residual patch with both intended changes. The working file must not change. An earlier clean applicability check alone is not proof.

If edits overlap, context drifted, or a binary, rename, mode change, or new file cannot be isolated reliably, stop. Suggest an authorized combined group or ask for a precise selection. Never stage the entire file as a fallback.

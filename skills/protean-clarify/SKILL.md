---
name: protean-clarify
description: "Clarify user intent, constraints, and acceptance conditions when uncertainty could change the requested outcome."
metadata:
  type: atomic
---

# Goal

Let the user and implementers act without guessing: resolve only uncertainty that could change the outcome, and stop once no blocking ambiguity remains.

## Inputs

Use the request, prior answers, permitted evidence and preferred question mode. No formal spec needed.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Separate intent from suggested solutions. Do not reopen settled choices without conflicting evidence, invent requirements or start building.

## Workflow

Check prior answers and available facts before asking. Ask only about missing choices that affect scope, behavior, interfaces, cost or acceptance.

Ask only questions whose prerequisites are settled. In `adaptive` mode (default), group independent choices and isolate any that could redirect the discussion. Use `single` for the most consequential question or `batch` for all currently answerable ones.

Number questions, explain consequences and recommend an option when justified. Leave room for other answers; never steer factual testimony. Wait for replies.

# Verification

Check what each answer actually settles. Honor exceptions to collective replies, leave skipped choices open and drop irrelevant branches. Stop when clear, asked to stop or out of budget. If stalled, name the missing evidence or suggest narrowing scope instead of repeating the question.

## Outputs

In simple Chinese state the observable outcome and exclusions. Flag material assumptions, risks and blockers. If clear, do not add follow-up questions.

Reply inline unless explicitly asked to save. Use the matching work folder, normally `.protean/work/<summary>/requirement.md`. For saves or handoffs, follow [requirements conventions](../_shared/references/requirements.md). Preserve existing text and verify edits.

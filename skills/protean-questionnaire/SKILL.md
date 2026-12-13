---
name: protean-questionnaire
description: "Draft questions for a customer, stakeholder, or specialist who holds information the current user cannot supply."
metadata:
  type: atomic
---

# Prepare an asynchronous questionnaire

## Inputs

Recipient role, what the sender needs to learn or decide, available context, and optional format or time limit. If unclear, ask the sender about the audience and purpose together, not for the missing answers.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Produce a standalone questionnaire for a third party. Do not send it, invent responses, assume agreement, or include private project details that the recipient is not authorized to see.

## Workflow

1. Map each information gap to the person able to answer it. Separate distinct audiences when combining them would expose information or confuse ownership.
2. State why the answers matter and how to reply. Use familiar language. Ask about recent behavior and concrete examples before preferences or proposed solutions.
3. Ask one thing per numbered question. Group related questions, mark required versus optional, and add skip instructions for conditional branches.
4. Provide neutral response choices where helpful, including other, unknown, or not applicable. Allow free text and safely redacted evidence. Do not reveal a preferred answer that might bias feedback.
5. Remove duplicates, questions answerable from existing sources, and questions unrelated to the decision. Check that the recipient can respond without reading this chat.

## Outputs

Explain the purpose and any remaining gaps to the sender in simple Chinese. Supply the copy-ready questionnaire in the requested recipient language with a clear response format.

Reply in chat unless explicitly asked to save. Confirm a project-local destination if none is clear. Preserve existing text, use the project language or else the conversation language, and verify any saved changes.

## Supporting Files

- For evidence and handoffs, see [requirements conventions](../_shared/references/requirements.md) if available.

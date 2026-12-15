---
name: protean-questionnaire
description: "Draft questions for a customer, stakeholder, or specialist who holds information the current user cannot supply."
metadata:
  type: atomic
---

# Goal

Give the sender a neutral questionnaire that recipients can answer without this chat.

## Inputs

Identify recipients, decision, known facts, language, format, question count and time limit. If unclear, ask the sender about audience and purpose together, not for answers only recipients know.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Draft only. Never send, invent responses or assume agreement. Use only context each audience may see. Separate audiences when ownership or privacy requires it.

## Workflow

Target each question to someone who knows the missing fact. Prefer recent behavior and concrete examples before preferences. Explain purpose and reply format in familiar language.

Group related items. Ask one thing per numbered question, mark required or optional and show when to skip. Offer neutral choices where useful, including other, unknown or not applicable. Allow free text and redacted examples.

# Verification

Keep only questions whose answers could affect the decision. Remove duplicates, known answers, leading wording and private clues. Respect the requested count and time without padding; flag incompatible limits. Check the recipient can reply independently.

## Outputs

Give the sender a brief purpose and any gaps in simple Chinese. Provide the copy-ready questionnaire separately in the requested recipient language. Keep internal notes out of the draft.

Reply inline unless explicitly asked to save. Confirm an unclear project-local destination. For saves or handoffs follow [requirements conventions](../_shared/references/requirements.md), preserve existing text and verify edits.

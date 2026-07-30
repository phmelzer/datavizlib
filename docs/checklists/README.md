# Checklists

## What a Checklist Is

> A checklist turns relevant knowledge into a concise set of conditions to
> verify or actions to complete for one decision or review at a specific
> workflow moment.

## Role in `datavizlib`

Within `datavizlib`, checklists are user-facing workflow aids. They help users
apply visualization and storytelling knowledge while planning, creating, and
reviewing data communication.

Checklists do not prescribe library behavior or directly guide source-code
development.

## Creating Checklists

Create a checklist when recurring work is prone to omissions or when relevant
knowledge must be applied consistently at one workflow moment. Include only
critical checks that are easy to forget.

Write each item as one concise condition or required action. Order items to
follow the work when useful. Keep explanations in supporting guidance and link
to it only when a check needs clarification.

## Checklist Structure

Each file contains:

- **Title:** Name the decision or review.
- **Use when:** Describe when the checklist should be used and the decision or
  review it supports.
- **Checklist:** List concise conditions to verify or actions to complete.

Check an item only when its condition is satisfied or its required action is
complete. A checklist is complete when all applicable items are checked. Leave
unresolved items unchecked.

Use the [checklist template](../_templates/checklist.md) for new files.

## Naming

Name each checklist after the decision or review it supports.

- Use a concise, action-oriented title.
- Use lowercase kebab-case for the filename.
- Keep the title and filename aligned.

Examples include `clarifying-communication-context.md`.
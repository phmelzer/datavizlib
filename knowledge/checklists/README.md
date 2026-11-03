# Checklists

## What a Checklist Is

> A checklist is a workflow-specific evaluation tool that defines the
> observable conditions required for work to proceed to its next step.

Create a checklist when a transition or decision benefits from consistent
verification across several independent concerns. A checklist can bring
together required context, evidence, decisions, artifact conditions, and the
results of applicable techniques at one defined workflow checkpoint.

See [Routing Knowledge](../README.md#routing-knowledge) when selecting a
knowledge type.

## Role in `datavizlib`

Within `datavizlib`, checklists are user-facing workflow aids. They help users
and agents apply visualization and storytelling knowledge while planning,
creating, and reviewing data communication.

Checklists do not prescribe library behavior or directly guide source-code
development.

## Checklist Structure

Each file contains:

- **Title:** Name the decision or review.
- **Use when:** Identify the work's current state, the next workflow step, and
  the readiness decision the checklist supports.
- **Checklist:** List concise conditions to verify or actions to complete.
- **Sources:** Identify where the knowledge came from. This section is required.

Add a **Ready when** section only when completing the checklist depends on a
meaningful decision criterion beyond checking all applicable items. Omit it when
checking all applicable items is sufficient.

Include the checks needed to complete the decision or review. Write each item
as one concise, observable condition or required action so it can be checked
quickly and unambiguously. Order items to follow the work when useful. Keep
explanations in supporting guidance and link to it only when a check needs
clarification.

Check an item only when its condition is satisfied or its required action is
complete. A checklist is complete when all applicable items are checked. Leave
unresolved items unchecked. When a **Ready when** section is present, its
criterion must also be satisfied.

## Evaluating with a Checklist

Evaluate each item using one of four states:

- **Pass:** Available evidence shows that the condition is satisfied or the
  required action is complete.
- **Fail:** Available evidence shows that the condition is not satisfied or the
  required action is incomplete.
- **Not applicable:** A stated condition makes the item irrelevant to this
  evaluation.
- **Not verifiable:** The evidence needed to evaluate the item is unavailable.

Record the evidence for each result. For a failure, identify the unmet condition
and a concrete remedy, linking to a relevant technique when useful. For an item
that is not verifiable, identify the missing evidence rather than inferring a
pass.

Work is ready when every applicable item passes and any **Ready when** criterion
is satisfied. Do not declare work ready while an applicable item has failed or
remains unverifiable.

Use the [checklist template](../_templates/checklist.md) for new files.

## Naming

Name each checklist after the decision or review it supports.

- Use a concise, action-oriented title.
- Use lowercase kebab-case for the filename.
- Keep the title and filename aligned.

Examples include `clarifying-communication-context.md`.

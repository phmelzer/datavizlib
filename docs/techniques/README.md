# Techniques

## What a Technique Is

> A technique is a reusable concrete action for achieving a recurring outcome
> in data visualization or storytelling.

A technique describes what to do, when it is useful, and why it works. It can
be applied across multiple communication forms, contexts, or projects.

Guidance that provides a durable basis for judgment is a principle rather than
a technique. A checklist gathers conditions or required actions to verify at a
particular workflow moment rather than explaining a reusable action. Guidance
for choosing or designing one complete communication form is visualization
guidance; a concrete action that can be reused across forms is a technique.

## Role in `datavizlib`

Within `datavizlib`, techniques that can be supported in software provide
direction for reusable library capabilities. Other techniques support the
communication process through documentation, examples, or workflows and remain
valid knowledge even when they cannot be implemented in software.

When applying a software-supported technique depends on the audience, message,
or context, the library should make it available without applying it
automatically.

Every technique retains an implications section. Retaining it when no
implications have been identified makes that assessment explicit rather than
leaving its omission ambiguous. Record concrete, stable direction for reusable
capabilities, configuration, documentation, examples, or workflows. If none
has been identified, write exactly: No concrete implications for `datavizlib`.
Do not turn the section into an implementation plan or feature backlog.

## Technique Structure

Every technique must make three elements clear: its outcome, the action it
takes, and its rationale.

Use this structure to formulate and test a technique:

> For an **[outcome]**, perform **[action]** because **[rationale]**.

The final formulation may use more natural wording, but all three elements must
remain identifiable.

Technique files use the following structure:

- **Title and formulation:** Name the technique and express its outcome,
  action, and rationale concisely.
- **Outcome, Action, and Rationale:** Explain the three defining elements.
- **Illustrations (optional):** Show one or more concrete examples that
  demonstrate the technique in use.
- **Limits and failure modes:** State the condition, failure, and remedy. Give
  an observable signal or threshold where one exists.
- **Implications for `datavizlib`:** Record concrete, stable project direction
  or state that no concrete implications have been identified.
- **Sources:** Identify where the knowledge came from, including published
  sources and practical observations. This section is required.

Use the [technique template](../_templates/technique.md) for new files.

## Naming

Name each file after the action the technique describes.

- Use a concise, action-oriented title.
- Use lowercase kebab-case for the filename.
- Keep the title and filename aligned.
- Do not name the file after its outcome, source, or related knowledge.

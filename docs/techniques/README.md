# Techniques

Techniques are reusable solutions to recurring visualization problems. They
answer: **What technique can I reuse here?**

Use a technique when the knowledge describes a practical design move that can
be applied across multiple charts or examples.

## Belongs Here

- Direct labeling instead of detached legends.
- Muting context data and emphasizing the important series.
- Ordering categories by value or story logic.
- Using annotations to make the takeaway explicit.
- Removing or softening non-essential visual elements.

## Does Not Belong Here

- The deeper belief behind the technique; use `docs/principles/`.
- A checklist of steps; use `docs/checklists/`.
- Advice limited to one visualization form; use `docs/visualizations/`.
- Notes that only restate a source; extract reusable knowledge instead.

## Relation to Principles

A principle does not generate a technique. The relation is justification, not
derivation, and it is many-to-many. Identify the technique from practice or a
source, then test whether its rationale is consistent with the principles.

A principle may say it does not prescribe an exact technique. That sentence
names this knowledge type: the technique *is* the prescribed action, justified
by its rationale and evidence. Technique files cite their sources rather than
maintaining links to other library knowledge assets.

## Technique Structure

Every technique must make three elements clear: its outcome and applicability,
the action it takes, and its rationale.

The following structure is used to formulate and test a technique:

> For an **[outcome/goal]**, perform **[action]** because **[rationale]**.

The headings use the same terms as the formulation so that all three elements
remain identifiable when the technique is expanded.

Technique files use the following structure:

- **Title and formulation:** Name the technique and express its outcome,
  action, and rationale in a concise statement.
- **Outcome and applicability, Action, and Rationale:** Explain the technique's
  three defining elements.
- **Illustrations (optional):** Include this section when named contexts add
  insight. Do not turn them into a procedure.
- **Limits and failure modes:** Required. Each entry is a condition, a
  failure, and a remedy. Give a threshold, count, or observable signal
  wherever one exists. Drop anything that would stay true of a different
  technique.
- **Sources:** Identify the sources and practical observations that support the
  technique.

Every technique must be formulated using the
[technique template](../_templates/technique.md).

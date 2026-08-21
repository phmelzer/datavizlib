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
source, then link the principles that explain why it works. A technique with no
principle behind it is a signal: either the principle is missing, or the
technique is unjustified.

A principle may say it does not prescribe an exact technique. That sentence
names this knowledge type: the technique *is* the prescribed move, justified by
the principle.

## Relation to `datavizlib`

A technique sits between a principle and a visualization. The principle
justifies the move; a visualization is one form the move can apply to. Filling
that gap is not a lookup from technique to function. Choosing what, if
anything, the library should provide still requires judgment.

One technique may correspond to one function, several functions or utilities,
a default, an example, a documentation page, or none of those.

When the technique applies to more than one visualization, put it in a utility
that can modify those visualizations. Do not load `BaseChart` with the
technique: a chart class encodes a form, not a reusable design move. If the
technique applies to a single form, add it on that chart class and in
`docs/visualizations/`.

Principle-level implications set defaults and what the library optimizes for.
Technique-level implications record the library elements chosen after that
judgment, and only when they are not already stated by the principle. Write
**None** when nothing in the library should change. Delete the section when
it would only restate the linked principle. If several techniques override
the same default, revisit that default or the principle's limits.

## Technique Structure

Every technique must make three elements clear: its reason, the action it
takes, and its applicability.

The following structure is used to formulate and test a technique:

> For an **[outcome/goal]**, perform **[action]** because **[rationale]**.

Outcome/goal corresponds to applicability, action to approach, and rationale
to reason. The final technique may use more natural wording, but all three
elements must remain identifiable.

Technique files use the following structure:

- **Title and formulation:** Name the technique and express its outcome,
  action, and rationale in a concise statement.
- **Reason, Approach, and Applicability:** Explain the technique's three
  defining elements.
- **Illustrations (optional):** Include this section when named contexts add
  insight. Do not turn them into a procedure.
- **Limits and failure modes:** Required. Each entry is a condition, a
  failure, and a remedy. Give a threshold, count, or observable signal
  wherever one exists. Drop anything that would stay true of a different
  technique.
- **Implications for `datavizlib` (optional):** Follow
  [Relation to `datavizlib`](#relation-to-datavizlib).
- **Related knowledge:** Principle, checklist, visualizations, and source.
  Follow [Relation to Principles](#relation-to-principles).

Every technique must be formulated using the
[technique template](../_templates/technique.md).

# Principles

## What a Principle Is

> A principle guides judgment in data visualization and storytelling.

It captures what we believe makes communication with data effective and turns
that belief into guidance for decisions. This guidance should remain useful
across different charts, projects, and situations.

A principle tells us which approach to favor, why, and under which conditions.
It does not prescribe an exact technique, chart type, workflow step, or
implementation. Applying it still requires context and judgment, especially
when different principles or needs compete with one another.

## Role in `datavizlib`

Within `datavizlib`, this guidance becomes stable design direction for the
library.

Principles describe what the library should optimize for, but not exactly how
that direction must be implemented. They guide decisions about trade-offs,
defaults, APIs, examples, documentation, and reusable assets.

When applying a principle requires human context and judgment, it should guide
users and library design rather than be automated.

Every principle retains an implications section so the result of considering
project-specific direction is explicit. When a principle provides valuable
guidance for human judgment without yielding concrete direction for
`datavizlib`, state that no concrete implications have been identified rather
than restating the principle or inventing speculative requirements.

When a principle does lead to concrete, stable direction for `datavizlib`,
capture what the library should enable or optimize for and which decisions must
remain contextual. This direction may concern code, defaults, documentation,
examples, or workflows, but should not become an implementation plan or feature
backlog.

## How Principles Are Created

Principles are created by synthesizing knowledge from books, articles, podcasts,
talks, courses, research, and practical experience.

An idea does not become a principle simply because it appears in a source. It
must be examined in context and developed into guidance that remains useful
beyond that context.

The resulting principle is expressed in our own words and linked to the sources
and practical observations that support it.

One source may contribute to several principles, and one principle may draw on
several sources and practical experience.

## Principle Structure

Every principle must make three elements clear: its reason, the approach it
favors, and its applicability.

The following structure is used to formulate and test a principle:

> Because **[reason]**, prefer **[approach]** when **[applicability]**.

Applicability describes both the situations in which the principle is useful
and the conditions, trade-offs, or competing needs that qualify its use.

The final principle may use more natural wording, but all three elements must
remain identifiable.

Principle files use the following structure:

- **Title and formulation:** Name the principle and express its reason,
  approach, and applicability in a concise statement.
- **Reason, Approach, and Applicability:** Explain the principle's three
  defining elements.
- **Illustrations (optional):** Include this section when contextual situations
  add insight into how the principle affects judgment. Make the context,
  favored choice, reasoning, and relevant qualifications clear. Keep
  illustrations selective and non-exhaustive, and do not turn them into
  procedures or lists of required actions.
- **Implications for `datavizlib`:** State concrete, stable project-specific
  direction as described above, or state that no concrete implications have
  been identified. This section is not a defining element of the principle.
- **Sources:** Identify the sources and practical observations that support the
  principle. This section is required.

Every principle must be formulated using the
[principle template](../_templates/principle.md).

## Naming

Name each file after the principle it contains.

- Use lowercase kebab-case.
- Keep the name concise and aligned with the principle's title.
- Name the file after the principle itself, not the source from which it was
  created.

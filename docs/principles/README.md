# Principles

## What a Principle Is

> A principle guides judgment in data visualization and storytelling.

It captures what we believe makes communication with data effective and turns
that belief into guidance for decisions. This guidance should remain useful
across different charts, projects, and situations.

A principle tells us which approach to favor and why. It does not prescribe an
exact technique, chart type, workflow step, or implementation. Applying it
still requires context and judgment, especially when different principles or
needs compete with one another.

## Role in `datavizlib`

Within `datavizlib`, this guidance becomes stable design direction for the
library.

Principles describe what the library should optimize for, but not exactly how
that direction must be implemented. They guide decisions about trade-offs,
defaults, APIs, examples, documentation, and reusable assets.

When applying a principle requires human context and judgment, it should guide
users and library design rather than be automated.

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

Every principle must make four elements clear: its reason, the approach it
favors, the scope in which it applies, and its limits.

The following structure is used to formulate and test a principle:

> Because **[reason]**, prefer **[approach]** within **[scope]**, while accounting
> for **[limits]**.

The final principle may use more natural wording, but all four elements must
remain identifiable.

Every principle must be formulated using the
[principle template](../_templates/principle.md).

Name each file after the principle it contains.

- Use lowercase kebab-case.
- Keep the name concise and aligned with the principle's title.
- Name the file after the principle itself, not the source from which it was
  created.
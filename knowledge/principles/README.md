# Principles

## What a Principle Is

> A principle guides judgment in data visualization and storytelling.

It captures what we believe makes communication with data effective and turns
that belief into guidance for decisions. This guidance should remain useful
across different visualizations, projects, and situations.

A principle tells us which approach to favor, why, and under which conditions.
Applying it still requires context and judgment, especially when different
principles or needs compete with one another.

See [Routing Knowledge](../README.md#routing-knowledge) when selecting a
knowledge type.

## Role in `datavizlib`

Within `datavizlib`, principles provide stable direction for what the library
should optimize for. They guide decisions about trade-offs, defaults, APIs,
documentation, examples, and workflows without prescribing an exact
implementation.

When applying a principle requires human context and judgment, it should guide
users and library design rather than be automated.

Every principle retains an implications section. Record concrete, stable
project direction and identify decisions that must remain contextual. If none
has been identified, write exactly: No concrete implications for `datavizlib`.
Do not turn the section into an implementation plan or feature backlog.

## Principle Structure

Every principle must make three elements clear: its reason, the approach it
favors, and its applicability.

Use this structure to formulate and test a principle:

> Because **[reason]**, prefer **[approach]** when **[applicability]**.

Applicability describes where the principle is useful and the conditions,
trade-offs, or competing needs that qualify its use.

The final formulation may use more natural wording, but all three elements must
remain identifiable.

Principle files use the following structure:

- **Title and formulation:** Name the principle and express its reason,
  approach, and applicability concisely.
- **Reason, Approach, and Applicability:** Explain the three defining elements.
- **Illustrations (optional):** Show one or more concrete examples that
  demonstrate contextual judgment rather than a procedure or list of actions.
- **Implications for `datavizlib`:** Record concrete, stable project direction
  or state that no concrete implications have been identified.
- **Sources:** Identify where the knowledge came from, including published
  sources and practical observations. This section is required.

Use the [principle template](../_templates/principle.md) for new files.

## Naming

Name each file after the principle it contains.

- Use a concise title.
- Use lowercase kebab-case for the filename.
- Keep the title and filename aligned.
- Do not name the file after its source or related knowledge.

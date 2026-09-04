# Visualizations

## What a Visualization Is

> A visualization is a complete form of data communication that represents
> underlying data through a simplified visual encoding or structure, making
> selected aspects of the data easier for an audience to understand.

Being a complete form means that it can serve as the primary way data is
communicated. This category covers charts, tables, and simple text because each
can fulfill that role.

A visualization is assembled from components and can be improved using
techniques. Visualization entries cover choosing or designing the complete
form, including choices specific to that form. A concrete action that can be
reused across different visualizations belongs in techniques.

## Role in `datavizlib`

Within `datavizlib`, each visualization entry provides stable direction for
whether and how the library should support a particular visualization. It guides
defaults, configurable choices, documentation, examples, and decisions that
must remain contextual. It may also conclude that a visualization should not be
supported.

When effective selection or design depends on the audience, task, data, or
context, the library should keep those decisions configurable rather than
assume one universally appropriate answer.

Every visualization retains an implications section. Record concrete, stable
direction, including a decision not to support the visualization. Do not turn
the section into an implementation plan or feature backlog.

## Visualization Structure

Every visualization file must make three elements clear: what the form presents
and how it represents the data, when it is suitable, and which form-specific
design choices support its effective use.

Use this structure to describe the form:

> **[Form]** presents **[data or information]** through **[encoding or
> structure]**.

The final description may use more natural wording, but what the form presents
and how it represents it must remain identifiable.

Visualization files use the following structure:

- **Title and description:** Name and define the form.
- **Use when** and **Prefer another form when:** Describe its applicability and
  limits, including important decision boundaries.
- **Design guidance:** Explain form-specific construction choices after the
  form and relevant variant have been selected.
- **Illustrations (optional):** Show one or more concrete examples that
  demonstrate important selection or design judgments.
- **Implications for `datavizlib`:** Record concrete, stable project direction,
  including a decision not to support the form.
- **Sources:** Identify where the knowledge came from, including published
  sources and practical observations. This section is required.

Add topic-specific subsections when they improve navigation. Planned examples,
notebooks, and implementation work belong in project planning.

Use the [visualization template](../_templates/visualization.md) for new files.

## Naming

Name each file after the form it covers.

- Use the established, commonly understood name for the form as the title.
- Use lowercase kebab-case for the filename.
- Keep the title and filename aligned.
- Do not name the file after its source or related knowledge.
# Visualizations

## What a Visualization Is

> A visualization is a complete form of data communication that represents
> underlying data through a simplified visual encoding or structure, making
> selected aspects of the data easier for an audience to understand.

Being a complete form means that it can serve as the primary way data is
communicated. This category covers charts, tables, and simple text because each
can fulfill that role.

A visualization is assembled from components and can be improved using
techniques. Guidance belongs here when it concerns choosing or designing the
complete form, including choices specific to that form. A design move that can
be reused across different forms belongs in techniques.

## Role in `datavizlib`

Visualization guidance defines how `datavizlib` should support a particular
visualization.

It identifies sensible defaults, configurable choices, decisions that must
remain contextual, and useful documentation or examples. It may also conclude
that a visualization should not be supported.

## How Visualization Guidance Is Created

Create visualization guidance by synthesizing relevant principles, research,
source material, and practical experience for one form of data communication.

Compare the form with its alternatives across different data, audience needs,
communication tasks, and contexts. Distinguish broadly useful guidance from
choices that depend on context, and identify the implications for `datavizlib`.

Express the resulting guidance in our own words and cite the sources and
practical observations that support it.

## Visualization Structure

Every visualization file must answer three questions:

- What does the form present, and how does it represent the data?
- When is the form suitable, and when would another form be more effective?
- Which form-specific design choices support its effective use?

Use this structure to describe the form consistently:

> **[Form]** presents **[data or information]** through **[encoding or
> structure]**.

Each file contains:

- **Title and description:** Define the form using the structure above.
- **Use when** and **Prefer another form when:** Describe its applicability and
  limits. Focus on the relevant conditions rather than listing every possible
  alternative. Name another form only when the comparison clarifies an
  important decision boundary. Include conditions for choosing between variants
  of the form.
- **Design guidance:** Explain how to construct the selected form and variant.
  Keep selection criteria in **Use when**.
- **Implications for `datavizlib`:** Translate the guidance into stable library
  behavior by identifying defaults, configurable choices, contextual decisions,
  and documentation or example requirements.
- **Sources:** Cite supporting sources and practical observations.

The implications and sources support the repository entry but do not define the
visualization itself. Add topic-specific subsections when they improve
navigation. Link related knowledge where it supports a specific point.

Planned examples, snippets, notebooks, and implementation work belong in project
planning rather than the guidance file.

Use the [visualization template](../_templates/visualization.md) for
new files.

## Naming

Name each file after the form it covers.

- Use lowercase kebab-case.
- Use the established, commonly understood name for the form.
- Keep the name concise and aligned with the title.
- Name the file after the form, not the source from which the guidance was
  created.
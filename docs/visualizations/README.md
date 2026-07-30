# Visualizations

## What Belongs in Visualizations

> The Visualizations category contains guidance for choosing and designing charts,
> tables, and simple text as complete forms of data communication.

A complete form can serve as the primary way data is communicated. Axes,
legends, titles, and annotations are components of those forms and do not
belong here independently.

Component guidance is outside the current scope. `secondary-axes.md` remains
temporarily in this folder until component knowledge has a suitable category;
do not add further component-specific files here.

Each file helps readers decide when to use a form and how to design it
effectively across datasets, projects, and implementations.

## Role in `datavizlib`

Visualization guidance connects communication knowledge to library behavior.
Because each file covers a concrete form, it must state how `datavizlib` should
support, document, or deliberately not implement that form.

These implications may define defaults, configurable choices, contextual
decisions, and documentation or example requirements. They should not become an
implementation plan, and a form does not necessarily require a dedicated class
or API.

## Creating Visualization Guidance

Create visualization guidance by synthesizing relevant principles, research,
source material, and practical experience for one form of data communication.

Compare the form with its alternatives across different data, audience needs,
communication tasks, and contexts. Distinguish broadly useful guidance from
choices that depend on context, and identify the implications for `datavizlib`.

Express the resulting guidance in our own words and cite the sources and
practical observations that support it.

## Visualization Guidance Structure

Every visualization file must answer three questions:

- What does the form present, and how does it represent the data?
- When is the form suitable, and when would another form be more effective?
- Which form-specific design choices support its effective use?

Use this structure to describe the form consistently:

> **[Form]** presents **[data or information]** through **[encoding or
> structure]**.

Each file contains:

- **Title and description:** Define the form using the structure above.
- **Use when** and **Prefer another form when:** Describe its applicability,
  alternatives, and trade-offs.
- **Design guidance:** Explain choices specific to the form.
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
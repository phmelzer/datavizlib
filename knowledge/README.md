# Visualization Knowledge System

## Purpose

The knowledge system turns source material, research, and practical experience
into reusable visualization and storytelling guidance organized by the
decisions it supports.

This makes durable judgment, reusable techniques, workflow checks, and
visualization-specific guidance easier to find, distinguish, and reuse. Where
relevant, the system also connects that knowledge to documentation, examples,
and design decisions in `datavizlib` while preserving context and attribution.

This README defines how knowledge is created and routes each idea to the
appropriate knowledge type. Each category README defines that type and its
structure.

## Knowledge Types

| Category | Location | Retrieval question |
| --- | --- | --- |
| [Principles](principles/README.md) | `knowledge/principles/` | What approach should guide my judgment, why, and under what conditions? |
| [Techniques](techniques/README.md) | `knowledge/techniques/` | What technique can I reuse here? |
| [Checklists](checklists/README.md) | `knowledge/checklists/` | What must I check at this workflow moment? |
| [Visualizations](visualizations/README.md) | `knowledge/visualizations/` | How should I choose and design a complete form of data communication? |

## Routing Knowledge

Route an idea according to the question a reader would ask and the scope of the
guidance:

- **Principle:** Route durable guidance for contextual judgment here. A
  principle explains which approach to favor, why, and under which conditions.
- **Technique:** Route one reusable concrete action for a recurring outcome
  here. A technique explains what to do and why it works, even when the action
  contains several steps.
- **Checklist:** Route several independently verifiable conditions or required
  actions that support one readiness decision at a defined workflow checkpoint
  here. A checklist states what must be true or complete before work proceeds.
- **Visualization:** Route guidance for selecting or designing one complete
  communication form here. It covers choices specific to that form.

Use these boundary tests:

- If removing checkboxes reveals one coherent method with a shared outcome and
  rationale, route it to techniques.
- A checklist may verify that a technique's result has been achieved, but it
  should link to the technique rather than repeat its procedure.
- If an action can be reused across communication forms, route it to techniques
  rather than a visualization entry.
- If applying guidance still requires contextual judgment rather than following
  one method or passing one checkpoint, route it to principles.

One source note may support entries in multiple knowledge types when it serves
different retrieval purposes. Split or link those entries instead of
duplicating their guidance.

## Creating Knowledge

Create knowledge by synthesizing source material, research, and practical
experience.

An idea does not become a knowledge entry simply because it appears in a
source. It must meet the definition of its category and be developed into
guidance that remains useful beyond its original context.

Express the resulting guidance in our own words and cite the sources and
practical observations that support it. One source may contribute to several
entries, and one entry may draw on several sources and practical experience.

## Organizing Knowledge

- Split a note when it contains ideas with different retrieval purposes.
- Merge into an existing file when the new note strengthens an existing idea.
- Do not create a new file for a tiny fragment unless it is clearly reusable.
- Prefer one strong file with links over several thin files that repeat each
  other.
- Keep each file focused on one retrievable principle, technique, checklist,
  or visualization.
- Link related knowledge where it supports a specific point instead of
  duplicating the explanation.
- Use a temporary `wip-` filename prefix only for entries awaiting review, and
  remove it when the entry is finalized.

## Templates

Use the category README together with its template:

- [Principle template](_templates/principle.md)
- [Technique template](_templates/technique.md)
- [Checklist template](_templates/checklist.md)
- [Visualization template](_templates/visualization.md)

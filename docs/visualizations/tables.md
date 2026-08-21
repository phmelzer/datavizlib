# Tables

> **Work in progress:** This file has not yet been reviewed against the current
> template.

## Scope

Tables communicate detailed values through reading. They are useful when the
audience needs to find specific values rather than perceive a visual pattern.

## Use when

- A mixed audience will each look for a different row or value of interest.
- Exact values matter.
- Multiple units of measure need to be shown together.
- The communication is a document, report, or reference material.

## Avoid when

- The goal is to quickly show a trend, relationship, or comparison.
- The communication is a live presentation and the audience needs to keep
  listening.
- Visual processing would make the point faster than reading.

## Design guidance

- Let the data take center stage.
- Avoid heavy borders or strong shading that compete for attention.
- Use light borders or whitespace to separate rows and columns.
- Consider whether a heatmap would add useful visual cues without losing table
  detail.

## Library behavior

- `datavizlib` is chart-focused, but docs should explain when a table is the
  better choice.
- If table support is added later, defaults should use restrained borders,
  whitespace, and quiet styling.

## Examples to add

- Mixed-units reference table.
- Clean table redesign with reduced borders and shading.

## Related knowledge

- Principles: `docs/principles/50-choose-the-simplest-effective-visual.md`,
  `docs/principles/reduce-cognitive-load.md`,
  `docs/principles/11-use-perception-to-create-order.md`
- Techniques: `docs/techniques/group-related-elements-visually.md`,
  `docs/techniques/remove-redundant-structure.md`
- Checklists: `docs/checklists/choosing-an-effective-visual.md`,
  `docs/checklists/reviewing-for-clutter.md`
- Sources: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual"; Chapter 3: "Clutter Is Your Enemy!"
# Pie and Donut Charts

> **Work in progress:** This file has not yet been reviewed against the current
> template.

## Scope

Pie charts encode values through angles and areas. Donut charts encode values
through arc lengths. Both are difficult to read precisely.

## Use when

- There is a compelling reason to show a simple part-to-whole relationship.
- The audience only needs a rough impression, not precise comparison.
- There are very few segments and one segment is clearly dominant.

## Avoid when

- Segments are close in size.
- The audience needs to judge how much larger one segment is than another.
- A horizontal bar chart would communicate the comparison more clearly.
- Data labels are needed just to make the chart interpretable.

## Design guidance

- Prefer horizontal bar charts for most business comparisons.
- Do not rely on the audience comparing angles, areas, or arc lengths precisely.
- If labels are required to understand the chart, reconsider whether the visual
  is worth the space it uses.
- Avoid donut charts when the hole removes useful area without improving
  interpretation.

## Library behavior

- `datavizlib` should avoid presenting pie or donut charts as default business
  chart choices.
- Documentation should recommend clearer alternatives when comparison is the
  task.

## Examples to add

- Pie chart replaced by a horizontal bar chart.
- Donut chart critique showing why arc-length comparison is difficult.

## Related knowledge

- Principles:
  `knowledge/principles/choose-the-simplest-effective-communication-form.md`,
  `knowledge/principles/wip-reduce-cognitive-load.md`
- Techniques:
- Checklists: `knowledge/checklists/wip-choosing-an-effective-visual.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
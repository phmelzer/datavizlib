# Stacked Bar Charts

> **Work in progress:** This file has not yet been reviewed against the current
> template.

## Scope

Stacked bar charts show totals across categories while also showing the pieces
that make up each total.

## Use when

- The audience needs to compare totals across categories.
- The audience also needs to see subcomponents within each category.
- A 100% stacked version helps compare proportions of a whole.
- Negative and positive portions can share consistent left and right baselines in
  a horizontal stacked bar chart.

## Avoid when

- The main task is comparing subcomponents across categories beyond the baseline
  segment.
- Many segments or default color choices make the chart visually overwhelming.
- Exact subcomponent comparison matters more than seeing total composition.

## Design guidance

- Use stacked bars for total-plus-composition questions, not for every grouped
  categorical comparison.
- Remember that only the segment attached to the baseline is easy to compare
  across categories.
- Choose absolute stacked bars when actual totals and segment sizes matter.
- Choose 100% stacked bars when the proportion of each whole matters more than
  the absolute totals.
- When using 100% stacked bars, consider including category totals unobtrusively
  in the chart or in a footnote.
- Keep colors restrained so the segments do not compete for attention.

## Library behavior

- Stacked bar examples should explain whether the goal is total comparison,
  composition comparison, or proportion comparison.
- 100% stacked bar examples should preserve access to absolute totals when those
  totals affect interpretation.
- Defaults should avoid overly varied color palettes for stacked segments.

## Examples to add

- Absolute stacked bar chart comparing totals and components.
- 100% stacked bar chart with unobtrusive category totals.
- Horizontal stacked bar chart with negative and positive portions.

## Related knowledge

- Principles: `docs/principles/50-choose-the-simplest-effective-visual.md`,
  `docs/principles/reduce-cognitive-load.md`
- Techniques: `docs/techniques/order-categories-intentionally.md`
- Checklists: `docs/checklists/choosing-an-effective-visual.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
# Waterfall Charts

> **Work in progress:** This file has not yet been reviewed against the current
> template.

## Scope

Waterfall charts show how a starting value changes through increases and
decreases to reach an ending value.

## Use when

- The audience needs to see a starting point, incremental increases and
  decreases, and the resulting ending point.
- A stacked bar contains pieces that should be pulled apart and examined one at
  a time.
- The story depends on contribution to change rather than only final totals.

## Avoid when

- The audience only needs to compare category totals.
- The sequence of increases and decreases is not meaningful.
- Too many intermediate steps would make the path hard to follow.

## Design guidance

- Make the starting and ending values visually clear.
- Distinguish increases from decreases without relying on excessive color.
- Keep labels clear enough that the audience can follow the contribution of each
  step.
- If a charting tool lacks native waterfall support, the chart can be built from
  a stacked bar by making the baseline series invisible.

## Library behavior

- Waterfall support would be useful as a specialized helper for contribution and
  bridge analyses.
- Examples should show both the visible changes and the resulting ending value.

## Examples to add

- Starting value to ending value with positive and negative contributions.
- Waterfall built from a stacked bar structure.

## Related knowledge

- Principles:
  `knowledge/principles/choose-the-simplest-effective-communication-form.md`
- Techniques:
- Checklists: `knowledge/checklists/wip-choosing-an-effective-visual.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
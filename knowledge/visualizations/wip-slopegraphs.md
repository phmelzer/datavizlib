# Slopegraphs

> **Work in progress:** This file has not yet been reviewed against the current
> template.

## Scope

Slopegraphs compare categories between two points in time or two conditions,
using line slope to show direction and relative change.

## Use when

- There are two time periods or two comparison points.
- The goal is to show increases, decreases, or relative differences across
  categories.
- Both the endpoint values and direction of change matter.

## Avoid when

- Many lines overlap so heavily that individual categories cannot be followed.
- More than two time points need to be shown.
- The audience needs detailed intermediate trend behavior.

## Design guidance

- Label endpoints clearly.
- Use the slope to communicate direction and relative rate of change.
- If overlap is heavy, emphasize one category or a small subset at a time.
- Avoid explaining the slope mechanics when the visual relationship is already
  intuitive.

## Library behavior

- Slopegraph support would be useful as a specialized comparison helper.
- Examples should show both the dense case and an emphasized single-category
  case.

## Examples to add

- Two-period category comparison.
- Slopegraph with one decreasing category emphasized.

## Related knowledge

- Principles:
  `knowledge/principles/choose-the-simplest-effective-communication-form.md`
- Techniques:
- Checklists: `knowledge/checklists/wip-choosing-an-effective-visual.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
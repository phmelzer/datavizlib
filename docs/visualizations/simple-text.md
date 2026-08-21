# Simple Text

> **Work in progress:** This file has not yet been reviewed against the current
> template.

## Scope

Simple text covers cases where one or two numbers should be communicated
directly rather than placed into a table or graph.

## Use when

- There are only one or two important numbers.
- The number itself is the message.
- A chart would make the number feel less direct or less prominent.

## Avoid when

- The audience needs to compare many values.
- The relationship, trend, or distribution matters more than the individual
  number.
- The audience needs row-level lookup or exact values across a dataset.

## Design guidance

- Make the number prominent.
- Add a few supporting words to make the point clear.
- Avoid wrapping a single number in a graph that adds no interpretive value.

## Library behavior

- `datavizlib` docs should include examples where the right answer is not to
  create a chart.
- Future utilities could support compact metric callouts for presentation or
  report layouts.

## Examples to add

- One-number KPI callout.
- Two-number before/after callout.

## Related knowledge

- Principles: `docs/principles/50-choose-the-simplest-effective-visual.md`
- Techniques:
- Checklists: `docs/checklists/choosing-an-effective-visual.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
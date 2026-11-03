# 3D Charts

> **Work in progress:** This file has not yet been reviewed against the current
> template.

## Scope

3D charts add depth or perspective to otherwise two-dimensional data displays.

## Use when

- The data itself is spatial and the third dimension is part of the message.

## Avoid when

- The third dimension is decorative.
- Perspective changes the apparent size, length, area, or position of values.
- A two-dimensional chart would communicate the message without distortion.

## Design guidance

- Do not use 3D styling for ordinary business charts.
- Avoid perspective effects that skew visual perception of the numbers.
- Prefer clean two-dimensional alternatives that preserve accurate comparison.

## Library behavior

- `datavizlib` should avoid 3D chart defaults and examples for ordinary
  explanatory charts.
- Documentation should frame 3D as inappropriate unless the data and task truly
  require spatial representation.

## Examples to add

- 3D chart replaced by a two-dimensional bar chart.
- Example showing how perspective distorts apparent magnitude.

## Related knowledge

- Principles:
  `knowledge/principles/choose-the-simplest-effective-communication-form.md`
- Techniques:
- Checklists: `knowledge/checklists/wip-choosing-an-effective-visual.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
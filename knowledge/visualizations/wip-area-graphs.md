# Area Graphs

> **Work in progress:** This file has not yet been reviewed against the current
> template.

## Scope

Area graphs encode values through two-dimensional space. This can make them
harder to read than displays that rely on position or length.

## Use when

- Values differ by very large magnitudes and a compact display is needed.
- The second dimension helps show scale differences more compactly than a
  one-dimensional encoding.

## Avoid when

- The audience needs to compare values precisely.
- A bar chart, line chart, or table would make the comparison clearer.
- The visual relies on the audience accurately assigning quantitative value to
  area.

## Design guidance

- Use area sparingly because people are not strong at judging quantitative value
  from two-dimensional space.
- Prefer simpler encodings such as length or position when they communicate the
  message clearly.
- If area is used, make the scale and takeaway explicit.

## Library behavior

- `datavizlib` should not prioritize area graphs as a default everyday chart
  type.
- Documentation should explain the narrow use case before showing an area-graph
  example.

## Examples to add

- Values with vastly different magnitudes shown compactly.
- Comparison between an area graph and a simpler alternative.

## Related knowledge

- Principles:
  `knowledge/principles/choose-the-simplest-effective-communication-form.md`
- Techniques:
- Checklists: `knowledge/checklists/wip-choosing-an-effective-visual.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
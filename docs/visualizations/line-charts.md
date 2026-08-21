# Line Charts

> **Work in progress:** This file has not yet been reviewed against the current
> template.

## Scope

Line charts show continuous data, most often over time, by connecting ordered
points with a line.

## Use when

- The data is continuous or ordered.
- The audience needs to see a trend over time.
- One or more series should be compared across consistent intervals.
- A summary statistic or forecast should be shown with a range or confidence
  band.

## Avoid when

- The horizontal axis contains unrelated categories.
- The intervals on the horizontal axis are inconsistent.
- Connecting points would imply continuity that does not exist.

## Design guidance

- Use consistent intervals on the horizontal axis.
- Connect points only when the connection is meaningful.
- For forecasts, averages, or point estimates, consider showing the range or
  confidence band directly on the graph.
- Keep multi-series charts readable through direct labeling, restrained color,
  or selective emphasis.

## Library behavior

- `LineChart` examples should use continuous or consistently spaced x-values.
- Future support for ranges or confidence bands would help communicate
  uncertainty directly.
- Multi-series examples should demonstrate clear labeling and emphasis.

## Examples to add

- Single-series trend over time.
- Multi-series line chart with direct labels.
- Forecast line with confidence band.

## Related knowledge

- Principles: `docs/principles/50-choose-the-simplest-effective-visual.md`,
  `docs/principles/11-use-perception-to-create-order.md`
- Techniques: `docs/techniques/group-related-elements-visually.md`
- Checklists: `docs/checklists/choosing-an-effective-visual.md`,
  `docs/checklists/reviewing-for-clutter.md`
- Sources: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual"; Chapter 3: "Clutter Is Your Enemy!"
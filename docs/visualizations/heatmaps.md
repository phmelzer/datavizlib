# Heatmaps

> **Work in progress:** This file has not yet been reviewed against the current
> template.

## Scope

Heatmaps combine table-like detail with color cues that show relative magnitude.

## Use when

- The audience needs detailed values and quick visual targeting.
- Relative magnitude across cells matters.
- A table is useful, but reading every value would slow interpretation.

## Avoid when

- Exact values alone are sufficient.
- Color saturation would imply precision the data does not support.
- The color scale would be hard to interpret or inaccessible.

## Design guidance

- Use color saturation to cue relative magnitude.
- Keep the table structure quiet so color and values carry the message.
- Always include a legend so the color encoding can be interpreted.
- Choose color scales carefully, especially when comparing positive and negative
  values.

## Library behavior

- Heatmap examples should include legends by default.
- Defaults should avoid excessive borders and heavy shading outside the data
  encoding.

## Examples to add

- Table-to-heatmap redesign.
- Heatmap with legend and restrained grid styling.

## Related knowledge

- Principles: `docs/principles/50-choose-the-simplest-effective-visual.md`,
  `docs/principles/reduce-cognitive-load.md`
- Techniques:
- Checklists: `docs/checklists/choosing-an-effective-visual.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
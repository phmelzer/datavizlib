# Remove Redundant Structure

## Problem it solves

Borders, backgrounds, axes, and other structural marks can consume attention
even when alignment, whitespace, or closure already makes the structure clear.

## When to use it

- Tool defaults add borders, background shading, gridlines, or axes.
- The audience can infer a complete chart or group without an explicit boundary.
- Consistent alignment already establishes a baseline or continuous path.
- Removing structure would let the data stand out more clearly.

## How to apply it

- Remove chart borders and background fills that add no information.
- Use whitespace and alignment instead of explicit separators where possible.
- Remove an axis when labels and consistent alignment preserve the necessary
  scale or baseline.
- De-emphasize structural elements that remain necessary.
- Review the visual after each removal to ensure the intended structure survives.

## Example situations

- Removing a chart border while the plot still reads as one cohesive visual.
- Removing a bar-chart axis when aligned bars and direct labels preserve meaning.
- Replacing heavy table borders with whitespace.
- Softening gridlines so the data becomes the strongest signal.

## Watch out for

- Do not remove a zero baseline, scale, or context needed for accurate
  interpretation.
- Closure and continuity depend on consistent alignment and spacing.
- Minimal structure is not automatically clear structure.

## Library implications

- Defaults should omit decorative borders and background fills.
- Axes and gridlines should be easy to hide or de-emphasize independently.
- Examples should demonstrate what can be removed without weakening
  interpretation.

## Related knowledge

- Principle: `docs/principles/10-reduce-cognitive-load.md`,
  `docs/principles/11-use-perception-to-create-order.md`
- Checklist: `docs/checklists/reviewing-for-clutter.md`
- Visualizations: `docs/visualizations/bar-charts.md`,
  `docs/visualizations/tables.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 3:
  "Clutter Is Your Enemy!"
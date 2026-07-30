# Label Values Directly

## Problem it solves

An axis can force the audience to estimate values when the exact numbers matter.
Direct labels reduce that lookup work.

## When to use it

- Specific numerical values are important.
- Only a manageable number of values need labels.
- Direct labels would remove the need for an axis or reduce back-and-forth eye
  movement.

## How to apply it

- Add labels close to the data points or bars they describe.
- Remove redundant axes when labels already provide the needed values.
- Preserve a muted axis instead when the audience should focus on a broad trend
  or relative comparison rather than exact values.

## Example situations

- Bar chart where exact category values matter.
- Line chart where selected endpoint values need emphasis.
- Presentation chart where the audience should not estimate from an axis.

## Watch out for

- Too many direct labels can create clutter.
- Removing the axis can make scale harder to understand if the values are not
  sufficiently labeled.
- The choice depends on how the audience should use the visual.

## Library implications

- Chart APIs should make direct labels easy to add.
- Examples should show both muted-axis and direct-label variants.

## Related knowledge

- Principle: `docs/principles/50-choose-the-simplest-effective-visual.md`,
  `docs/principles/10-reduce-cognitive-load.md`
- Checklist: `docs/checklists/choosing-an-effective-visual.md`
- Visualizations: `docs/visualizations/bar-charts.md`,
  `docs/visualizations/line-charts.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
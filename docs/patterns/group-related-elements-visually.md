# Group Related Elements Visually

## Problem it solves

Related information can feel disconnected or require extra explanation when the
visual design does not make its grouping apparent.

## When to use it

- Rows, columns, series, or sections should be perceived as related.
- Actual and forecast values need a visual distinction.
- Several encodings compete and the intended hierarchy is unclear.
- A relationship needs to be communicated without adding explanatory text.

## How to apply it

- Place related elements close together and increase spacing between groups.
- Give related elements a similar color, shape, size, or orientation.
- Use light shading or another subtle enclosure when a group needs a boundary.
- Connect elements when the relationship is stronger than similarity alone can
  communicate.
- Adjust line thickness and darkness to make the intended hierarchy visible.
- Use the weakest sufficient cue: proximity before enclosure, and similarity
  before a heavy connecting line when those cues already communicate the group.

## Example situations

- Adjusting table spacing so the audience reads by row instead of by column.
- Using light background shading to separate actual and forecast periods.
- Connecting ordered observations in a line chart.
- Applying one color to elements that belong to the same series.

## Watch out for

- Proximity, similarity, enclosure, and connection can conflict. Make sure they
  imply the same grouping.
- Strong enclosures or connections can dominate the data.
- Do not group elements visually unless they are meaningfully related.

## Library implications

- Table and chart defaults should support intentional spacing and restrained
  enclosures.
- Series styling should make consistent similarity easy to maintain.
- Connection weight and color should be configurable without requiring low-level
  matplotlib work.

## Related knowledge

- Principle: `docs/principles/11-use-perception-to-create-order.md`
- Checklist: `docs/checklists/reviewing-for-clutter.md`
- Visualizations: `docs/visualizations/tables.md`,
  `docs/visualizations/line-charts.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 3:
  "Clutter Is Your Enemy!"
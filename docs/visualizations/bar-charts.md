# Bar Charts

> Bar charts present quantitative values for discrete categories through bar
> length.

---

## Use when

- The data is organized into categories.
- The audience needs to compare values across groups.
- The message depends on rank, magnitude, or differences between categories.
- A familiar form will help the audience focus on the takeaway rather than on
  learning how to read the display.

## Prefer another form when

- A continuous trend over time is the main message; consider a line chart.
- The audience needs to see the relationship between two quantitative
  measures; consider a scatterplot.
- The audience needs to look up exact values across many categories; consider a
  table.
- The number of categories prevents clear comparison; reduce the number shown
  or choose a form better suited to the audience's task.

## Design guidance

- Use a zero baseline so bar lengths support truthful comparison.
- Preserve a muted axis when relative comparison matters more than exact values.
- Label values directly when exact values matter, and remove an axis only when
  the labels make it redundant.
- Order categories by their natural sequence, value, chronology, or story logic.
- Keep bars wider than the spaces between them, but not so wide that area begins
  to compete with length as the apparent encoding.

### Orientation and series

- Vertical bars are a familiar default for many categorical comparisons.
- Horizontal bars are useful when category names are long because the labels
  can be read naturally from left to right.
- A single series is easiest to interpret. Add series only when the comparison
  between them is necessary.
- In grouped bar charts, use spacing to make the category hierarchy and intended
  comparison clear.

## Implications for `datavizlib`

`BarChart` should use a zero baseline by default. Orientation, category order,
labels, axes, bar width, spacing, and grouped series must be configurable.
Choices such as orientation, ordering, labeling strategy, and number of series
should remain contextual rather than be inferred automatically. Documentation
and examples should explain the trade-offs behind these choices.

## Sources

- [*Storytelling with Data*, Chapter 2: "Choosing an Effective Visual"](../resources/books/storytelling-with-data-chapter-02-choosing-an-effective-visual.md)
  by Cole Nussbaumer Knaflic
- [*Storytelling with Data*, Chapter 3: "Clutter Is Your Enemy!"](../resources/books/storytelling-with-data-chapter-03-clutter-is-your-enemy.md)
  by Cole Nussbaumer Knaflic
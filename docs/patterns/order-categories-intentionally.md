# Order Categories Intentionally

## Problem it solves

Default or arbitrary category order makes the audience work harder to interpret a
categorical chart.

## When to use it

- A chart contains categorical data.
- Category order changes how quickly the audience understands the comparison.
- There is a natural order, ranking, chronology, or story sequence available.

## How to apply it

- Use natural ordering when it exists, such as age bands or time-based groups.
- If no natural order exists, choose the order that supports the intended
  interpretation.
- Put the most important category where the audience will encounter it first.
- Use descending order when the largest value is most important.
- Use ascending order when the smallest value is most important.

## Example situations

- Ranking categories by value in a bar chart.
- Ordering age groups from youngest to oldest.
- Placing the most important category at the top of a horizontal bar chart.

## Watch out for

- Do not sort alphabetically unless alphabetical lookup is the audience's task.
- Do not change a meaningful natural order just to create a dramatic ranking.
- In grouped charts, ordering should support the comparison the audience should
  make first.

## Library implications

- Examples should avoid arbitrary category order.
- `BarChart` documentation should show explicit category ordering in examples.

## Related knowledge

- Principle: `docs/principles/50-choose-the-simplest-effective-visual.md`
- Checklist: `docs/checklists/choosing-an-effective-visual.md`
- Visualizations: `docs/visualizations/bar-charts.md`,
  `docs/visualizations/stacked-bar-charts.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
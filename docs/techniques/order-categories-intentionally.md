# Order Categories Intentionally

> For a categorical comparison the audience should grasp quickly, order the
> categories by meaning rather than by default because arbitrary sequence makes
> the comparison harder to read.

---

## Reason

Default, alphabetical, or source-file order is rarely the order of the
comparison. The audience then hunts for the important category and reconstructs
the ranking that the chart should have shown.

## Approach

Keep a natural order when one exists, such as age bands or chronology. If none
exists, choose the order that supports the intended reading: descending when
the largest value matters most, ascending when the smallest does, and the
leading position for the category the audience should meet first.

## Applicability

Use this technique when the data are categorical and order changes how quickly
the comparison is understood. It applies across bar charts, stacked bars, and
other categorical forms. Skip it when the audience's task is alphabetical
lookup.

## Illustrations

- Ranking categories by value in a bar chart.
- Ordering age groups from youngest to oldest.
- Placing the most important category at the top of a horizontal bar chart.

## Limits and failure modes

When categories have a meaningful natural order and they are sorted by value
instead, the ranking drama hides the sequence the audience already knows. Keep
the natural order and emphasize the important category another way.

When a grouped chart is ordered for a secondary comparison, the primary
comparison is slower to find. Order first for the comparison the audience
should make first.

## Implications for `datavizlib`

Category order applies to more than one categorical form, so provide a utility
that can reorder those visualizations. Do not put this only on `BarChart`, and
do not fold it into `BaseChart`. Do not default to alphabetical order. Chart
examples should set order explicitly rather than inherit an arbitrary sequence.

## Related knowledge

- Principle: `docs/principles/reduce-cognitive-load.md`,
  `docs/principles/50-choose-the-simplest-effective-visual.md`
- Checklist: `docs/checklists/choosing-an-effective-visual.md`
- Visualizations: `docs/visualizations/bar-charts.md`,
  `docs/visualizations/stacked-bar-charts.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."

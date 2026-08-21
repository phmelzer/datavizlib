# Label Values Directly

> For exact numbers the audience should not have to estimate, place labels next
> to the data because reading a scale is extra lookup work.

---

## Reason

An axis or legend forces the audience to match a mark to a scale or key before
they can read a value. When the exact number is the point, that lookup is
wasted effort and a source of error.

## Approach

Put the value next to the bar, point, or slice it describes. Drop a redundant
axis when the labels already carry the numbers. Keep a muted axis when the
audience should read a trend or a relative comparison rather than a specific
figure.

## Applicability

Use this technique when exact values matter, only a manageable set of marks
needs labels, and direct labels would remove an axis or cut back-and-forth eye
movement. Prefer a muted axis instead when the task is shape, rank, or
relative difference.

## Illustrations

- A bar chart whose takeaway is the value of each category.
- A line chart that should emphasize selected endpoints, not every vertex.
- A presentation slide where the audience cannot sit and read a scale.

## Limits and failure modes

When more than about 8 to 10 marks are labeled, labels collide and reintroduce
the clutter this technique was meant to remove. Label only the endpoints, the
extremes, or the series under discussion, and keep a muted axis for the rest.

When labels cover only some of the values and the axis is removed, the audience
loses scale for the unlabeled marks. Keep a muted axis until every value the
audience needs is labeled.

## Implications for `datavizlib`

Value labels apply to more than one form, so provide a utility that can add
them to those visualizations. Do not put this on `BaseChart` or only on
`BarChart`. Default to no value labels: that is the restrained default from
`reduce-cognitive-load`, and this technique is the opt-in that adds marks back
when exact values matter. Axis visibility must be independent of labeling so a
labeled chart can drop a redundant axis.

## Related knowledge

- Principle: `docs/principles/reduce-cognitive-load.md`,
  `docs/principles/50-choose-the-simplest-effective-visual.md`
- Checklist: `docs/checklists/choosing-an-effective-visual.md`
- Visualizations: `docs/visualizations/bar-charts.md`,
  `docs/visualizations/line-charts.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."

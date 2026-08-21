# Remove Redundant Structure

> For a visual whose alignment, whitespace, or closure already shows the
> structure, remove or mute the extra borders, fills, and axes because those
> marks consume attention the data still needs.

---

## Reason

Borders, backgrounds, gridlines, and axes keep taking attention after the
audience can already infer the chart, the group, or the baseline. The leftover
structure competes with the data.

## Approach

Remove chart borders and background fills that add no information. Prefer
whitespace and alignment over explicit separators. Drop an axis when labels and
alignment still carry scale or baseline. De-emphasize the structural marks that
must remain. After each removal, check that the intended structure is still
visible.

## Applicability

Use this technique when tool defaults add borders, fills, gridlines, or axes,
and the audience can infer the complete form without them. It applies across
charts and tables. Do not use it to strip context the audience still needs in
order to interpret the values.

## Illustrations

- A plot that still reads as one visual after its border is gone.
- A bar chart whose aligned bars and direct labels make an axis unnecessary.
- A table that uses whitespace instead of a full grid of borders.
- Gridlines muted so the data is the strongest signal.

## Limits and failure modes

When a zero baseline, scale, or comparison context is removed, the remaining
marks look cleaner but can no longer be judged accurately. Keep or mute that
structure; do not delete it.

When alignment and spacing are inconsistent, closure and continuity fail and
the missing border is felt as a lack of structure. Restore alignment first, or
put back a light boundary until the implied shape holds.

## Implications for `datavizlib`

Stripping redundant structure applies to more than one form, so provide a
utility that can hide or mute borders, fills, axes, and gridlines on those
visualizations independently. Do not put this on `BaseChart`, and do not
require a separate hide method on every chart class.

## Related knowledge

- Principle: `docs/principles/reduce-cognitive-load.md`,
  `docs/principles/11-use-perception-to-create-order.md`
- Checklist: `docs/checklists/reviewing-for-clutter.md`
- Visualizations: `docs/visualizations/bar-charts.md`,
  `docs/visualizations/tables.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 3:
  "Clutter Is Your Enemy!"

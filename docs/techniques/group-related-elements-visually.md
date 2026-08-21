# Group Related Elements Visually

> For related marks that should be seen as one group, use the weakest sufficient
> perceptual cue because the audience groups what looks related before they read
> any explanation.

---

## Reason

When related rows, series, or sections do not look related, the audience
rebuilds the grouping in working memory, or the author adds text that the
visual should have made unnecessary.

## Approach

Start with proximity: place related elements together and increase space
between groups. Use similarity of color, shape, size, or orientation next.
Add a light enclosure only when a boundary is needed, and a connecting line
only when the relationship is stronger than similarity. Prefer the weakest cue
that already communicates the group, and keep thickness and darkness from
creating an unintended hierarchy.

## Applicability

Use this technique when rows, columns, series, or sections should be perceived
as related, when actual and forecast need a distinction, or when several
encodings compete and the intended grouping is unclear. It applies across
tables, line charts, and other multi-element forms. Do not apply it to elements
that are not meaningfully related.

## Illustrations

- Table spacing that makes the audience read by row instead of by column.
- Light shading that separates actual and forecast periods.
- A line that connects ordered observations.
- One color for marks that belong to the same series.

## Limits and failure modes

When proximity, similarity, enclosure, and connection imply different groups,
the audience cannot tell which grouping is intended. Make the cues agree, or
drop the conflicting one.

When the enclosure or connecting line is heavier than the data, the grouping
cue becomes the dominant mark. Use a lighter boundary or a thinner line, or
rely on proximity and similarity alone.

## Implications for `datavizlib`

Grouping cues apply to more than one form, so provide utilities that can apply
proximity, similarity, enclosure, or connection to those visualizations. Do
not put this on `BaseChart`. Form-specific defaults that only affect tables
belong with table guidance, not with this technique.

## Related knowledge

- Principle: `docs/principles/11-use-perception-to-create-order.md`
- Checklist: `docs/checklists/reviewing-for-clutter.md`
- Visualizations: `docs/visualizations/tables.md`,
  `docs/visualizations/line-charts.md`
- Source: Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 3:
  "Clutter Is Your Enemy!"

# Label Values Directly

> For **quick access to exact numerical values**, **place labels directly on or
> beside the relevant data marks**, because **an axis requires the audience to
> translate each mark's position or length into a value**.

---

## Outcome

The audience can read the exact numerical values that matter without estimating
them from an axis.

The recurring problem is requiring the audience to decode a scale when
specific numbers, rather than the overall pattern, are the point.

## Action

Decide how much numerical specificity the audience needs. When specific values
matter, place labels directly on or beside the marks they describe.

If the labels provide all the values the audience needs, omit the axis when it
would merely repeat the same information. If the audience should focus on
big-picture trends, retain the axis and de-emphasize it visually instead.

## Rationale

Position and length make patterns and comparisons visible, but the audience
must translate them through a scale to recover exact values. Direct labels
state those values at the point of use, removing that lookup and estimation.

When the axis repeats information already provided by the labels, omitting it
reduces redundancy and keeps attention on the values that matter.

## Illustrations

A bar chart intended to show exact category percentages can place each
percentage inside its bar. If the labels communicate every value the audience
needs, the numerical axis can be removed. Retain it in muted gray when it is
needed to make a zero baseline clear.

## Limits and failure modes

When the audience should focus on a big-picture trend, direct labels can place
undue emphasis on individual values. Retain the axis, de-emphasize it visually,
and omit unnecessary labels.

When removing the axis makes the scale or zero baseline unclear, the visual
loses context needed for interpretation. Retain a subdued axis.

When direct labels and the axis communicate the same values, they add redundant
information. Remove one according to how the audience should use the visual.

## Implications for `datavizlib`

Charts should support configurable direct value labels and allow numerical axes
to be visually de-emphasized or hidden. Because the appropriate choice depends
on the audience's task, the library should not remove axes automatically.

## Sources

- Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."

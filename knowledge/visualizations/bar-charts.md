# Bar Charts

> Bar charts represent quantitative values across discrete categories as the
> lengths of rectangular bars extending from a common baseline, making
> differences in magnitude easy to compare.

---

## Use when

- Comparing the magnitude of quantitative values across discrete categories is
  the primary task.
- The audience needs to identify rank, the largest or smallest values, or the
  size of differences between categories.
- The values share a quantitative scale with a meaningful common baseline.
- The number of categories and series is small enough for individual bars to
  remain distinct and readable.
- The audience needs to understand the comparison quickly; bar charts are
  familiar to most audiences and require little explanation.

### Orientation

- Use vertical bars as a familiar default for many categorical comparisons.
- Use horizontal bars when category names are long so the labels can be read
  naturally from left to right.
- For audiences who read from left to right, use horizontal bars when readers
  should encounter category names before interpreting the corresponding
  magnitudes.

### Series arrangement

- Use a single series when one measure is enough for the intended comparison.
- Use grouped bars when comparing multiple series within each category is
  necessary.
- Use stacked bars when the audience needs to compare both category totals and
  their composition.
- Use absolute stacked bars when totals and segment values matter.
- Use 100% stacked bars when proportions matter more than absolute totals.
- Prefer grouped bars to stacked bars when comparing individual series across
  categories is the primary task. Only the stacked segment attached to the
  baseline is easy to compare across categories.

## Prefer another form when

- Comparing magnitudes across discrete categories is not the primary task.
- The audience needs to examine change across a continuous sequence,
  relationships between measures, or the distribution of observations.
- Exact lookup across many categories or fields matters more than visual
  comparison.
- One or two values carry the entire message.
- The values do not share a meaningful scale or baseline.
- Too many categories or series make individual bars difficult to distinguish.

## Design guidance

### Baseline and scale

- Use a zero baseline so bar lengths support truthful comparison.
- Use the same quantitative scale and baseline for all bars being compared.
- When values include positive and negative numbers, extend bars in opposite
  directions from zero.

### Bar width and spacing

- Keep bar widths consistent.
- Keep bars wider than the spaces between them, but not so wide that area begins
  to compete with length as the apparent encoding.
- In grouped bar charts, make gaps within a group smaller than gaps between
  category groups.

### Stacked bars

- Limit the number of segments so the composition remains readable.
- When absolute totals affect the interpretation of 100% stacked bars, preserve
  them in supporting text or labels.
- When stacking positive and negative values, extend the stacks in opposite
  directions from zero.

## Implications for `datavizlib`

- `datavizlib` should treat bar charts as a core supported visualization because
  they are widely used for categorical comparisons.
- Defining the data for a standard bar chart should require only the category
  and value fields; sensible layout defaults should handle the rest.
- Changing orientation should automatically place category and value labels on
  the correct axes.
- A single value series should produce a single-series chart. Multiple series
  should be grouped by default, while stacking and 100% stacking must be
  selected explicitly.
- Multiple value series from the same dataset should be addable without
  repeatedly specifying the shared category data.
- Bars should originate at zero by default.
- Bar width and spacing should adapt to the number of categories and series.
  Manual adjustment should remain available for exceptional layouts.
- Stacked positive and negative values should use separate baselines
  automatically.
- 100% stacking should perform normalization without modifying the original
  values and totals.
- Invalid or incompatible category and series data should produce clear,
  actionable errors.

## Sources

- Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
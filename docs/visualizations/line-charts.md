# Line Charts

> Line charts represent quantitative values across a continuous or meaningfully
> ordered domain as positions connected by lines, making change and trends
> across the sequence easier to see.

---

## Use when

- Understanding change in one or more quantitative measures across a continuous
  domain is the primary task.
- The audience needs to identify direction, rate of change, turning points, or
  recurring patterns across the sequence.
- Connecting observations represents a meaningful progression rather than a
  relationship between unrelated categories.
- The number of series is limited enough for each line and its pattern to remain
  distinguishable, avoiding a spaghetti graph of overlapping lines.

### Series arrangement

- Use a single line when one measure is enough for the intended analysis.
- Use multiple lines when the audience needs to compare changes across series
  that share the same domain and a compatible quantitative scale.

### Estimates and uncertainty

- Include an uncertainty band when the range around that estimate is important
  for interpretation.

## Prefer another form when

- The domain consists of unrelated categories without a meaningful progression.
- Comparing magnitudes at isolated categories matters more than understanding
  change across a sequence.
- Connecting observations would imply continuity or intermediate values that
  the data does not support.
- The audience needs to inspect a distribution, relationships between individual
  observations, or exact values across many fields.
- Too many overlapping or crossing series make individual patterns difficult to
  follow.

## Design guidance

### Domain and intervals

- Connect observations in their meaningful domain order.
- When the domain is time, use a consistent temporal granularity, such as days,
  months, quarters, or years.
- Use consistent tick intervals for that granularity and position observations
  according to their actual place in time.

### Scale

- Choose a value-axis range that reveals meaningful change without exaggerating
  it or removing context needed for interpretation.
- Use a common value scale when lines are intended to be compared directly.

### Lines and markers

- Use consistent line widths for comparable series.
- Show markers when individual observations need to remain visible, especially
  for sparse or irregularly spaced data. Omit them when they make a dense line
  harder to read.
- Use a distinct line style when it communicates a meaningful difference, such
  as separating observed values from a forecast.

### Uncertainty bands

- Keep the central estimate visible within its uncertainty band.
- Preserve the lower and upper bounds needed to interpret the estimate.

## Implications for `datavizlib`

- `datavizlib` should treat line charts as a core supported visualization because
  they are widely used to communicate change over time and other sequences.
- Defining the data for a standard line chart should require only the domain and
  value fields; sensible visual defaults should handle the rest.
- One or multiple value fields should be addable against a shared domain in one
  call.
- Additional series should remain addable after the first render so users can
  build a progression without reconstructing the chart.
- Temporal axes should preserve actual spacing and choose readable tick intervals
  and formatting based on the displayed time span.
- Explicit missing values should break the line by default. Missing periods
  should only be inferred when an expected frequency or gap rule is provided.
- The value axis should not be forced to start at zero, and its range should
  remain adjustable.
- Line width, line style, and markers should have sensible defaults and remain
  configurable.
- Uncertainty bands should be possible.

## Sources

- Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
# Scatterplots

> **Scatterplots** present paired quantitative values as points positioned along
> two axes, making relationships, clusters, and unusual observations visible.

---

## Use when

- The primary task is to determine whether and how two quantitative measures
  are related.
- Each observation contains one value for each measure and can be represented
  as a point.

## Prefer another form when

- The audience would need substantial explanation to interpret the form, and a
  more familiar visualization can communicate the same message.
- Plotting the two measures together would suggest a meaningful relationship
  that the data or analysis does not support.

## Design guidance

- Label each axis with the measure and unit it represents.
- Keep marker size and opacity consistent for comparable observations, reducing
  size or increasing transparency when points overlap.
- Use color or annotations to emphasize relevant observations while keeping
  the remaining points visible as context.
- Add a reference line only when it supports the intended comparison, and
  label what it represents.
- Use color, size, or shape to encode another variable only when it supports the
  audience's task and remains interpretable.
- Do not describe a visual association as evidence that one measure causes the
  other.

## Implications for `datavizlib`

- `datavizlib` should treat scatterplots as its primary visualization for
  relationships between two quantitative measures.
- A standard scatterplot should require paired horizontal and vertical value
  fields.
- Marker size, opacity, color, and shape should have sensible defaults and
  remain configurable.
- Reference lines and selective highlighting should be supported.

## Sources

- Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
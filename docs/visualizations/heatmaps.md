# Heatmaps

> **Heatmaps** present values in a tabular structure and use color saturation
> to encode relative magnitude, reducing the effort of scanning individual
> cells.

---

## Use when

- The audience needs both individual values and fast visual cues about relative
  magnitude.
- Values form meaningful rows and columns and can be compared on a common
  quantitative scale.
- Locating high, low, or otherwise notable cells across many values is the
  primary task.

## Prefer another form when

- Precise differences between a small number of values matter more than a
  broader pattern.
- Cells contain incompatible units or scales that cannot share a meaningful
  color mapping.

## Design guidance

- Use a color scale whose saturation or lightness changes consistently with
  magnitude.
- Always include a legend that explains the direction and range of the color
  encoding.
- Choose colors that remain distinguishable for people with color-vision
  deficiencies.

## Implications for `datavizlib`

- A dedicated heatmap abstraction is not a current priority, but it may become
  appropriate as `datavizlib` expands beyond its core chart types.
- If heatmap support is added, it should build on a tabular representation,
  adding color encoding while preserving labels and cell values.
- Heatmap defaults should include a legend and avoid heavy cell borders or
  background styling that competes with the color encoding.

## Sources

- Cole Nussbaumer Knaflic, *Storytelling with Data* (2015), Chapter 2:
  "Choosing an Effective Visual."
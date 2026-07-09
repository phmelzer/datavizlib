# Chart Guidance

Chart guidance applies principles and patterns to specific chart types or chart
components. It answers: **How should I design this specific thing?**

Use chart guidance when the knowledge is best retrieved while building a bar
chart, line chart, title, legend, axis, annotation, color palette, or similar
specific surface.

## Belongs Here

- Bar chart guidance.
- Line chart guidance.
- Guidance for axes, legends, labels, annotations, titles, or color.
- Chart-specific defaults or API implications for `datavizlib`.

## Does Not Belong Here

- Broad decision beliefs; use `docs/principles/`.
- Cross-chart techniques; use `docs/patterns/`.
- Workflow reminders; use `docs/checklists/`.
- Source summaries; use `docs/resources/`.

## File Structure

Every chart guidance file follows this structure:

1. Title
2. Scope
3. Use when
4. Avoid when
5. Design guidance
6. Library behavior
7. Examples to add
8. Related knowledge

Use `docs/_templates/chart-guidance.md` for new files.
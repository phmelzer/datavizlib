# Bar Charts

## Scope

Bar charts compare categorical values using bar length.

## Use when

- The data is organized into categories.
- The audience needs to compare values across groups.
- The message depends on rank, magnitude, or difference between categories.
- A familiar chart type will help the audience spend attention on the takeaway
	instead of learning how to read the display.

## Avoid when

- The data is continuous over time and a trend is the main message.
- The audience needs to see the relationship between two quantitative measures.
- The chart has too many categories to compare clearly.

## Design guidance

- Use bars for categorical data rather than connecting categories with lines.
- Do not avoid bar charts just because they are common. Their familiarity reduces
	the learning curve for the audience.
- Always use a zero baseline so bar lengths make a truthful visual comparison.
- Place labels so the audience knows how to interpret the data before they reach
	the bars.
- Preserve a muted axis when the audience should focus on the big-picture trend
	or relative comparison.
- Label data points directly when specific values matter, and remove redundant
	axes when direct labels make them unnecessary.
- Order categories intentionally by value, chronology, or story logic.
- If there is a natural category order, use it. If there is not, order by the
	story the audience should read, such as descending values when the largest
	category is most important.
- Keep bars wider than the white space between them, but not so wide that the
	audience starts comparing areas instead of lengths.
- Use labels, titles, and emphasis to make the intended comparison clear.

## Orientation and series

- Vertical bar charts are the plain default and work well for many categorical
	comparisons.
- Horizontal bar charts are especially useful for long category names because the
	labels read naturally from left to right.
- Horizontal bars often help the audience encounter category names before the
	data, reducing eye movement between labels and bars.
- Single-series bar charts are easiest to interpret.
- Multiple-series bar charts can work, but each added series makes it harder to
	focus and extract insight.
- In grouped bar charts, spacing creates visual grouping. Structure the category
	hierarchy around the comparison the audience should make.

## Library behavior

- `BarChart` examples should make the categorical comparison explicit.
- Defaults should use a zero baseline for bar charts.
- Defaults should support readable category labels, restrained styling, and
	sensible bar widths.
- Examples should show when to use horizontal bars for long labels and when to
	use direct value labels instead of an axis.

## Examples to add

- Ranked categorical comparison.
- Bar chart with action-oriented title and emphasized category.
- Horizontal bar chart with long category labels.
- Grouped bar chart that makes the intended comparison clear.

## Related knowledge

- Principles: `docs/principles/50-choose-the-simplest-effective-visual.md`
- Patterns: `docs/patterns/order-categories-intentionally.md`,
  `docs/patterns/label-values-directly.md`
- Checklists: `docs/checklists/choosing-an-effective-visual.md`
- Sources: `docs/resources/books/storytelling-with-data-chapter-02-choosing-an-effective-visual.md`
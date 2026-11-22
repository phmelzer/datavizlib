# 📊 datavizlib

Tools and practical guidance for creating clear, effective data visualizations.

The knowledge explains the reasoning behind visualization design choices; the
library makes those choices easier to apply. Explore
[principles, techniques, checklists, and visualization guidance](knowledge/README.md),
then put them into practice with opinionated, Matplotlib-based defaults for
layout, typography, and color.

Build line and bar charts with less repetitive formatting code than using
Matplotlib directly, while keeping the underlying figure and axes accessible for
customization. Use an exploratory look while analyzing data, then switch to a
presentation look to communicate your findings.

## Installation

Requires Python 3.12 or newer.

Install from PyPI:

```bash
pip install datavizlib
```

Or install locally for development from a cloned repository:

```bash
uv sync
```

`uv sync` installs the package in editable mode along with the dev tools
(pytest, pre-commit, Jupyter). With pip 25.1 or newer, use
`pip install -e . --group dev` instead.

## Quick Start

Create a horizontal bar chart and highlight the leading region in sales:

```python
import pandas as pd

from datavizlib import BarChart

df_sales = pd.DataFrame({
    "region": ["North", "South", "East", "West"],
    "actual": [1250, 980, 1420, 1680],
})

chrome = dict(
    title="West leads regional sales",
    subtitle="Regional sales in USD thousands, 2024",
    value_label="Sales (USD thousands)",
    footnote="Source: illustrative data.",
)

chart = BarChart(**chrome, orientation="horizontal", look="explain")
(
    chart
    .add_data(df_sales, category="region", value="actual")
    .highlight(categories=["West"])
    .show()
)
```

The default `look="explain"` requires a title, subtitle, and footnote; use
`look="explore"` when those aren't needed.

## Number formatting and display scaling

Use `format_numbers()` to control numeric tick labels with Python format strings
(such as `"{:,.0f}"`, `"{:.0f}%"`, or `".2e"`). To display large values in
compact units without changing the plotted data, combine a format string with a
positive `divide_by` divisor.

For example, displaying annual meal counts (from *Storytelling with Data: Let's
Practice*, Exercise 2.2) as `50k`, `100k`, and so on while keeping the source
values and axis limits in meals:

```python
import pandas as pd

from datavizlib import BarChart

df_meals = pd.DataFrame({
    "Campaign Year": ["2010", "2011", "2012", "2013", "2014", "2015", "2016", "2017", "2018", "2019"],
    "Meals Served": [40139, 127020, 168193, 153115, 202102, 232897, 277912, 205350, 233389, 232797],
})

chart = BarChart(
    title="Meals served over time",
    subtitle="Annual campaign totals, 2010–2019",
    category_label="Campaign Year",
    value_label="Meals Served",
    footnote="Source: Storytelling with Data: Let's Practice (Exercise 2.2).",
)
(
    chart
    .add_data(df_meals, category="Campaign Year", value="Meals Served")
    .limit(value=(0, 300_000))
    .format_numbers(value="{:.0f}k", divide_by=1_000)
    .show()
)
```

`BarChart.format_numbers(value=..., divide_by=...)` applies to the value axis in
both vertical and horizontal orientations. `LineChart.format_numbers(x=..., y=..., x_divide_by=..., y_divide_by=...)` formats and scales the x and y axes
independently (for example, `y="{:.1f}M", y_divide_by=1_000_000`). When scaling
is active, zero renders as `0` rather than `0k` or `0.0M`; when scaling is not
requested, zero keeps its template output (such as `0%`).

**Display scaling vs. rescaling plotted data:** `divide_by` changes only the
rendered tick labels—your DataFrame, bar lengths/line coordinates, and `limit()`
bounds stay in the original units (as in `.limit(value=(0, 300_000))` above).
If instead you divide the DataFrame column by `1_000` and label the axis
`"Meals Served (thousands)"`, both the plotted values and any `limit()` bounds
use the rescaled units. Choose display scaling when you want compact tick labels
while keeping the data and limits in their original units.

## Theme definitions

Both built-in themes now start with one neutral grey data color rather than
cycling through ALDI colors. Explicit series colors and highlights are unchanged.
Choose additional series colors deliberately when comparisons require them.
Explore uses grey for all foreground roles, including the title and highlight
color. Explain uses grey for ordinary data, axes, ticks, subtitle, and footnote;
blue for deliberate highlights; and black for the title. Both use white
backgrounds. Roles remain independently configurable in custom themes.

`Theme` defines semantic data colors, backgrounds, typography, and spine
visibility. Only a name is required; supply the settings you want to override:

```python
from datavizlib import BarChart, Theme

company_theme = Theme(
    name="company",
    highlight_color="#005A9C",
    title_size=16,
)

chart = BarChart(**chrome, theme=company_theme)
chart.add_data(df_sales, category="region", value="actual")
chart.highlight(categories=["West"]).show()
```

Unspecified settings retain their defaults. Font sizes are individual parameters:
`title_size`, `subtitle_size`, `axis_label_size`, `tick_label_size`, and
`footnote_size`, all expressed in points.
Base and highlight colors describe roles, not which data should receive
them. The grey/blue defaults are inspired by Storytelling with Data principles;
they are not an official palette from the book.

`highlight(categories=["West"])` uses the chart theme's highlight color by
default. Pass `color=...` to override it explicitly; unselected bars keep their
colors.

Both `BarChart` and `LineChart` accept `theme=...`. Omit it to use the built-in
theme for the look. A custom theme controls data colors, frame styling, separate
figure/axes backgrounds, and font family, including ticks, legends, and line end
labels. `show()` and `save()` apply the same styling; explicit export options
such as `facecolor` and `transparent=True` retain their Matplotlib behavior.

The resolved theme is available as `chart.theme` and is shared with the frame's
stylist. A custom theme does not change look validation: explain still requires
title, subtitle, and footnote, while explore keeps them optional.

This is a breaking change to custom theme definitions: replace `palette=...`
with `data_color=...`, replace `font_sizes={"title": 16}` with `title_size=16`
(and similarly for other text roles), rename `axis_grey` to `axis_color`, and pass
visual settings as keyword arguments. Automatic
palette cycling has been removed. Assign distinct series colors explicitly with
`add_data(color=...)` when needed. ALDI colors are no longer included in the
library module; the theme demo defines them locally as a custom-theme example.

## Examples

For more examples, explore the demo notebooks:

- [Bar charts](snippets/bar_chart_demo.ipynb): grouped and stacked bars,
  orientation, category ordering, and highlighting.
- [Line charts](snippets/line_chart_demo.ipynb): comparisons, end labels, and
  point markers.
- [Themes](snippets/theme_demo.ipynb): a side-by-side explore, explain, and ALDI
  custom-theme comparison using the public chart API, semantic color roles,
  typography, backgrounds, and export.


## Contributing

Contributions to both the library and visualization guidance are welcome.
Have a question, suggestion, or idea for a contribution?
[Open an issue](https://github.com/phmelzer/datavizlib/issues) to get in touch.

## License

`datavizlib` is released under the MIT License. See [LICENSE](LICENSE) for details.

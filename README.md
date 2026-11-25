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

## Highlighting and direct labels

Both chart types expose `highlight()` and `label()`. They are independent:
highlighting changes appearance; labeling adds text. `add_data()` still sets
the baseline appearance.

```python
from datavizlib import LineChart

trend = pd.DataFrame({
    "quarter": ["Q1", "Q2", "Q3", "Q4"],
    "completion": [0.91, 0.88, 0.86, 0.83],
})

(
    LineChart(look="explore")
    .add_data(trend, x="quarter", y="completion")
    .highlight(at=["Q1", "Q4"], color="navy", marker="D", markersize=8)
    .label(at=["Q1", "Q4"], format="percent", decimals=0)
    .format_numbers(y="{:.0%}")
    .show()
)
```

For lines, select x-values with `at=[...]`. To select the first and last
observations, use `at=trend["quarter"].iloc[[0, -1]]`.
Filter series by `y=...`, accepting one column key or a list of keys.
Without an observation selector, highlighting styles whole lines and labeling
labels all points. Selected-point highlighting styles independent markers,
not individual line segments; `markerbordercolor` and `markerborderwidth` control
only the marker borders.
Whole-line styles and explicit point overrides remain independent.

Line highlights use the theme highlight color unless `color` is explicitly
overridden, even when other options such as `linewidth` or `markersize` are
supplied. Other properties retain their baseline settings. Repeated calls merge
only supplied properties, preserving earlier highlight-color overrides.

For bars, use `categories=[...]` and optionally `value=...` (one column key or a
list). Omit categories to target whole series:

```python
(
    BarChart(**chrome, orientation="horizontal")
    .add_data(df_sales, category="region", value="actual")
    .highlight(categories=["West"], color="none", bordercolor="navy", borderwidth=2)
    .label(categories=["West"], thousands=True, decimals=0, placement="outside")
    .show()
)
```

Bar fill, `bordercolor`, and `borderwidth` are independent; border settings are also
available in `add_data()`. Like lines, highlighted bars use the theme highlight
color even when border or opacity options are supplied. Other properties retain
their existing settings; repeated calls change only supplied properties and
preserve earlier fill/border overrides. To keep a particular fill while changing
the border, pass that fill explicitly with `color`. `color="none"` makes the fill
transparent; specify `bordercolor` for a visible outline. `opacity` ranges from
0 (invisible) to 1 (fully opaque); `None` keeps the current setting. For bars,
it affects both fill and border. Sizes, border widths, and label spacing use points.

Labels preserve fractional values by default and remove unnecessary trailing
zeros: `0.88` remains `0.88`, `0.004` remains `0.004`, and `80.0` becomes `80`.
Common formatting does not require Python format strings:

```python
chart.label(format="percent")                         # 0.88 -> 88%
chart.label(format="percent", decimals=1)             # 0.88 -> 88.0%
chart.label(format="number", thousands=True)           # 1250 -> 1,250
chart.label(content="series")                         # Sales
chart.label(content="both", thousands=True)            # Sales: 1,250
chart.label(text="{series}: {value}", thousands=True)  # Custom text
```

`format` accepts `"number"` or `"percent"`; percentage formatting multiplies
ratios by 100, so data already containing 88 would display as 8800%.
`decimals` sets an explicit, non-negative number of decimal places; omit it to
preserve precision. `thousands` defaults to False and changes only grouping.
`content` accepts `"value"`, `"series"`, or `"both"`.
Custom `text` remains available with friendly formatting: `{value}` receives the
formatted number. Use that placeholder without an additional numeric format spec.
`content` and `text` are alternatives.

For advanced formatting, use numeric format codes directly in `text` instead
of supplying `format`, `decimals`, or `thousands` in the same call:

```python
chart.label(text="{series}: {value:,.0f}")
chart.label(label_column="caption")
chart.label(label_column="caption", text="{value:,.0f} - {label}")
```

`{series}` uses the legend label, falling back to the value-column key.
`{value}` is the plotted value; `{label}` comes from `label_column`.
Missing captions used by the text omit the label; missing plotted line points
are skipped. Configure text with `color`, `fontsize`, `fontweight`, and `spacing`.
Line labels automatically try above, below, right, and left of the point, with
clearance based on marker and text size. They avoid drawn line segments when a
clear candidate exists, preferring positions inside the axes. `spacing` sets the
initial gap (6 points by default); more clearance is tried when needed.
An explicit `(x, y)` `offset`
in points bypasses automatic placement. Labels inherit theme
typography; line labels inherit a highlighted point's color, otherwise the line's
color. Inside bar labels automatically use
black or white for contrast with the visible fill; outside bar labels use the
theme axis color. An explicit label color overrides these defaults.

Bar labels default to outside for grouped bars and inside for stacked bars.
Inside labels use segment centers and omit zero-height segments. Outside labels
use segment ends, including negative values, and the baseline for zero-height
segments. Spacing affects outside bar labels only.
Line placement is local, not a global label-collision solver: it does not avoid
other labels, legends, or frame text. If no candidate is clear, it uses the one
intersecting the fewest lines. No automatic axis expansion is performed; use
explicit offsets or limits for crowded charts.

Requests apply to already-added series. Selections follow data values through
category/source-row reordering. Unknown selections raise `ValueError`.
Later highlights and labels update only supplied, non-`None` options on their
selections; other settings and labels outside the selection are unchanged.
Newly selected data receives the normal defaults. For example:

```python
chart.label(at=["Q4"], format="percent", decimals=1, color="navy")
chart.label(at=["Q4"], fontsize=12)  # Keeps percentage formatting and navy text
```

Changing `content` replaces earlier custom text; supplying `text` replaces
earlier content presets. A new custom numeric template replaces earlier number
options. To switch from a custom numeric template to ordinary formatting, supply
updated `text` with a plain `{value}`, or a `content` preset, along with the number
options. Conflicting instructions in the same call raise `ValueError`.
Repeated display/export replaces artists rather than duplicating them.

**API migration:** `mark_points()` and `label_ends()` have been removed. Replace
`mark_points(at=...)` with `highlight(at=...)`, `mark_points()` with
`highlight(at=df[x].iloc[[-1]])`, and `label_ends()` with
`label(at=df[x].iloc[[-1]])`, where `x` is the plotted x-column key.
Use `spacing` instead of label `padding`, and `text="{value:,.0f}"` instead of
`fmt="{:,.0f}"`. Omitted decimal precision now preserves fractional values.
New highlights use theme-based emphasis. There is no separate endpoint selector.

## Examples

For more examples, explore the demo notebooks:

- [Bar charts](snippets/bar_chart_demo.ipynb): grouped and stacked bars,
  orientation, widths/gaps, category ordering, basic styling, legends, and export.
- [Line charts](snippets/line_chart_demo.ipynb): single and multiple series,
  basic line/marker styling, axes, legends, and export.
- [Highlighting](snippets/highlighting_demo.ipynb): parameter reference and
  focused examples for line/point emphasis, bar fills and borders, opacity,
  editable playgrounds, and export.
- [Direct labels](snippets/labeling_demo.ipynb): parameter reference and
  focused examples for label content, number formatting, placement, grouped
  and stacked bars, custom text columns, and export.
- [Themes](snippets/theme_demo.ipynb): a side-by-side explore, explain, and ALDI
  custom-theme comparison using the public chart API, semantic color roles,
  typography, backgrounds, and export.


## Contributing

Contributions to both the library and visualization guidance are welcome.
Have a question, suggestion, or idea for a contribution?
[Open an issue](https://github.com/phmelzer/datavizlib/issues) to get in touch.

## License

`datavizlib` is released under the MIT License. See [LICENSE](LICENSE) for details.

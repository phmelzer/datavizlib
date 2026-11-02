# Architecture

`datavizlib` separates data and marks from layout and styling. This keeps chart
types focused on their data while sharing consistent presentation behavior.

## Components

| Component | Responsibility | Source |
| --- | --- | --- |
| `Chart` | Abstract base owning series, drawing lifecycle, limits, number formatting, and display/export. | [chart.py](../src/datavizlib/chart.py) |
| `LineChart` / `BarChart` | Chart-specific validation, marks, and finishing behavior. | [line.py](../src/datavizlib/charts/line.py), [bar.py](../src/datavizlib/charts/bar.py) |
| `Series` | Stores a DataFrame reference, column keys, resolved color, label, and mark-specific styles. | [series.py](../src/datavizlib/charts/series.py) |
| `Frame` | Owns the Matplotlib figure and axes and arranges chart text, axis labels, and surrounding structure. | [frame.py](../src/datavizlib/frame.py) |
| `Stylist` | Applies theme settings to spines, ticks, and text, and creates number formatters. | [stylist.py](../src/datavizlib/stylist.py) |
| `Theme` | Holds non-data settings such as the palette, font sizes, text colors, and spine visibility. | [theme.py](../src/datavizlib/theme.py) |

`LineChart` and `BarChart` inherit from `Chart`. Each chart creates a `Frame` and
shares that frame's `Stylist`. The stylist uses the theme selected by the look.
Series are stored on the chart; Matplotlib objects belong to its frame.

The `look` selects required chart text and a default theme: `explain` requires a
title, subtitle, and footnote; `explore` makes them optional. `Theme` holds the
style values; `Stylist` applies them.

## Chart lifecycle

`add_data()` validates inputs, resolves colors, and stores series without drawing.
Chainable methods configure how those series will be rendered.

Both `show()` and `save()` use the same `_render()` sequence:

1. `_clear_marks()` removes tracked marks and the previous legend.
2. `_draw_marks()` draws chart-specific marks onto `frame.ax`.
3. `_apply_finish()` applies limits, number formats, and chart-specific finishes.
4. `frame.build()` styles the axes and positions chart text.

The result is displayed or saved; both output methods return `(Figure, Axes)`.

Repeated rendering replaces tracked marks and frame text rather than appending
duplicates. DataFrames are retained by reference, not copied; bar charts
revalidate their data when drawn.

Matplotlib objects are accessible through `chart.frame.fig` and `chart.frame.ax`.
`Frame` also works independently: `build()` arranges the surrounding structure
without managing data or marks.

## Adding a chart type

Subclass `Chart`, implement `add_data()` and `_draw_marks()`, and register drawn
artists or containers in `self._mark_artists` so subsequent renders can remove
them. Override `_apply_finish()` if needed, calling `super()` to preserve shared
finishing behavior. Reuse the existing frame and stylist for layout and styling.

# Architecture

`datavizlib` separates data and marks from layout and styling. This keeps chart
types focused on their data while sharing consistent presentation behavior.

## Components

| Component | Responsibility | Source |
| --- | --- | --- |
| `Chart` | Abstract base owning series, drawing lifecycle, limits, number formatting, and display/export. | [chart.py](../src/datavizlib/chart.py) |
| `LineChart` / `BarChart` | Chart-specific validation, marks, and finishing behavior. | [line.py](../src/datavizlib/charts/line.py), [bar.py](../src/datavizlib/charts/bar.py) |
| `Series` | Stores a DataFrame reference, column keys, baseline styles, and highlight/label settings; shares basic intake checks. | [series.py](../src/datavizlib/charts/series.py) |
| `Frame` | Owns the Matplotlib figure and axes and arranges chart text, axis labels, and surrounding structure. | [frame.py](../src/datavizlib/frame.py) |
| `Stylist` | Applies theme backgrounds, spines, tick/legend fonts, and text styles, and creates number formatters. | [stylist.py](../src/datavizlib/stylist.py) |
| `Theme` | Defines semantic data colors, backgrounds, typography, and spine visibility. | [theme.py](../src/datavizlib/theme.py) |

`LineChart` and `BarChart` inherit from `Chart`. Each chart creates a `Frame` and
shares that frame's `Stylist`. Both chart constructors accept `theme=None`:
the stylist uses the supplied theme, or the look's built-in theme when omitted.
`chart.theme` exposes the resolved theme as a read-only property.
Series are stored on the chart; Matplotlib objects belong to its frame.

The `look` selects required chart text and a default theme: `explain` requires a
title, subtitle, and footnote; `explore` makes them optional. `Theme` holds the
style values; `Stylist` applies them. Supplying a custom theme never changes the
look's required text, and explore never replaces a custom theme's colors.

Theme color values are declared once as named constants, then assigned to visual
roles. Users can override roles independently. Themes do not select data,
emphasis, text content, or layout. Font sizes are explicit keyword-only settings
(`title_size`, `subtitle_size`, `axis_label_size`, `tick_label_size`, and
`footnote_size`) with defaults in the class. Named themes override only their
intentional differences.

Both built-ins use a single neutral data color. Series use `data_color` unless
an explicit color is supplied; themes do not contain a cycling palette.
Their defaults share just four color constants: grey, blue, black, and white.
Explore uses grey for every foreground role. Explain uses grey for data, axes,
ticks, subtitle, and footnote, with blue highlights and a black title. Both have
white backgrounds and no separate muted-data role. Custom themes can still
override each role independently.
Highlighting defaults to the theme highlight color independently of other
styling arguments; repeated calls merge supplied properties without resetting
earlier overrides. Other properties retain their existing settings, and
unselected data is unchanged. `Frame.build()` applies figure/axes backgrounds and styles
titles, supporting text, labels, ticks, offsets, and legends with the theme's
font family. Direct labels use the same family. Inside bar labels choose black or
white for contrast with the fill and chart backgrounds unless a text color is
explicitly supplied. Rendering and saving share the
same styling path; explicit Matplotlib export overrides remain supported.

## Chart lifecycle

`add_data()` validates inputs, resolves colors, and stores series without drawing.
Chainable methods configure how those series will be rendered.

`highlight()` and `label()` store settings on already-added series. Selections
retain data values rather than display indices. `Chart` shares small helpers for
selection, common validation, and label content; chart types interpret their own
selectors and control rendering and placement. `Stylist` resolves text appearance
and number formatting without inspecting series data. `Series` is storage, not a
rendering or selection engine.

Label requests retain supplied options so `Chart` can merge overlapping
selections without resetting unrelated settings. The merged requests are
validated before any new request is stored. Content presets and custom templates
are alternatives; explicit numeric templates replace earlier ordinary number
options. `Stylist` formats plain values and `{value}` consistently, preserving
fractional precision unless `decimals` is supplied. `spacing` controls the gap
from data, with an effective default of 6 points. No additional public formatter
objects or configuration hierarchy are introduced.

Line point styling stays in `LineChart`; `at` selects x-values for both markers
and labels, including first/last observations selected explicitly from the data.
Line labels inherit point highlight colors unless their text color is explicit.
Bar labels use the actual
rectangles drawn by `BarChart`, preserving grouped/stacked geometry and signs in
both orientations. User settings are validated when configured; retained data
and selections are checked again when rendered. No separate rendering framework
or public selection objects are introduced.

Both `show()` and `save()` use the same `_render()` sequence:

1. `_clear_marks()` removes tracked marks and the previous legend.
2. `_draw_marks()` draws chart-specific marks onto `frame.ax`.
3. `_apply_finish()` applies limits, number formats, and chart-specific finishes.
4. `frame.build()` styles the axes and positions chart text.

After this shared sequence, `LineChart` positions labels without explicit offsets
using the final axes geometry and rendered text bounds. It tries four directions
with increasing clearance and checks intersections with drawn lines.
This chart-specific step adds no shared layout engine. Explicit offsets bypass it;
bar-label placement is unchanged.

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

"""
LineChart - a Chart that draws lines, for time series or continuous data.

Supports series/point highlighting and direct labels.
"""

from collections.abc import Hashable, Iterable
from typing import Any, Literal, Self

import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.markers import MarkerStyle
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.text import Annotation
from matplotlib.typing import ColorType
from pandas import DataFrame

from datavizlib.chart import Chart
from datavizlib.charts.series import (
    Series,
    _HighlightRequest,
    _HighlightStyle,
    _LabelRequest,
    require_xy_columns,
    resolve_color,
)


class LineChart(Chart):
    """Line chart implementation for visualizing time series or continuous data."""

    def _render(self) -> tuple[Figure, Axes]:
        """Run the shared lifecycle, then place labels using final axes geometry."""
        self._automatic_labels: list[tuple[Annotation, float]] = []
        result = super()._render()
        if self._automatic_labels:
            self._position_labels()
            self.frame.fig.draw_without_rendering()
        return result

    def add_data(
        self,
        df: DataFrame,
        x: str,
        y: str,
        linestyle: str = "solid",
        color: str | None = None,
        linewidth: float = 2,
        marker: str | None = None,
        markersize: float = 6,
        alpha: float = 1.0,
        label: str | None = None,
    ) -> Self:
        """
        Add a line to the chart.

        Colour is chosen here and kept for later drawing.

        Args:
            df (DataFrame): pandas DataFrame containing the data.
            x (str): Column name for the x axis.
            y (str): Column name for the y axis.
            linestyle (str): Line style: "solid", "dashed", "dotted", or
                "dashdot" (default: "solid").
            color (str, optional): Hex color code (e.g., "#FF0000"). If omitted,
                uses the Theme's data_color.
            linewidth (float): Line thickness in points (default: 2).
            marker (str, optional): Marker style: "o" (circle), "s" (square),
                "^" (triangle), "D" (diamond), "*" (star), "x" (X), "+" (plus).
                If omitted, no marker is drawn.
            markersize (float): Size of markers in points (default: 6).
            alpha (float): Transparency from 0.0 (invisible) to 1.0 (opaque)
                (default: 1.0).
            label (str, optional): Legend label. If omitted, the line has no
                legend entry.

        Returns:
            LineChart: self, for method chaining.

        Raises:
            ValueError: if df is not a DataFrame or missing required columns
        """
        require_xy_columns(df, x, y)
        color = resolve_color(color, self._stylist.data_color)
        self.series.append(
            Series(
                df,
                x,
                y,
                color,
                label=label,
                linestyle=linestyle,
                linewidth=linewidth,
                marker=marker,
                markersize=markersize,
                alpha=alpha,
            )
        )
        return self

    def _draw_marks(self) -> None:
        """
        Draw each Series as a line, with a legend if any Series has a label.

        Raises:
            ValueError: If no data was added.
        """
        if not self.series:
            raise ValueError("No data added. Call add_data() first.")

        self._automatic_labels = []
        ax = self.frame.ax
        has_labels = any(item.label for item in self.series)

        for item in self.series:
            style, points = self._resolve_highlights(item)
            labels = self._resolve_labels(item)
            plotted = ax.plot(
                item.df[item.x],
                item.df[item.y],
                label=item.label,
                clip_on=self._clip_on,
                markevery=[row for row in range(len(item.df)) if row not in points],
                **style,
            )
            self._mark_artists.extend(plotted)
            self._draw_highlighted_points(item, style, points)
            self._draw_labels(item, style, points, labels)

        if self._show_legend_if_labeled and has_labels:
            ax.legend(loc="best", frameon=False)

    def highlight(
        self,
        *,
        at: Iterable[Hashable] | None = None,
        y: str | list[str] | None = None,
        color: ColorType | None = None,
        linewidth: float | None = None,
        linestyle: str | None = None,
        marker: str | None = None,
        markersize: float | None = None,
        markerbordercolor: ColorType | None = None,
        markerborderwidth: float | None = None,
        opacity: float | None = None,
    ) -> Self:
        """Change the visual appearance of selected data in the chart.

        Select individual points or whole lines and customize their appearance
        with color, line styles, markers, and opacity.

        Call add_data() first. Highlighting does not add labels.
        Highlights use the theme's highlight color unless
        you choose another color. Other appearance settings stay as they are.
        Later calls change only the options you supply, keeping earlier overrides.
        Highlighting selected points changes their markers, not the connecting line.

        Examples:
            chart.highlight(y="actual", linewidth=3)
            chart.highlight(at=["Q2", "Q4"], y="actual", marker="D", markersize=8)

        Args:
            at: X-values to highlight, such as ["Q2", "Q4"]. None highlights
                whole lines. Pass a non-empty collection, not a single string.
            y: Y-column name or list of names. None selects all added lines.
                Use the column names passed to add_data(), not
                legend labels.
            color: Line or marker color, such as "navy" or "#4472C4".
                None uses the theme's highlight color, or keeps a color chosen
                by an earlier highlight.
            linewidth: Line thickness in points, zero or greater.
                None keeps the current width (initially 2). Cannot be used with at.
            linestyle: Line style, such as "solid", "dashed", or "dotted".
                None keeps the current style. Cannot be used with at.
            marker: Marker shape, such as "o" (circle), "D" (diamond), or "x".
                None keeps the current shape; selected points get circles if
                no marker was set.
            markersize: Marker size in points, zero or greater.
                None keeps the current size (initially 6).
            markerbordercolor: Color around markers, not the connecting line.
                None keeps the current border color,
                or Matplotlib's default if none was set.
            markerborderwidth: Thickness around markers in points, zero or greater.
                None keeps the current width, or Matplotlib's default.
            opacity: Visibility from 0 (invisible) to 1 (fully opaque).
                None keeps the current opacity.

        Selected x-values must exist in every chosen line. Missing data points
        are not marked. Unselected lines and points keep their appearance.

        Returns:
            This chart for method chaining.

        Raises:
            ValueError: Data has not been added, a selection or appearance option
                is invalid, or at is combined with linewidth or linestyle.
        """
        selected = self._select_series(y, "y")
        selection = self._normalize_observations(at, "at")
        if at is not None and (
            linewidth is not None or linestyle is not None
        ):
            raise ValueError(
                "Selected points cannot style line segments; use markerborderwidth for marker borders."
            )
        style: _HighlightStyle = {}
        if color is not None:
            style["color"] = color
        if linewidth is not None:
            style["linewidth"] = linewidth
        if linestyle is not None:
            style["linestyle"] = linestyle
        if marker is not None:
            style["marker"] = marker
        if markersize is not None:
            style["markersize"] = markersize
        if markerbordercolor is not None:
            style["markerbordercolor"] = markerbordercolor
        if markerborderwidth is not None:
            style["markerborderwidth"] = markerborderwidth
        if opacity is not None:
            style["opacity"] = opacity
        self._validate_highlight_style(style)
        if marker is not None:
            MarkerStyle(marker)
        if linestyle is not None:
            Line2D([], []).set_linestyle(linestyle)
        for item in selected:
            self._observation_rows(item, selection)
        for item in selected:
            item.highlights.append(_HighlightRequest(selection, style.copy()))
        return self

    def label(
        self,
        *,
        at: Iterable[Hashable] | None = None,
        y: str | list[str] | None = None,
        format: Literal["number", "percent"] | None = None,
        decimals: int | None = None,
        thousands: bool | None = None,
        content: Literal["value", "series", "both"] | None = None,
        text: str | None = None,
        label_column: Hashable | None = None,
        color: ColorType | None = None,
        fontsize: float | None = None,
        fontweight: str | int | None = None,
        spacing: float | None = None,
        offset: tuple[float, float] | None = None,
    ) -> Self:
        """Add text labels to selected data in the chart.

        Choose values, series names, or your own text for line points.
        Call add_data() first. Values retain their fractional precision unless
        decimals is supplied. Labels inherit the point's highlighted color or
        the line's color, and are positioned automatically.
        Adding labels does not highlight the points. Later calls update only
        supplied, non-None options; other label settings stay unchanged.
        The defaults below apply to newly labeled points.

        Examples:
            chart.label(at=["Q2", "Q4"], format="percent", decimals=1)
            chart.label(at=["Q4"], content="both", thousands=True, fontsize=11)

        Args:
            at: X-values to label, such as ["Q2", "Q4"]. None labels every point.
                Pass a non-empty collection, not a single string. For the first
                and last points, use df[x].iloc[[0, -1]].
            y: Y-column name or list of names. None selects all added lines,
                not just highlighted ones. Use column names, not legend labels.
            format: "number" (default) or "percent". Percent turns 0.88 into 88%;
                it does not guess whether your data is already a percentage.
                None uses number formatting. Axis ticks are unaffected.
            decimals: Decimal places, a whole number zero or greater.
                None preserves the value's precision, trimming trailing zeros.
            thousands: Add thousands separators, such as 1,250.
                None defaults to False.
            content: "value", "series", or "both" (for example "Actual: 180").
                Names come from the label passed to add_data(), falling back to
                the column name. None shows values unless text or label_column
                chooses other content.
            text: Your own template, such as "{series}: {value}".
                Supports {series}, {value}, and {label}; {label} requires
                label_column. None uses content, label_column, or values.
            label_column: Column containing text for {label}. With no text or
                content, labels show this column instead of plotted values.
                None uses no extra column.
            color: Text color. None inherits a highlighted point's color,
                otherwise the line's color. Explicit label colors always win.
            fontsize: Text size in points, greater than zero.
                None uses the theme's tick-label size.
            fontweight: "normal", "bold", or another Matplotlib font weight.
                None defaults to "normal". The theme supplies the font family.
            spacing: Gap from the point/marker in points, zero or greater.
                None defaults to 6. Automatic placement may use more space.
                Ignored when offset is set.
            offset: (x, y) distance from the point in points. Positive values move
                right/up; negative values move left/down. None places labels
                automatically, trying to avoid lines.

        Formatting:
            Use format, decimals, and thousands for everyday number formatting.
            Choose content or text, not both. Values use the same formatting
            inside text as on their own. Advanced templates such as
            "{value:+.1f}" are alternatives to format, decimals, and thousands;
            do not supply both in one call. A new custom numeric template replaces
            earlier number options. To switch back, supply text with a plain
            {value}, or choose a content preset, with the regular number options.

        Notes:
            Selected x-values must exist in every chosen line. Missing data and
            missing captions used by the text are skipped.
            Labels can still overlap each other or extend beyond the axes.
            Use offset or limit() to adjust crowded charts.

        Returns:
            This chart for method chaining.

        Raises:
            ValueError: Data has not been added, a selection/column is invalid,
                formatting options conflict, or an appearance option is invalid.
        """
        selected = self._select_series(y, "y")
        request = _LabelRequest(
            observations=self._normalize_observations(at, "at"),
            format=format,
            decimals=decimals,
            thousands=thousands,
            content=content,
            text=text,
            label_column=label_column,
            color=color,
            fontsize=fontsize,
            fontweight=fontweight,
            spacing=spacing,
            offset=offset,
        )
        self._add_label_request(selected, request)
        return self

    def _resolve_highlights(
        self,
        item: Series,
    ) -> tuple[dict[str, Any], dict[int, _HighlightStyle]]:
        style = dict(item.style, color=item.color)
        if any(request.observations is None for request in item.highlights):
            style["color"] = self.theme.highlight_color
        points: dict[int, _HighlightStyle] = {}
        for request in item.highlights:
            rows = self._observation_rows(item, request.observations)
            if request.observations is None:
                for key, value in request.style.items():
                    if key == "markerbordercolor":
                        name = "markeredgecolor"
                    elif key == "markerborderwidth":
                        name = "markeredgewidth"
                    elif key == "opacity":
                        name = "alpha"
                    else:
                        name = key
                    style[name] = value
            else:
                for row in rows:
                    points.setdefault(
                        row, {"color": self.theme.highlight_color}
                    ).update(request.style)
        return style, points

    def _draw_highlighted_points(
        self,
        item: Series,
        line_style: dict[str, Any],
        points: dict[int, _HighlightStyle],
    ) -> None:
        for row, overrides in points.items():
            x = item.df[item.x].iloc[row]
            y = item.df[item.y].iloc[row]
            if pd.isna(x) or pd.isna(y):
                continue
            plotted = self.frame.ax.plot(
                [x],
                [y],
                linestyle="none",
                marker=overrides.get("marker", line_style["marker"] or "o"),
                markersize=overrides.get("markersize", line_style["markersize"]),
                color=overrides.get("color", line_style["color"]),
                markeredgecolor=overrides.get(
                    "markerbordercolor", line_style.get("markeredgecolor")
                ),
                markeredgewidth=overrides.get(
                    "markerborderwidth", line_style.get("markeredgewidth")
                ),
                alpha=overrides.get("opacity", line_style["alpha"]),
                zorder=3,
                clip_on=False,
            )
            self._mark_artists.extend(plotted)

    @staticmethod
    def _label_offset(request: _LabelRequest) -> tuple[tuple[float, float], str]:
        offset = request.offset if request.offset is not None else (request.effective_spacing, 0)
        return offset, "right" if offset[0] < 0 else "left"

    def _draw_labels(
        self,
        item: Series,
        line_style: dict[str, Any],
        points: dict[int, _HighlightStyle],
        labels: dict[int, _LabelRequest],
    ) -> None:
        for row, request in labels.items():
            content = self._format_label(item, row, request)
            x = item.df[item.x].iloc[row]
            y = item.df[item.y].iloc[row]
            if content is None or pd.isna(x):
                continue
            offset, alignment = self._label_offset(request)
            point_style = points.get(row, {})
            artist = self.frame.ax.annotate(
                content,
                xy=(x, y),
                xytext=offset,
                textcoords="offset points",
                ha=alignment,
                va="center",
                clip_on=False,
                **self._stylist.label_style(
                    color=(
                        point_style.get("color", line_style["color"])
                        if request.color is None else request.color
                    ),
                    fontsize=request.fontsize,
                    fontweight=request.fontweight,
                ),
            )
            self._mark_artists.append(artist)
            if request.offset is None:
                marker = point_style.get("marker", line_style["marker"])
                if row in points and not marker:
                    marker = "o"
                marker_size = point_style.get("markersize", line_style["markersize"])
                if marker in (None, "", " ", "None", "none"):
                    marker_size = 0
                self._automatic_labels.append(
                    (artist, request.effective_spacing + marker_size / 2)
                )

    def _position_labels(self) -> None:
        """Try four directions, increasing clearance when nearby positions collide."""
        ax = self.frame.ax
        renderer = self.frame.fig._get_renderer()
        lines = [
            (
                line.get_transform().transform_path(line.get_path()),
                renderer.points_to_pixels(line.get_linewidth() / 2),
            )
            for line in ax.lines
            if line.get_visible() and line.get_alpha() != 0
        ]
        for label, gap in self._automatic_labels:
            text_height = label.get_window_extent(renderer).height
            height_points = text_height / renderer.points_to_pixels(1)
            best = ((0, gap), "center", "bottom")
            best_score = (len(lines) + 1, True)
            for distance in (gap, gap + height_points, gap + 2 * height_points):
                candidates = [
                    ((0, distance), "center", "bottom"),
                    ((0, -distance), "center", "top"),
                    ((distance, 0), "left", "center"),
                    ((-distance, 0), "right", "center"),
                ]
                for offset, horizontal, vertical in candidates:
                    label.set_position(offset)
                    label.set_horizontalalignment(horizontal)
                    label.set_verticalalignment(vertical)
                    bounds = label.get_window_extent(renderer)
                    intersections = sum(
                        path.intersects_bbox(bounds.padded(stroke), filled=False)
                        for path, stroke in lines
                    )
                    outside = not (
                        ax.bbox.contains(bounds.x0, bounds.y0)
                        and ax.bbox.contains(bounds.x1, bounds.y1)
                    )
                    score = (intersections, outside)
                    if score < best_score:
                        best = (offset, horizontal, vertical)
                        best_score = score
                    if score == (0, False):
                        break
                if best_score == (0, False):
                    break
            offset, horizontal, vertical = best
            label.set_position(offset)
            label.set_horizontalalignment(horizontal)
            label.set_verticalalignment(vertical)

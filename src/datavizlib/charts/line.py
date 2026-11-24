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
        edgecolor: ColorType | None = None,
        edgewidth: float | None = None,
        alpha: float | None = None,
    ) -> Self:
        """Style whole series or selected points, leaving other data unchanged.

        Select series by y-column key (or a list of keys). Without at,
        style the whole line; otherwise style independent markers only.
        Point selection cannot change line segments: use edgewidth for marker
        borders, not linewidth. Marker sizes and widths are in points.

        Only supplied properties change. With no styling arguments, use the
        theme highlight color. Repeated point selections merge their supplied
        properties. Whole-line styles and point overrides remain independent.
        Unknown selections/invalid styles raise ValueError before any changes.
        Missing x/y observations are omitted when drawing markers and labels.
        """
        selected = self._select_series(y, "y")
        selection = self._normalize_observations(at, "at")
        if at is not None and (
            linewidth is not None or linestyle is not None
        ):
            raise ValueError(
                "Selected points cannot style line segments; use edgewidth for marker borders."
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
        if edgecolor is not None:
            style["edgecolor"] = edgecolor
        if edgewidth is not None:
            style["edgewidth"] = edgewidth
        if alpha is not None:
            style["alpha"] = alpha
        if not style:
            style["color"] = self.theme.highlight_color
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
        fmt: str | None = None,
        text: str | None = None,
        label_column: Hashable | None = None,
        color: ColorType | None = None,
        fontsize: float | None = None,
        fontweight: str | int | None = None,
        padding: float = 6,
        offset: tuple[float, float] | None = None,
    ) -> Self:
        """Label observations at selected x-values, or all points when at is omitted.

        format selects 'number' or 'percent' (ratios scaled by 100); decimals
        defaults to 0 and thousands to False. content selects 'value', 'series',
        or 'both'. Without these options, existing fmt/text behavior is unchanged.
        text can combine friendly formatting with {series}, {value}, and {label}.
        With friendly options, use {value} without an additional format spec.
        Advanced fmt cannot be combined with friendly options.

        fmt formats values (default '{:.0f}'); alternatively text accepts
        {series}, {value}, and {label}, with format specs. Series names use the
        legend label or y-column key. label_column supplies {label}; by itself
        it labels that column's content. Missing plotted/label values are skipped.
        Text inherits series color and theme typography unless overridden.
        Without offset, labels automatically try nearby positions clear of drawn
        lines, preferring positions inside the axes. padding is the gap from the
        point/marker in points. Explicit offset bypasses automatic placement;
        a negative x-offset places text to the left.
        This is local placement, not a global label-collision solver.
        Later calls replace earlier labels on overlapping observations.
        Invalid selections, formats, or settings raise ValueError atomically.
        """
        selected = self._select_series(y, "y")
        text, value_format = self._label_options(
            format=format,
            decimals=decimals,
            thousands=thousands,
            content=content,
            fmt=fmt,
            text=text,
        )
        if label_column is not None and fmt is None and text is None:
            text = "{label}"
        request = _LabelRequest(
            observations=self._normalize_observations(at, "at"),
            fmt=fmt,
            text=text,
            label_column=label_column,
            color=color,
            fontsize=fontsize,
            fontweight=fontweight,
            padding=padding,
            offset=offset,
            value_format=value_format,
        )
        self._validate_label(request)
        for item in selected:
            for row in self._observation_rows(item, request.observations):
                self._format_label(item, row, request)
        for item in selected:
            item.labels.append(request)
        return self

    def _resolve_highlights(
        self,
        item: Series,
    ) -> tuple[dict[str, Any], dict[int, _HighlightStyle]]:
        style = dict(item.style, color=item.color)
        points: dict[int, _HighlightStyle] = {}
        for request in item.highlights:
            rows = self._observation_rows(item, request.observations)
            if request.observations is None:
                for key, value in request.style.items():
                    if key == "edgecolor":
                        name = "markeredgecolor"
                    elif key == "edgewidth":
                        name = "markeredgewidth"
                    else:
                        name = key
                    style[name] = value
            else:
                for row in rows:
                    points.setdefault(row, {}).update(request.style)
        return style, points

    def _resolve_labels(self, item: Series) -> dict[int, _LabelRequest]:
        labels: dict[int, _LabelRequest] = {}
        for request in item.labels:
            for row in self._observation_rows(item, request.observations):
                labels[row] = request
        return labels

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
                markeredgecolor=overrides.get("edgecolor", line_style.get("markeredgecolor")),
                markeredgewidth=overrides.get("edgewidth", line_style.get("markeredgewidth")),
                alpha=overrides.get("alpha", line_style["alpha"]),
                zorder=3,
                clip_on=False,
            )
            self._mark_artists.extend(plotted)

    @staticmethod
    def _label_offset(request: _LabelRequest) -> tuple[tuple[float, float], str]:
        offset = request.offset if request.offset is not None else (request.padding, 0)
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
            artist = self.frame.ax.annotate(
                content,
                xy=(x, y),
                xytext=offset,
                textcoords="offset points",
                ha=alignment,
                va="center",
                clip_on=False,
                **self._stylist.label_style(
                    color=line_style["color"] if request.color is None else request.color,
                    fontsize=request.fontsize,
                    fontweight=request.fontweight,
                ),
            )
            self._mark_artists.append(artist)
            if request.offset is None:
                point_style = points.get(row, {})
                marker = point_style.get("marker", line_style["marker"])
                if row in points and not marker:
                    marker = "o"
                marker_size = point_style.get("markersize", line_style["markersize"])
                if marker in (None, "", " ", "None", "none"):
                    marker_size = 0
                self._automatic_labels.append((artist, request.padding + marker_size / 2))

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

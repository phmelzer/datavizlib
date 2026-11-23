"""
LineChart - a Chart that draws lines, for time series or continuous data.

Supports per-line styling, end-of-line value labels, and emphasized points.
"""

from collections.abc import Iterable
from typing import Self

from pandas import DataFrame

from datavizlib.chart import Chart
from datavizlib.charts.series import Series, require_xy_columns, resolve_color


class LineChart(Chart):
    """Line chart implementation for visualizing time series or continuous data."""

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

        ax = self.frame.ax
        has_labels = any(item.label for item in self.series)

        for item in self.series:
            plotted = ax.plot(
                item.df[item.x],
                item.df[item.y],
                color=item.color,
                linestyle=item.style["linestyle"],
                linewidth=item.style["linewidth"],
                marker=item.style["marker"],
                markersize=item.style["markersize"],
                alpha=item.style["alpha"],
                label=item.label,
                clip_on=self._clip_on,
            )
            self._mark_artists.extend(plotted)

        if self._show_legend_if_labeled and has_labels:
            ax.legend(loc="best", frameon=False)

    def format_numbers(
        self,
        x: str | None = None,
        y: str | None = None,
        *,
        x_divide_by: float | None = None,
        y_divide_by: float | None = None,
    ) -> Self:
        """
        Format tick labels on the x and/or y axes. Applied when the Chart is drawn.

        Args:
            x (str, optional): Format string for x tick labels, e.g. "{:,.0f}"
                or "{:.0f}k". Optional.
            y (str, optional): Format string for y tick labels, e.g. "{:,.0f}"
                or "{:.0f}k". Optional.
            x_divide_by (float, optional): Positive finite divisor applied to
                displayed x tick values before formatting (e.g. 1_000 for
                thousands). When scaled, zero displays as "0". Optional.
            y_divide_by (float, optional): Positive finite divisor applied to
                displayed y tick values before formatting (e.g. 1_000 for
                thousands). When scaled, zero displays as "0". Optional.

        Returns:
            LineChart: self, for method chaining.

        Raises:
            ValueError: If a format string is invalid, a divisor is not a
                positive finite number, or a divisor is given without a format
                string for that axis.
        """
        x_format = self._build_number_formatter(
            x, divide_by=x_divide_by, axis_name="x"
        )
        y_format = self._build_number_formatter(
            y, divide_by=y_divide_by, axis_name="y"
        )
        if x_format is not None:
            self._x_format = x_format
        if y_format is not None:
            self._y_format = y_format
        return self

    def label_ends(self, fmt: str = "{:.0f}") -> Self:
        """
        Label the last value of each line. Applied when the Chart is drawn.

        Args:
            fmt (str): str.format template for the value (default: "{:.0f}").

        Returns:
            LineChart: self, for method chaining.
        """
        self._end_label_fmt = fmt
        return self

    def mark_points(self, at: Iterable | None = None) -> Self:
        """
        Emphasize selected points. Applied when the Chart is drawn.

        Args:
            at (Iterable, optional): x values to mark. If omitted, marks the
                last point of each Series.

        Returns:
            LineChart: self, for method chaining.
        """
        self._mark_at = "ends" if at is None else list(at)
        return self

    def _apply_finish(self) -> None:
        """Apply the base finishing steps, then end labels and marked points if requested."""
        super()._apply_finish()
        if self._end_label_fmt is not None:
            self._draw_end_labels()
        if self._mark_at is not None:
            self._draw_marked_points()

    def _draw_end_labels(self) -> None:
        """Annotate the last value of each Series, in the Series color."""
        ax = self.frame.ax
        for item in self.series:
            x = item.df[item.x].iloc[-1]
            y = item.df[item.y].iloc[-1]
            artist = ax.annotate(
                self._end_label_fmt.format(y),
                xy=(x, y),
                xytext=(6, 0),
                textcoords="offset points",
                color=item.color if isinstance(item.color, str) else None,
                fontfamily=self.theme.font_family,
                fontsize=self.theme.tick_label_size,
                va="center",
                clip_on=False,
            )
            self._mark_artists.append(artist)

    def _draw_marked_points(self) -> None:
        """Scatter emphasized points: the last point of each Series, or those at the chosen x values."""
        ax = self.frame.ax
        for item in self.series:
            x_col = item.df[item.x]
            y_col = item.df[item.y]
            if self._mark_at == "ends":
                xs = [x_col.iloc[-1]]
                ys = [y_col.iloc[-1]]
            else:
                mask = x_col.isin(self._mark_at)
                xs = x_col[mask].tolist()
                ys = y_col[mask].tolist()
            if not xs:
                continue
            color = item.color if isinstance(item.color, str) else None
            collection = ax.scatter(
                xs, ys, s=40, zorder=3, clip_on=False, color=color
            )
            self._mark_artists.append(collection)

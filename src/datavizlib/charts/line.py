from datavizlib.chart import Chart
from datavizlib.charts.series import Series, require_xy_columns, resolve_color


class LineChart(Chart):
    """Line chart implementation for visualizing time series or continuous data."""

    def add_data(
        self,
        df,
        x,
        y,
        linestyle="solid",
        color=None,
        linewidth=2,
        marker=None,
        markersize=6,
        alpha=1.0,
        label=None,
    ):
        """
        Add a line to the chart.

        Colour is chosen here and kept for later drawing.

        Args:
            df: pandas DataFrame containing the data
            x: column name for x-axis
            y: column name for y-axis
            linestyle: line style - "solid", "dashed", "dotted", "dashdot" (default: "solid")
            color: hex color code (e.g., "#FF0000") or None to take the next color
                from the Theme palette (default: None)
            linewidth: line thickness in points (default: 2)
            marker: marker style - "o" (circle), "s" (square), "^" (triangle), "D" (diamond),
                   "*" (star), "x" (X), "+" (plus), None (no marker) (default: None)
            markersize: size of markers in points (default: 6)
            alpha: transparency from 0.0 (invisible) to 1.0 (opaque) (default: 1.0)
            label: label for legend (default: None, no legend entry)

        Returns:
            self for method chaining

        Raises:
            ValueError: if df is not a DataFrame or missing required columns
        """
        require_xy_columns(df, x, y)
        color = resolve_color(color, self._stylist.color_palette, len(self.series))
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

    def _draw_marks(self):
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

    def label_ends(self, fmt="{:.0f}"):
        """Label the last value of each line. Applied when the Chart is drawn."""
        self._end_label_fmt = fmt
        return self

    def mark_points(self, at=None):
        """
        Emphasize selected points.

        at: x values to mark. If omitted, marks the last point of each Series.
        """
        self._mark_at = "ends" if at is None else list(at)
        return self

    def _apply_finish(self):
        super()._apply_finish()
        if self._end_label_fmt is not None:
            self._draw_end_labels()
        if self._mark_at is not None:
            self._draw_marked_points()

    def _draw_end_labels(self):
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
                va="center",
                clip_on=False,
            )
            self._mark_artists.append(artist)

    def _draw_marked_points(self):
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

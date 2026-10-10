from datavizlib.chart import Chart
from datavizlib.charts.series import Series, require_xy_columns, resolve_color


def cap_group_width(width=0.8):
    """Total width of one category group, capped so groups do not overlap."""
    return min(0.9, width)


def grouped_bar_positions(n_categories, n_series, width=0.8, inner_gap=0.02):
    """
    Return (centers_per_series, bar_width, category_centers).

    centers_per_series is a list of n_series lists, each n_categories long.
    """
    category_centers = list(range(n_categories))
    group_width = cap_group_width(width)
    gap = float(inner_gap) * group_width
    total_gap = gap * max(0, n_series - 1)
    if total_gap >= group_width:
        gap = 0.0
        total_gap = 0.0
    bar_width = (group_width - total_gap) / n_series
    base = [c - group_width / 2 + bar_width / 2 for c in category_centers]
    centers = [
        [b + idx * (bar_width + gap) for b in base] for idx in range(n_series)
    ]
    return centers, bar_width, category_centers


def stacked_bar_offsets(series_values):
    """
    Return start offsets (bottom or left) for each series.

    series_values is a list of series, each a list of category values.
    """
    n_categories = len(series_values[0]) if series_values else 0
    running = [0] * n_categories
    offsets = []
    for values in series_values:
        offsets.append(list(running))
        running = [total + value for total, value in zip(running, values)]
    return offsets


class BarChart(Chart):
    """Bar chart implementation for grouped and categorical bar charts."""

    def __init__(
        self,
        title=None,
        x_label=None,
        y_label=None,
        footnote=None,
        subtitle=None,
        *,
        look="explain",
        stacked=False,
        orientation="vertical",
        width=0.8,
        inner_gap=0.02,
        show_legend=True,
        bar_style="fill",
    ):
        super().__init__(
            title, x_label, y_label, footnote, subtitle, look=look
        )
        if orientation not in ("vertical", "horizontal"):
            raise ValueError("orientation must be 'vertical' or 'horizontal'")
        if bar_style not in ("fill", "outline"):
            raise ValueError("bar_style must be 'fill' or 'outline'")
        self.stacked = stacked
        self.orientation = orientation
        self.width = width
        self.inner_gap = inner_gap
        self.show_legend = show_legend
        self.bar_style = bar_style
        self._containers = []

    def add_data(self, df, x, y, label=None, color=None, alpha=1.0):
        """
        Add a bar series to the chart.

        Colour is chosen here and kept for later drawing.

        Args:
            df: pandas DataFrame containing the data
            x: column name for x categories
            y: column name for bar values
            label: label for the series (default: None, no legend entry)
            color: a single color, a list of colors with one per row of df, or
                None to take the next color from the Theme palette (default: None)
            alpha: transparency from 0.0 (invisible) to 1.0 (opaque) (default: 1.0)

        Returns:
            self for method chaining
        """
        require_xy_columns(df, x, y)
        color = resolve_color(
            color, self._stylist.color_palette, len(self.series), n_rows=len(df)
        )
        self.series.append(
            Series(df, x, y, color, label=label, alpha=alpha)
        )
        return self

    def _clear_marks(self):
        super()._clear_marks()
        for container in self._containers:
            if container in self.frame.ax.containers:
                self.frame.ax.containers.remove(container)
        self._containers = []

    def outline_bars(self):
        """Draw bars as outlines instead of filled marks."""
        self.bar_style = "outline"
        return self

    def label_values(self, fmt="{:.0f}"):
        """Label each bar with its value. Applied when the Chart is drawn."""
        self._value_label_fmt = fmt
        return self

    def _track(self, container):
        self._containers.append(container)
        self._mark_artists.extend(container)

    def _bar_kwargs(self, item):
        kwargs = {
            "label": item.label,
            "alpha": item.style["alpha"],
            "clip_on": self._clip_on,
        }
        if self.bar_style == "outline":
            kwargs["facecolor"] = "none"
            kwargs["edgecolor"] = item.color
            kwargs["linewidth"] = 1.5
        else:
            kwargs["color"] = item.color
        return kwargs

    def _shared_categories(self):
        sequences = [item.df[item.x].tolist() for item in self.series]
        first = sequences[0]
        if any(set(seq) != set(first) for seq in sequences):
            raise ValueError(
                "All bar series must share the same x categories and order."
            )
        if self._category_order is not None:
            return list(self._category_order)
        if any(seq != first for seq in sequences):
            raise ValueError(
                "All bar series must share the same x categories and order."
            )
        return first

    def _values_in_order(self, item, categories):
        by_category = dict(zip(item.df[item.x].tolist(), item.df[item.y].tolist()))
        return [by_category[category] for category in categories]

    def _draw_marks(self):
        if not self.series:
            raise ValueError("No data added. Call add_data() first.")

        ax = self.frame.ax
        x_values = self._shared_categories()
        x = list(range(len(x_values)))
        values = [self._values_in_order(item, x_values) for item in self.series]

        if self.stacked:
            bar_width = cap_group_width(self.width)
            offsets = stacked_bar_offsets(values)
            if self.orientation == "vertical":
                for item, y_data, bottom in zip(self.series, values, offsets):
                    container = ax.bar(
                        x,
                        y_data,
                        bar_width,
                        bottom=bottom,
                        **self._bar_kwargs(item),
                    )
                    self._track(container)
                ax.set_xticks(x)
                ax.set_xticklabels(x_values)
            else:
                for item, x_data, left in zip(self.series, values, offsets):
                    container = ax.barh(
                        x,
                        x_data,
                        bar_width,
                        left=left,
                        **self._bar_kwargs(item),
                    )
                    self._track(container)
                ax.set_yticks(x)
                ax.set_yticklabels(x_values)
        else:
            centers, bar_width, _category_centers = grouped_bar_positions(
                n_categories=len(x_values),
                n_series=len(self.series),
                width=self.width,
                inner_gap=self.inner_gap,
            )
            for item, y_data, series_offsets in zip(self.series, values, centers):
                if self.orientation == "vertical":
                    container = ax.bar(
                        series_offsets,
                        y_data,
                        bar_width,
                        **self._bar_kwargs(item),
                    )
                else:
                    container = ax.barh(
                        series_offsets,
                        y_data,
                        bar_width,
                        **self._bar_kwargs(item),
                    )
                self._track(container)

            if self.orientation == "vertical":
                ax.set_xticks(x)
                ax.set_xticklabels(x_values)
            else:
                ax.set_yticks(x)
                ax.set_yticklabels(x_values)

        if self.show_legend and any(item.label for item in self.series):
            ax.legend(loc="best", frameon=False)

    def _apply_finish(self):
        super()._apply_finish()
        if self._value_label_fmt is None:
            return
        ax = self.frame.ax
        fmt = self._value_label_fmt
        for container in self._containers:
            for patch in container:
                height = patch.get_height()
                width = patch.get_width()
                x = patch.get_x()
                y = patch.get_y()
                if self.orientation == "vertical":
                    text = ax.annotate(
                        fmt.format(height),
                        xy=(x + width / 2, y + height),
                        xytext=(0, 4),
                        textcoords="offset points",
                        ha="center",
                        va="bottom",
                        clip_on=False,
                    )
                else:
                    text = ax.annotate(
                        fmt.format(width),
                        xy=(x + width, y + height / 2),
                        xytext=(4, 0),
                        textcoords="offset points",
                        ha="left",
                        va="center",
                        clip_on=False,
                    )
                self._mark_artists.append(text)

from datavizlib.bar_layout import cap_group_width, grouped_bar_positions, stacked_bar_offsets
from datavizlib.charts.base import BaseChart
from datavizlib.series import Series, require_xy_columns, resolve_color


class BarChart(BaseChart):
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

    def add_data(self, df, x, y, label=None, color=None, alpha=1.0):
        """
        Add a bar series to the chart.

        Colour is chosen here and kept for later drawing.

        Returns:
            self for method chaining
        """
        require_xy_columns(df, x, y)
        color = resolve_color(color, self.color_palette, len(self.series), n_rows=len(df))
        self.series.append(
            Series(df, x, y, color, label=label, alpha=alpha)
        )
        return self

    def outline_bars(self):
        """Draw bars as outlines instead of filled marks."""
        self.bar_style = "outline"
        return self

    def label_values(self, fmt="{:.0f}"):
        """Label each bar with its value. Applied when the Chart is drawn."""
        self._value_label_fmt = fmt
        return self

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

        x_values = self._shared_categories()
        x = list(range(len(x_values)))
        values = [self._values_in_order(item, x_values) for item in self.series]

        if self.stacked:
            bar_width = cap_group_width(self.width)
            offsets = stacked_bar_offsets(values)
            if self.orientation == "vertical":
                for item, y_data, bottom in zip(self.series, values, offsets):
                    container = self.ax.bar(
                        x,
                        y_data,
                        bar_width,
                        bottom=bottom,
                        **self._bar_kwargs(item),
                    )
                    self._mark_artists.extend(container)
                self.ax.set_xticks(x)
                self.ax.set_xticklabels(x_values)
            else:
                for item, x_data, left in zip(self.series, values, offsets):
                    container = self.ax.barh(
                        x,
                        x_data,
                        bar_width,
                        left=left,
                        **self._bar_kwargs(item),
                    )
                    self._mark_artists.extend(container)
                self.ax.set_yticks(x)
                self.ax.set_yticklabels(x_values)
        else:
            centers, bar_width, _category_centers = grouped_bar_positions(
                n_categories=len(x_values),
                n_series=len(self.series),
                width=self.width,
                inner_gap=self.inner_gap,
            )
            for item, y_data, series_offsets in zip(self.series, values, centers):
                if self.orientation == "vertical":
                    container = self.ax.bar(
                        series_offsets,
                        y_data,
                        bar_width,
                        **self._bar_kwargs(item),
                    )
                else:
                    container = self.ax.barh(
                        series_offsets,
                        y_data,
                        bar_width,
                        **self._bar_kwargs(item),
                    )
                self._mark_artists.extend(container)

            if self.orientation == "vertical":
                self.ax.set_xticks(x)
                self.ax.set_xticklabels(x_values)
            else:
                self.ax.set_yticks(x)
                self.ax.set_yticklabels(x_values)

        if self.show_legend and any(item.label for item in self.series):
            self.ax.legend(loc="best", frameon=False)

    def _apply_finish(self):
        super()._apply_finish()
        if self._value_label_fmt is None:
            return
        fmt = self._value_label_fmt
        for container in self.ax.containers:
            for patch in container:
                height = patch.get_height()
                width = patch.get_width()
                x = patch.get_x()
                y = patch.get_y()
                if self.orientation == "vertical":
                    text = self.ax.annotate(
                        fmt.format(height),
                        xy=(x + width / 2, y + height),
                        xytext=(0, 4),
                        textcoords="offset points",
                        ha="center",
                        va="bottom",
                        clip_on=False,
                    )
                else:
                    text = self.ax.annotate(
                        fmt.format(width),
                        xy=(x + width, y + height / 2),
                        xytext=(4, 0),
                        textcoords="offset points",
                        ha="left",
                        va="center",
                        clip_on=False,
                    )
                self._mark_artists.append(text)

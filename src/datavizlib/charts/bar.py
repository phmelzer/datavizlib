import numpy as np
import pandas as pd

from datavizlib.chart import Chart
from datavizlib.charts.series import Series, require_xy_columns, resolve_color


class BarChart(Chart):
    """Bar chart implementation for grouped and stacked categorical data."""

    def __init__(
        self,
        *,
        width=0.8,
        show_legend=True,
        inner_gap=0.02,
        stacked=False,
        orientation="vertical",
        **kwargs,
    ):
        """
        Initialize a bar chart with the same chrome and Looks as Chart.

        Args:
            width: total width of each category group, capped at 0.9
            show_legend: display a legend if series labels are provided
            inner_gap: gap between grouped bars as a fraction of group width;
                ignored for stacked bars and reset to zero if gaps fill the group
            stacked: stack series instead of grouping them
            orientation: "vertical" or "horizontal"
            **kwargs: shared Chart constructor arguments, such as title,
                subtitle, x_label, y_label, footnote, and look

        The explain Look requires a title, subtitle, and footnote. The explore
        Look requires no chrome. Axis labels always refer to the physical axes;
        add_data's x column holds categories in either orientation.
        """
        if orientation not in ("vertical", "horizontal"):
            raise ValueError("orientation must be 'vertical' or 'horizontal'")
        if not np.isfinite(width) or width <= 0:
            raise ValueError("width must be a positive finite number")
        if not np.isfinite(inner_gap) or inner_gap < 0:
            raise ValueError("inner_gap must be a non-negative finite number")

        super().__init__(**kwargs)
        self._width = min(0.9, width)
        self._show_legend = show_legend
        self._inner_gap = inner_gap
        self._stacked = stacked
        self._orientation = orientation

    def add_data(self, df, x, y, label=None, color=None, alpha=1.0):
        """
        Add a bar series and return self for method chaining.

        Args:
            df: pandas DataFrame containing the data
            x: column name for categories, including for horizontal bars
            y: column name for values
            label: optional legend label
            color: one color, a list matching the rows, or None for the next
                Theme palette color; chosen here and kept for later drawing
            alpha: transparency from 0.0 to 1.0

        All series must share the same categories and row order.
        """
        require_xy_columns(df, x, y)
        color = resolve_color(
            color, self._stylist.color_palette, len(self.series), n_rows=len(df)
        )
        self.series.append(
            Series(df, x, y, color, label=label, alpha=alpha)
        )
        return self

    def _draw_marks(self):
        if not self.series:
            raise ValueError("No data added. Call add_data() first.")

        first = self.series[0]
        categories = first.df[first.x].tolist()
        if any(item.df[item.x].tolist() != categories for item in self.series):
            raise ValueError(
                "All bar series must share the same x categories and order."
            )

        row_order = np.arange(len(categories))
        if self._category_order is not None:
            index = pd.Index(categories)
            requested = pd.Index(self._category_order)
            if not index.is_unique or not requested.is_unique:
                raise ValueError("Category ordering requires unique categories.")
            row_order = index.get_indexer(requested)
            if len(requested) != len(index) or (row_order < 0).any():
                raise ValueError(
                    "Category order must contain every category exactly once."
                )
            categories = list(self._category_order)

        ax = self.frame.ax
        positions = np.arange(len(categories))
        n_series = len(self.series)
        gap = self._inner_gap * self._width
        total_gap = gap * (n_series - 1)
        if total_gap >= self._width:
            gap = total_gap = 0.0
        bar_width = (
            self._width if self._stacked
            else (self._width - total_gap) / n_series
        )
        baseline = np.zeros(len(categories))

        for idx, item in enumerate(self.series):
            values = item.df[item.y].iloc[row_order].to_numpy()
            color = item.color
            if isinstance(color, list):
                color = [color[row] for row in row_order]
            offsets = (
                positions if self._stacked
                else positions - self._width / 2 + bar_width / 2
                + idx * (bar_width + gap)
            )
            style = dict(
                label=item.label,
                color=color,
                alpha=item.style["alpha"],
                clip_on=self._clip_on,
            )
            if self._orientation == "vertical":
                plotted = ax.bar(
                    offsets, values, bar_width, bottom=baseline, **style
                )
            else:
                plotted = ax.barh(
                    offsets, values, bar_width, left=baseline, **style
                )
            self._mark_artists.append(plotted)
            if self._stacked:
                baseline = baseline + values

        if self._orientation == "vertical":
            ax.set_xticks(positions, labels=categories)
        else:
            ax.set_yticks(positions, labels=categories)

        # Removed containers no longer contribute to the limits on a redraw.
        ax.relim()
        ax.autoscale_view()
        if self._show_legend and any(item.label for item in self.series):
            ax.legend(loc="best", frameon=False)

import numpy as np
import pandas as pd

from datavizlib.charts.base import BaseChart


class BarChart(BaseChart):
    """Bar chart implementation for grouped and categorical bar charts."""

    def __init__(self, title, x_label, y_label, footnote, subtitle=None):
        super().__init__(title, x_label, y_label, footnote, subtitle)
        self._bars = []

    def add_data(self, df, x, y, label=None, color=None, alpha=1.0):
        """
        Add a bar series to the chart.

        Args:
            df: pandas DataFrame containing the data
            x: column name for x categories
            y: column name for bar heights
            label: label for the series (optional)
            color: a single color or a list of colors matching the number of rows
            alpha: transparency from 0.0 to 1.0

        Returns:
            self for method chaining
        """

        if not isinstance(df, pd.DataFrame):
            raise ValueError("df must be a pandas DataFrame")

        if x not in df.columns:
            raise ValueError(f"Column '{x}' not found in DataFrame")
        if y not in df.columns:
            raise ValueError(f"Column '{y}' not found in DataFrame")

        if isinstance(color, list) and len(color) != len(df):
            raise ValueError(
                "color must be a single value or a list matching the number of rows"
            )

        self._bars.append(
            {
                "df": df,
                "x": x,
                "y": y,
                "label": label,
                "color": color,
                "alpha": alpha,
            }
        )

        return self

    def render(
        self,
        width=0.8,
        show_legend=True,
        inner_gap=0.02,
        stacked=False,
        orientation="vertical",
    ):
        """
        Render the bar chart and apply the shared base chart styling.

        Args:
            width: total width for each category group
            show_legend: whether to display a legend if labels are provided
            inner_gap: gap between bars in a group
            stacked: whether to stack the series instead of grouping them
            orientation: "vertical" or "horizontal"

        Returns:
            tuple: (Figure, Axes)
        """
        if orientation not in ("vertical", "horizontal"):
            raise ValueError("orientation must be 'vertical' or 'horizontal'")

        if not self._bars:
            raise ValueError("No data added. Call add_data() first.")

        x_values = self._bars[0]["df"][self._bars[0]["x"]].tolist()
        if any(bar["df"][bar["x"]].tolist() != x_values for bar in self._bars):
            raise ValueError(
                "All bar series must share the same x categories and order."
            )

        x = np.arange(len(x_values))
        group_width = min(0.9, width)

        if stacked:
            bar_width = group_width
            if orientation == "vertical":
                bottom = np.zeros(len(x))
                for idx, bar in enumerate(self._bars):
                    df = bar["df"]
                    y_data = np.array(df[bar["y"]].tolist())
                    color = (
                        bar["color"]
                        if bar["color"] is not None
                        else self._get_next_color(idx)
                    )
                    self.ax.bar(
                        x,
                        y_data,
                        bar_width,
                        bottom=bottom,
                        label=bar["label"],
                        color=color,
                        alpha=bar["alpha"],
                    )
                    bottom += y_data
                self.ax.set_xticks(x)
                self.ax.set_xticklabels(x_values)
            else:
                left = np.zeros(len(x))
                for idx, bar in enumerate(self._bars):
                    df = bar["df"]
                    x_data = np.array(df[bar["y"]].tolist())
                    color = (
                        bar["color"]
                        if bar["color"] is not None
                        else self._get_next_color(idx)
                    )
                    self.ax.barh(
                        x,
                        x_data,
                        bar_width,
                        left=left,
                        label=bar["label"],
                        color=color,
                        alpha=bar["alpha"],
                    )
                    left += x_data
                self.ax.set_yticks(x)
                self.ax.set_yticklabels(x_values)
        else:
            # inner_gap is a fraction of the group_width for each inter-bar gap
            gap = float(inner_gap) * group_width
            n_series = len(self._bars)
            if n_series <= 0:
                raise ValueError("No bar series to render")

            total_gap = gap * max(0, n_series - 1)
            # Ensure gaps do not exceed group width
            if total_gap >= group_width:
                gap = 0.0
                total_gap = 0.0

            bar_width = (group_width - total_gap) / n_series

            # Base offsets for each category; add per-series shift including gap
            base_offsets = x - group_width / 2 + bar_width / 2

            for idx, bar in enumerate(self._bars):
                df = bar["df"]
                y_data = df[bar["y"]].tolist()
                color = (
                    bar["color"]
                    if bar["color"] is not None
                    else self._get_next_color(idx)
                )

                series_offsets = base_offsets + idx * (bar_width + gap)

                if orientation == "vertical":
                    self.ax.bar(
                        series_offsets,
                        y_data,
                        bar_width,
                        label=bar["label"],
                        color=color,
                        alpha=bar["alpha"],
                    )
                else:
                    self.ax.barh(
                        series_offsets,
                        y_data,
                        bar_width,
                        label=bar["label"],
                        color=color,
                        alpha=bar["alpha"],
                    )

            if orientation == "vertical":
                self.ax.set_xticks(x)
                self.ax.set_xticklabels(x_values)
            else:
                self.ax.set_yticks(x)
                self.ax.set_yticklabels(x_values)

        if show_legend and any(bar["label"] for bar in self._bars):
            self.ax.legend(loc="best", frameon=False)

        return self.build()

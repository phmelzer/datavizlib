from datavizlib.charts.base import BaseChart
import pandas as pd


class LineChart(BaseChart):
    """Line chart implementation for visualizing time series or continuous data."""

    def __init__(self, title, x_label, y_label, footnote, subtitle=None):
        super().__init__(title, x_label, y_label, footnote, subtitle)

        self._lines = []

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

        Args:
            df: pandas DataFrame containing the data
            x: column name for x-axis
            y: column name for y-axis
            linestyle: line style - "solid", "dashed", "dotted", "dashdot" (default: "solid")
            color: hex color code (e.g., "#FF0000") or None to use palette color (default: None)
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

        if not isinstance(df, pd.DataFrame):
            raise ValueError("df must be a pandas DataFrame")

        if x not in df.columns:
            raise ValueError(f"Column '{x}' not found in DataFrame")
        if y not in df.columns:
            raise ValueError(f"Column '{y}' not found in DataFrame")

        if color is None:
            color = self._get_next_color(len(self._lines))

        self._lines.append(
            {
                "df": df,
                "x": x,
                "y": y,
                "linestyle": linestyle,
                "color": color,
                "linewidth": linewidth,
                "marker": marker,
                "markersize": markersize,
                "alpha": alpha,
                "label": label,
            }
        )

        return self

    def render(self):
        """
        Render the line chart with all added lines.

        Returns:
            tuple: (Figure, Axes)
        """
        if not self._lines:
            raise ValueError("No data added. Call add_data() first.")

        # Track if any lines have labels for legend
        has_labels = any(line.get("label") for line in self._lines)

        for line in self._lines:
            df = line["df"]
            x_col = line["x"]
            y_col = line["y"]
            linestyle = line["linestyle"]
            color = line["color"]
            linewidth = line["linewidth"]
            marker = line["marker"]
            markersize = line["markersize"]
            alpha = line["alpha"]
            label = line.get("label")

            x_data = df[x_col]
            y_data = df[y_col]

            self.ax.plot(
                x_data,
                y_data,
                color=color,
                linestyle=linestyle,
                linewidth=linewidth,
                marker=marker,
                markersize=markersize,
                alpha=alpha,
                label=label,
            )

        # Add legend if any lines have labels
        if has_labels:
            self.ax.legend(loc="best", frameon=False)

        return self.build()

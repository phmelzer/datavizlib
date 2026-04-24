from datavizlib.base import BaseChart


class LineChart(BaseChart):
    """Line chart implementation for visualizing time series or continuous data."""

    def __init__(self, title, x_label, y_label, footnote, subtitle=None):
        super().__init__(title, x_label, y_label, footnote, subtitle)

        # Data storage
        self._data = None
        self._x_column = None
        self._y_column = None

    def add_data(self, df, x, y):
        """
        Add data to the line chart.

        Args:
            df: pandas DataFrame containing the data
            x: column name for x-axis
            y: column name for y-axis

        Returns:
            self for method chaining

        Raises:
            ValueError: if df is not a DataFrame or missing required columns
        """
        import pandas as pd

        if not isinstance(df, pd.DataFrame):
            raise ValueError("df must be a pandas DataFrame")

        if x not in df.columns:
            raise ValueError(f"Column '{x}' not found in DataFrame")
        if y not in df.columns:
            raise ValueError(f"Column '{y}' not found in DataFrame")

        self._data = df
        self._x_column = x
        self._y_column = y

        return self

    def render(self):
        """
        Render the line chart.

        Returns:
            tuple: (Figure, Axes)
        """
        if self._data is None:
            raise ValueError("No data added. Call add_data() first.")

        x_data = self._data[self._x_column]
        y_data = self._data[self._y_column]

        # Plot line with first color from palette
        color = self._get_next_color(0)
        self.ax.plot(
            x_data,
            y_data,
            color=color,
            linewidth=2,
            marker="o",
            markersize=4,
        )

        return self.fig, self.ax

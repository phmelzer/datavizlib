import numpy as np
import pandas as pd
from matplotlib.colors import is_color_like

from datavizlib.chart import Chart
from datavizlib.charts.series import Series, require_xy_columns, resolve_color


class BarChart(Chart):
    """Bar chart implementation for grouped and stacked categorical data."""

    def __init__(
        self,
        *,
        title=None,
        footnote=None,
        subtitle=None,
        look="explain",
        show_legend_if_labeled=True,
        category_label=None,
        value_label=None,
        group_width=0.8,
        inner_gap=0.02,
        stacked=False,
        orientation="vertical",
    ):
        """
        Initialize a bar chart with the same chrome and Looks as Chart.

        Args:
            title: chart title, required for the explain Look
            footnote: source or context note, required for the explain Look
            subtitle: supporting chart text, required for the explain Look
            look: "explain" (default) or "explore"
            show_legend_if_labeled: display a legend if series labels are provided
            category_label: category-axis label, placed according to orientation
            value_label: numeric-axis label, placed according to orientation
            group_width: finite total width of each category group, greater
                than 0 and at most 1.0
            inner_gap: gap between grouped bars as a fraction of group width;
                ignored for stacked bars; gaps must leave room for positive-width bars
            stacked: stack series instead of grouping them
            orientation: "vertical" or "horizontal"

        The explain Look requires a title, subtitle, and footnote. The explore
        Look requires no chrome. Category and value settings keep their meaning
        in either orientation.
        """
        self._validate_inputs(orientation, group_width, inner_gap, stacked)

        x_label, y_label = (
            (category_label, value_label)
            if orientation == "vertical"
            else (value_label, category_label)
        )
        super().__init__(
            title=title,
            x_label=x_label,
            y_label=y_label,
            footnote=footnote,
            subtitle=subtitle,
            look=look,
            show_legend_if_labeled=show_legend_if_labeled,
        )
        self._group_width = group_width
        self._inner_gap = inner_gap
        self._stacked = stacked
        self._orientation = orientation

    def _validate_inputs(self, orientation, group_width, inner_gap, stacked):
        """Validate bar chart configuration arguments."""
        if orientation not in ("vertical", "horizontal"):
            raise ValueError("orientation must be 'vertical' or 'horizontal'")
        if not self._is_finite_number(group_width) or not 0 < group_width <= 1.0:
            raise ValueError(
                "group_width must be a finite number greater than 0 and at most 1.0"
            )
        if not self._is_finite_number(inner_gap) or inner_gap < 0:
            raise ValueError("inner_gap must be a non-negative finite number")
        if not isinstance(stacked, bool):
            raise ValueError("stacked must be a boolean")

    def add_data(self, df, category, value, label=None, color=None, alpha=1.0):
        """
        Add a bar series and return self for method chaining.

        Args:
            df: pandas DataFrame containing the data
            category: column name for categories
            value: column name for numeric values
            label: optional legend label
            color: one color, a list matching the rows, or None for the next
                Theme palette color; chosen here and kept for later drawing
            alpha: transparency from 0.0 to 1.0

        Data must be non-empty, with unique non-missing categories and finite
        real numeric values. All series must share the same categories and row
        order. DataFrames are retained by reference and revalidated when drawn.
        """
        self._validate_data(df, category, value)
        if self.series:
            first = self.series[0]
            if df[category].tolist() != first.df[first.x].tolist():
                raise ValueError(
                    "All bar series must share the same categories and order."
                )
        if not self._is_finite_number(alpha) or not 0 <= alpha <= 1:
            raise ValueError("alpha must be a finite number between 0 and 1")
        color = resolve_color(
            color, self._stylist.color_palette, len(self.series), n_rows=len(df)
        )
        if isinstance(color, list):
            if not all(is_color_like(entry) for entry in color):
                raise ValueError("Every per-bar color must be a valid matplotlib color.")
            color = list(color)
        elif not is_color_like(color):
            raise ValueError("color must be a valid matplotlib color")
        self.series.append(Series(df, category, value, color, label=label, alpha=alpha))
        return self

    def limit(self, x=None, y=None, *, value=None):
        """Set numeric-axis limits with value=(min, max), in either orientation."""
        if x is not None or y is not None:
            raise ValueError("Use limit(value=...) instead of x or y for BarChart.")
        if value is not None:
            value = self._validate_limit(value, "value")
        if self._orientation == "vertical":
            return super().limit(y=value)
        return super().limit(x=value)

    def format_numbers(self, x=None, y=None, *, value=None):
        """Format numeric-axis ticks with value='{:,.0f}', in either orientation."""
        if x is not None or y is not None:
            raise ValueError(
                "Use format_numbers(value=...) instead of x or y for BarChart."
            )
        if value is not None:
            if not isinstance(value, str) or not value:
                raise ValueError("value format must be a non-empty format string.")
            try:
                self._stylist.tick_formatter(value)(1234.5, 0)
            except (ValueError, TypeError, KeyError, IndexError) as error:
                raise ValueError(f"Invalid value number format: {value!r}.") from error
        if self._orientation == "vertical":
            return super().format_numbers(y=value)
        return super().format_numbers(x=value)

    def highlight(self, categories, *, color, value=None):
        """
        Recolor selected bars in already-added series and return self.

        categories: iterable of category values to highlight.
        color: one matplotlib color applied to the selected bars.
        value: value column selecting series; omitted means all series. If multiple
            series use this column, all are selected.

        Other colors are unchanged. Highlights follow categories when reordered.
        Later calls override earlier highlights on overlapping selections.
        Raises ValueError for empty, unknown, or invalid selections or colors.
        """
        if not self.series:
            raise ValueError("No data added. Call add_data() before highlight().")
        if isinstance(categories, (str, bytes)):
            raise ValueError(
                "categories must be an iterable of category values, not a string"
            )
        try:
            categories = list(categories)
        except TypeError as error:
            raise ValueError(
                "categories must be an iterable of category values."
            ) from error
        if not categories:
            raise ValueError("Provide at least one category to highlight.")
        if not is_color_like(color):
            raise ValueError("color must be a single valid matplotlib color")
        selected = [item for item in self.series if value is None or item.y == value]
        if not selected:
            raise ValueError(f"No series found with value={value!r}.")
        # Validate every selection before changing colors to avoid partial highlights.
        for item in selected:
            self._validate_data(item.df, item.x, item.y)
            missing = pd.Index(categories)[
                ~pd.Index(categories).isin(item.df[item.x])
            ].tolist()
            if missing:
                raise ValueError(
                    f"Categories {missing!r} not found in series with value={item.y!r}."
                )
        for item in selected:
            colors = (
                list(item.color)
                if isinstance(item.color, list)
                else [item.color] * len(item.df)
            )
            for row in np.flatnonzero(item.df[item.x].isin(categories).to_numpy()):
                colors[row] = color
            item.color = colors
        return self

    def _draw_marks(self):
        """Draw validated series, track their containers, and label the category axis."""
        categories = self._validate_series_for_drawing()
        categories, row_order = self._resolve_category_order(categories)
        bar_width, gap = self._calculate_bar_geometry()
        positions = np.arange(len(categories))

        self._draw_bar_series(positions, row_order, bar_width, gap)

        ax = self.frame.ax
        if self._orientation == "vertical":
            ax.set_xticks(positions, labels=categories)
        else:
            ax.set_yticks(positions, labels=categories)

        ax.relim()
        ax.autoscale_view()
        if self._show_legend_if_labeled and any(item.label for item in self.series):
            ax.legend(loc="best", frameon=False)

    def _validate_series_for_drawing(self):
        """Revalidate retained series and return their shared categories."""
        if not self.series:
            raise ValueError("No data added. Call add_data() first.")

        first = self.series[0]
        # DataFrames are retained by reference, so they may have changed since intake.
        for item in self.series:
            self._validate_data(item.df, item.x, item.y)
            resolve_color(
                item.color, self._stylist.color_palette, 0, n_rows=len(item.df)
            )
        categories = first.df[first.x].tolist()
        if any(item.df[item.x].tolist() != categories for item in self.series):
            raise ValueError("All bar series must share the same categories and order.")
        return categories

    def _resolve_category_order(self, categories):
        """Return ordered categories and the corresponding source row indices."""
        # One row mapping keeps values and per-bar colors aligned without mutating data.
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
        return categories, row_order

    def _calculate_bar_geometry(self):
        """Return bar width and gap for the current number of series."""
        n_series = len(self.series)
        gap = 0.0 if self._stacked else self._inner_gap * self._group_width
        total_gap = gap * (n_series - 1)
        # The available width can only be checked once the series count is known.
        if total_gap >= self._group_width:
            raise ValueError(
                "inner_gap leaves no room for bars. Reduce inner_gap or the number "
                "of grouped series."
            )
        bar_width = (
            self._group_width
            if self._stacked
            else (self._group_width - total_gap) / n_series
        )
        return bar_width, gap

    def _draw_bar_series(self, positions, row_order, bar_width, gap):
        """Draw grouped or stacked series and track their containers."""
        ax = self.frame.ax
        # Separate baselines prevent negative segments from subtracting from positive stacks.
        positive = np.zeros(len(positions))
        negative = np.zeros(len(positions))

        for series_index, item in enumerate(self.series):
            values = item.df[item.y].iloc[row_order].to_numpy(dtype=float)
            baseline = (
                np.where(values >= 0, positive, negative)
                if self._stacked
                else np.zeros(len(positions))
            )
            color = item.color
            if isinstance(color, list):
                color = [color[row] for row in row_order]
            offsets = (
                positions
                if self._stacked
                else positions
                - self._group_width / 2
                + bar_width / 2
                + series_index * (bar_width + gap)
            )
            style = dict(
                label=item.label,
                color=color,
                alpha=item.style["alpha"],
                clip_on=self._clip_on,
            )
            if self._orientation == "vertical":
                plotted = ax.bar(offsets, values, bar_width, bottom=baseline, **style)
            else:
                plotted = ax.barh(offsets, values, bar_width, left=baseline, **style)
            self._mark_artists.append(plotted)
            if self._stacked:
                positive += np.where(values >= 0, values, 0)
                negative += np.where(values < 0, values, 0)

    @staticmethod
    def _validate_data(df, category, value):
        """Require unambiguous categories and finite real values without coercing input."""
        require_xy_columns(df, category, value)
        if not df.columns.is_unique:
            raise ValueError("DataFrame column names must be unique.")
        if df.empty:
            raise ValueError("Bar data must contain at least one row.")
        categories = df[category]
        if categories.isna().any():
            raise ValueError("Categories must not contain missing values.")
        try:
            unique = categories.is_unique
        except TypeError as error:
            raise ValueError("Categories must be hashable values.") from error
        if not unique:
            raise ValueError(
                "Categories must be unique; aggregate duplicate rows first."
            )
        values = df[value]
        # Check dtype before conversion so numeric strings and complex values are not coerced.
        if (
            not pd.api.types.is_numeric_dtype(values.dtype)
            or pd.api.types.is_bool_dtype(values.dtype)
            or pd.api.types.is_complex_dtype(values.dtype)
        ):
            raise ValueError(f"Value column {value!r} must contain real numeric values.")
        if values.isna().any():
            raise ValueError(f"Value column {value!r} must not contain missing values.")
        if not np.isfinite(values.to_numpy(dtype=float)).all():
            raise ValueError(f"Value column {value!r} must not contain infinite values.")

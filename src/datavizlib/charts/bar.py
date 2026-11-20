from collections.abc import Hashable, Iterable
from typing import Literal, Self

import numpy as np
import pandas as pd
from matplotlib.colors import is_color_like
from matplotlib.typing import ColorType
from numpy.typing import NDArray

from datavizlib.chart import Chart
from datavizlib.charts.series import Series, require_xy_columns, resolve_color
from datavizlib.theme import Theme


class BarChart(Chart):
    """Bar chart implementation for grouped and stacked categorical data."""

    def __init__(
        self,
        *,
        title: str | None = None,
        footnote: str | None = None,
        subtitle: str | None = None,
        look: Literal["explain", "explore"] = "explain",
        theme: Theme | None = None,
        show_legend_if_labeled: bool = True,
        category_label: str | None = None,
        value_label: str | None = None,
        group_width: float = 0.8,
        inner_gap: float = 0.02,
        stacked: bool = False,
        orientation: Literal["vertical", "horizontal"] = "vertical",
    ) -> None:
        """
        Initialize a bar chart with the same chrome and Looks as Chart.

        Args:
            title: Chart title, required for the explain Look.
            footnote: Source or context note, required for the explain Look.
            subtitle: Supporting chart text, required for the explain Look.
            look: Presentation style, either "explain" or "explore".
            theme: Custom visual settings, or None for the Look's default.
            show_legend_if_labeled: Display a legend for labeled series.
            category_label: Category-axis label, placed according to orientation.
            value_label: Numeric-axis label, placed according to orientation.
            group_width: Finite category-group width, greater than 0 and at most 1.
            inner_gap: Non-negative finite gap as a fraction of group width.
                Must be valid even when stacked bars ignore its effect.
                Available space for grouped bars is checked when drawn.
            stacked: Stack series instead of grouping them.
            orientation: Direction of the bars, "vertical" or "horizontal".

        The explain Look requires a title, subtitle, and footnote. The explore
        Look requires no chrome. Category and value settings keep their meaning
        in either orientation.

        Raises:
            ValueError: A setting is invalid or required chrome is missing.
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
            theme=theme,
            show_legend_if_labeled=show_legend_if_labeled,
        )
        self._group_width = group_width
        self._inner_gap = inner_gap
        self._stacked = stacked
        self._orientation = orientation

    def _validate_inputs(
        self,
        orientation: str,
        group_width: float,
        inner_gap: float,
        stacked: bool,
    ) -> None:
        """Validate bar chart configuration arguments.

        Args:
            orientation: Direction of the bars, "vertical" or "horizontal".
            group_width: Finite category-group width, greater than 0 and at most 1.
            inner_gap: Non-negative finite gap as a fraction of group width.
            stacked: Whether series are stacked instead of grouped.

        Raises:
            ValueError: Orientation, width, gap, or stacking is invalid.
        """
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

    def add_data(
        self,
        df: pd.DataFrame,
        category: Hashable,
        value: Hashable,
        label: str | None = None,
        color: ColorType | list[ColorType] | None = None,
        alpha: float = 1.0,
    ) -> Self:
        """
        Add a bar series and return self for method chaining.

        Data must be non-empty, with unique non-missing categories and finite
        real numeric values. All series must share the same categories and row
        order. DataFrames are retained by reference and revalidated when drawn.

        Args:
            df: Non-empty DataFrame with unique column names.
            category: Column key for unique, non-missing, hashable categories.
            value: Column key for finite real numeric values.
            label: Optional legend label.
            color: One Matplotlib color, a list matching the rows, or None for
                the Theme's data_color. Resolved here and kept for drawing.
            alpha: Finite transparency between 0 and 1, inclusive.

        Returns:
            This chart for method chaining.

        Raises:
            ValueError: Data, categories, colors, or transparency are invalid.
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
            color, self._stylist.data_color, n_rows=len(df)
        )
        if isinstance(color, list):
            if not all(is_color_like(entry) for entry in color):
                raise ValueError("Every per-bar color must be a valid matplotlib color.")
            color = list(color)
        elif not is_color_like(color):
            raise ValueError("color must be a valid matplotlib color")
        self.series.append(Series(df, category, value, color, label=label, alpha=alpha))
        return self

    def limit(
        self,
        x: None = None,
        y: None = None,
        *,
        value: Iterable[float] | None = None,
    ) -> Self:
        """Set numeric-axis limits in either orientation.

        Args:
            x: Unsupported for bar charts; must remain None.
            y: Unsupported for bar charts; must remain None.
            value: Two finite bounds with min < max. None leaves limits unchanged.

        Returns:
            This chart for method chaining.

        Raises:
            ValueError: x or y is provided, or value is not a valid limit pair.
        """
        if x is not None or y is not None:
            raise ValueError("Use limit(value=...) instead of x or y for BarChart.")
        if value is not None:
            value = self._validate_limit(value, "value")
        if self._orientation == "vertical":
            return super().limit(y=value)
        return super().limit(x=value)

    def format_numbers(
        self,
        x: None = None,
        y: None = None,
        *,
        value: str | None = None,
    ) -> Self:
        """Set numeric-axis tick formatting in either orientation.

        Args:
            x: Unsupported for bar charts; must remain None.
            y: Unsupported for bar charts; must remain None.
            value: Non-empty format string such as "{:,.0f}". None leaves the
                current format unchanged.

        Returns:
            This chart for method chaining.

        Raises:
            ValueError: x or y is provided, or value is an invalid format string.
        """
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

    def highlight(
        self,
        categories: Iterable[Hashable],
        *,
        color: ColorType | None = None,
        value: Hashable | None = None,
    ) -> Self:
        """
        Recolor selected bars in already-added series and return self.

        Other colors are unchanged. Highlights follow categories when reordered.
        Later calls override earlier highlights on overlapping selections.

        Args:
            categories: Non-empty iterable of existing category values, not a
                string or bytes object.
            color: One Matplotlib color applied to the selected bars. If None
                or omitted, use the chart theme's highlight_color.
            value: Value-column key selecting series, or None for all series.
                If multiple series use this column, all are selected.

        Returns:
            This chart for method chaining.

        Raises:
            ValueError: No data exists, a selection or color is invalid, or a
                retained DataFrame no longer contains valid bar data.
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
        if color is None:
            color = self._stylist.theme.highlight_color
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

    def _draw_marks(self) -> None:
        """Draw validated series, track containers, and finish the category axis.

        Revalidate retained data, apply category ordering, calculate geometry,
        and draw the bars. Set category ticks, refresh automatic axis limits,
        and add a legend when labeled series and chart settings require one.

        Raises:
            ValueError: Series are missing or invalid, category ordering is
                invalid, or grouped gaps leave no room for bars.
        """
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

    def _validate_series_for_drawing(self) -> list[Hashable]:
        """Revalidate retained series before drawing.

        Returns:
            Shared category values in the source row order.

        Raises:
            ValueError: No series exist, retained data or per-bar color counts
                are invalid, or series no longer share categories and row order.
        """
        if not self.series:
            raise ValueError("No data added. Call add_data() first.")

        first = self.series[0]
        # DataFrames are retained by reference, so they may have changed since intake.
        for item in self.series:
            self._validate_data(item.df, item.x, item.y)
            resolve_color(
                item.color, self._stylist.data_color, n_rows=len(item.df)
            )
        categories = first.df[first.x].tolist()
        if any(item.df[item.x].tolist() != categories for item in self.series):
            raise ValueError("All bar series must share the same categories and order.")
        return categories

    def _resolve_category_order(
        self, categories: list[Hashable]
    ) -> tuple[list[Hashable], NDArray[np.intp]]:
        """Resolve category ordering without changing retained DataFrames.

        Args:
            categories: Validated category values in the source row order.

        Returns:
            Display category values and source row indices in matching order.
            Without an explicit category order, both preserve the source order.

        Raises:
            ValueError: An explicit order contains duplicates or does not contain
                every source category exactly once.
        """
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

    def _calculate_bar_geometry(self) -> tuple[float, float]:
        """Calculate bar geometry for the current series.

        Requires at least one series; the caller must check this precondition.

        Returns:
            Bar width and inter-series gap in category-axis units. Stacked bars
            use the full group width and a zero gap.

        Raises:
            ValueError: Grouped gaps leave no positive width for bars.
        """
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

    def _draw_bar_series(
        self,
        positions: NDArray[np.intp],
        row_order: NDArray[np.intp],
        bar_width: float,
        gap: float,
    ) -> None:
        """Draw prepared series and track their Matplotlib bar containers.

        Expects validated series, ordering, and geometry. Values and per-bar
        colors follow the same row mapping. Positive and negative stacked
        values accumulate on separate baselines in either orientation.

        Args:
            positions: One category-axis center per displayed category.
            row_order: Source row indices in display order.
            bar_width: Width of each bar in category-axis units.
            gap: Gap between grouped bars in category-axis units; zero for stacks.
        """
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
    def _validate_data(df: pd.DataFrame, category: Hashable, value: Hashable) -> None:
        """Validate bar data without coercing or modifying the input.

        Args:
            df: Non-empty DataFrame with unique column names.
            category: Column key for unique, non-missing, hashable categories.
            value: Column key for finite real numeric values. Boolean, complex,
                and non-numeric columns are rejected.

        Raises:
            ValueError: The input is not a DataFrame, required columns are absent,
                column names are duplicated, data is empty, or category or value
                data violates the requirements above.
        """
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

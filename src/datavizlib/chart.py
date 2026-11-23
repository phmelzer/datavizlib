"""
Chart - base class for the data/series lifecycle on top of a Frame.

Owns adding data, drawing series, and the show/save workflow. Chrome
(title, subtitle, footnote, axis labels, spines) is delegated to a Frame.
"""

import math
from abc import ABC, abstractmethod
from numbers import Real
from os import PathLike
from typing import Any, BinaryIO, Self

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.ticker import Formatter, FuncFormatter

from datavizlib.frame import Frame
from datavizlib.stylist import Stylist
from datavizlib.theme import Theme


class Chart(ABC):
    """
    Base chart class owning the data/series lifecycle: add_data, show, save.
    """

    def __init__(
        self,
        title: str | None = None,
        x_label: str | None = None,
        y_label: str | None = None,
        footnote: str | None = None,
        subtitle: str | None = None,
        *,
        look: str = "explain",
        theme: Theme | None = None,
        show_legend_if_labeled: bool = True
    ) -> None:
        """
        Initialize chart with required elements.

        Args:
            title (str, optional): Chart title. Required for the "explain" Look.
            subtitle (str, optional): Chart subtitle. Required for the "explain"
                Look; optional in the "explore" Look.
            x_label (str, optional): Label for the x axis. Optional.
            y_label (str, optional): Label for the y axis. Optional.
            footnote (str, optional): Footnote, e.g. data source. Required for
                the "explain" Look.
            look (str): The Look to build the chart with: "explain" (default) or
                "explore".
            theme (Theme, optional): Visual settings, independent of the Look.
                If omitted, use the built-in theme for the Look.
            show_legend_if_labeled (bool): display a legend if series labels are 
                 provided

        Raises:
            ValueError: If required parameters for the Look are missing.
        """

        # Frame validates the Look independently of the supplied theme.
        self.frame = Frame(
            title=title,
            x_label=x_label,
            y_label=y_label,
            footnote=footnote,
            subtitle=subtitle,
            look=look,
            stylist=Stylist(theme) if theme is not None else None,
        )
        self._stylist = self.frame.stylist
        self._show_legend_if_labeled = show_legend_if_labeled

        self.series = []
        self._mark_artists = []
        self._x_lim = None
        self._y_lim = None
        self._x_format = None
        self._y_format = None
        self._clip_on = False
        self._end_label_fmt = None
        self._mark_at = None
        self._category_order = None
        self._value_label_fmt = None

    @property
    def look(self) -> str:
        """Return the Look ("explain" or "explore") the chart was built with."""
        return self.frame.look

    @property
    def theme(self) -> Theme:
        """Return the resolved theme shared by the chart and its frame."""
        return self._stylist.theme

    @abstractmethod
    def add_data(self, df: pd.DataFrame, **kwargs: Any) -> Self:
        """
        Add data to the chart.

        This is a standard interface for all chart types. Subclasses must
        override this method to implement their specific data handling logic.

        Args:
            df (pd.DataFrame): DataFrame containing the data.
            **kwargs (Any): Chart-specific arguments (e.g., x, y for LineChart).

        Returns:
            Self: The chart, for method chaining.

        """

    def show(self) -> tuple[Figure, Axes]:
        """
        Draw the Chart, display it, and return (Figure, Axes).

        Returns:
            tuple: (Figure, Axes) of the drawn chart.

        """
        self._render()
        plt.show()
        return self.frame.fig, self.frame.ax

    def save(
        self, path: str | PathLike[str] | BinaryIO, **kwargs: Any
    ) -> tuple[Figure, Axes]:
        """
        Draw the Chart, write it to path, and return (Figure, Axes).

        kwargs go to Figure.savefig. bbox_inches defaults to "tight" because the
        Frame places the y label and tick labels outside the figure's left edge.

        Args:
            path: Destination path or binary file-like object.

        Returns:
            tuple: (Figure, Axes) of the saved figure.

        """
        self._render()
        kwargs.setdefault("bbox_inches", "tight")
        self.frame.fig.savefig(path, **kwargs)
        return self.frame.fig, self.frame.ax

    def limit(
        self,
        x: tuple[float, float] | None = None,
        y: tuple[float, float] | None = None,
    ) -> Self:
        """
        Set axis limits as (min, max) pairs. Applied when the Chart is drawn.

        Args:
            x (tuple[float, float], optional): (min, max) pair for the x axis. Optional.
            y (tuple[float, float], optional): (min, max) pair for the y axis. Optional.

        Returns:
            Self: The chart, for method chaining.

        """
        if x is not None:
            self._x_lim = self._validate_limit(x, "x")
        if y is not None:
            self._y_lim = self._validate_limit(y, "y")
        return self

    @staticmethod
    def _is_finite_number(value):
        """Accept finite real numeric settings, excluding Python and NumPy booleans."""
        return (
            isinstance(value, Real)
            and not isinstance(value, (bool, np.bool_))
            and np.isfinite(value)
        )

    @classmethod
    def _validate_limit(cls, limits, axis_name):
        """Require a finite, ascending (min, max) pair for an axis."""
        try:
            limits = tuple(limits)
        except TypeError as error:
            raise ValueError(f"{axis_name} limits must be a (min, max) pair.") from error
        if (
            len(limits) != 2
            or not all(cls._is_finite_number(bound) for bound in limits)
            or limits[0] >= limits[1]
        ):
            raise ValueError(
                f"{axis_name} limits must be finite numbers with min < max."
            )
        return limits

    def _validate_number_format(
        self,
        fmt: str | None,
        divide_by: float | None,
        axis_name: str,
    ) -> None:
        """Raise ValueError unless fmt and divide_by can form a tick formatter.

        ``fmt`` may be None only when ``divide_by`` is also None. Otherwise it
        must be a non-empty format string that can format a number, and
        ``divide_by``, when given, must be a positive finite number.
        """
        if fmt is None:
            if divide_by is not None:
                raise ValueError(
                    f"{axis_name} format string is required when divide_by is provided."
                )
            return

        if not isinstance(fmt, str) or not fmt:
            raise ValueError(
                f"{axis_name} format must be a non-empty format string."
            )

        try:
            self._stylist.tick_formatter(fmt)(1234.5, 0)
        except (ValueError, TypeError, KeyError, IndexError) as error:
            raise ValueError(
                f"Invalid {axis_name} number format: {fmt!r}."
            ) from error

        if divide_by is not None and (
            not self._is_finite_number(divide_by) or divide_by <= 0
        ):
            raise ValueError(
                f"{axis_name} divide_by must be a positive finite number."
            )

    def _build_number_formatter(
        self,
        fmt: str | None,
        *,
        divide_by: float | None = None,
        axis_name: str,
    ) -> Formatter | None:
        """Build a Matplotlib Formatter from a tick format specification.

        When ``divide_by`` is omitted, the base formatter from ``Stylist`` is
        returned directly so existing formatting behavior (such as ``0%``) is
        preserved. When ``divide_by`` is provided, a ``FuncFormatter`` scales
        displayed tick values by dividing by ``divide_by`` and renders zero as
        ``"0"``.

        Args:
            fmt: Non-empty format string, or None to leave the axis unchanged.
            divide_by: Positive finite divisor applied to displayed tick values,
                or None for no scaling.
            axis_name: Name of the axis or parameter used in error messages.

        Returns:
            A Matplotlib ``Formatter``, or None when ``fmt`` is None.

        Raises:
            ValueError: If ``divide_by`` is given without ``fmt``, ``fmt`` is not
                a valid format string, or ``divide_by`` is not a positive finite
                number.
        """
        self._validate_number_format(fmt, divide_by, axis_name)
        if fmt is None:
            return None

        base_formatter = self._stylist.tick_formatter(fmt)
        if divide_by is None:
            return base_formatter

        divisor = float(divide_by)

        def _scaled_format(value: float, pos: int | None) -> str:
            scaled = value / divisor
            if math.isclose(scaled, 0.0, abs_tol=1e-12):
                return "0"
            return base_formatter(scaled, pos)

        return FuncFormatter(_scaled_format)

    def order_categories(self, categories: list[str]) -> Self:
        """
        Draw categories in this order. Applied when the Chart is drawn.

        Args:
            categories (list[str]): Category values in the desired drawing order.

        Returns:
            Self: The chart, for method chaining.

        """
        self._category_order = list(categories)
        return self

    def _render(self) -> tuple[Figure, Axes]:
        """
        Draw Series (if any), then the Frame. Called by show and save.

        Returns:
            tuple: (Figure, Axes) of the drawn chart.

        """
        self._clear_marks()
        self._draw_marks()
        self._apply_finish()
        return self.frame.build()

    def _draw_marks(self) -> None:
        """
        Draw Series onto the Axes.

        Frame-only Charts have nothing to draw.
        """

    def _apply_finish(self) -> None:
        """
        Apply axis limits and number formats. Called by _render after drawing
        the marks.
        """
        ax = self.frame.ax
        if self._x_lim is not None:
            ax.set_xlim(*self._x_lim)
        if self._y_lim is not None:
            ax.set_ylim(*self._y_lim)
        self._stylist.apply_number_format(ax, x=self._x_format, y=self._y_format)

    def _clear_marks(self) -> None:
        """
        Remove the legend and the marks of the previous draw, so drawing twice does not duplicate them.

        This scenario only occurs when a `show()` call is followed by `save()`.
        """
        ax = self.frame.ax
        legend = ax.get_legend()
        if legend is not None:
            legend.remove()
        for artist in self._mark_artists:
            artist.remove()
        self._mark_artists = []

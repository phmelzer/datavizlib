"""
Chart - base class for the data/series lifecycle on top of a Frame.

Owns adding data, drawing series, and the show/save workflow. Chrome
(title, subtitle, footnote, axis labels, spines) is delegated to a Frame.
"""

from abc import ABC, abstractmethod
from collections.abc import Hashable, Iterable, Sequence
from os import PathLike
from string import Formatter
from typing import TYPE_CHECKING, Any, BinaryIO, Literal, Self

import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.colors import is_color_like
from matplotlib.figure import Figure
from numbers import Real
import numpy as np
import pandas as pd
import pandas as pd

from datavizlib.frame import Frame
from datavizlib.stylist import Stylist
from datavizlib.theme import Theme

if TYPE_CHECKING:
    from datavizlib.charts.series import Series, _HighlightStyle, _LabelRequest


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
        self._category_order = None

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
      
    def format_numbers(
        self,
        x: str | None = None,
        y: str | None = None,
    ) -> Self:
        """
        Format tick labels, e.g. '{:,.0f}'. Applied when the Chart is drawn.

        Args:
            x (str, optional): Format string for the x axis tick labels, e.g.
                "{:,.0f}". Optional.
            y (str, optional): Format string for the y axis tick labels, e.g.
                "{:,.0f}". Optional.

        Returns:
            Self: The chart, for method chaining.

        """
        if x is not None:
            self._x_format = x
        if y is not None:
            self._y_format = y
        return self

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

    def _select_series(
        self, column: Hashable | Sequence[Hashable] | None, name: str
    ) -> list["Series"]:
        if not self.series:
            raise ValueError("No data added. Call add_data() first.")
        if column is None:
            return list(self.series)
        columns = column if isinstance(column, list) else [column]
        if not columns:
            raise ValueError(f"{name} must select at least one series.")
        missing = [
            key for key in columns if not any(item.y == key for item in self.series)
        ]
        if missing:
            raise ValueError(f"No series found with {name}={missing!r}.")
        return [item for item in self.series if item.y in columns]

    @staticmethod
    def _normalize_observations(
        observations: Iterable[Hashable] | None, name: str
    ) -> tuple[Hashable, ...] | None:
        if observations is None:
            return None
        if isinstance(observations, (str, bytes)):
            raise ValueError(f"{name} must be an iterable of values, not a string.")
        try:
            values = tuple(observations)
        except TypeError as error:
            raise ValueError(f"{name} must be an iterable of values.") from error
        if not values:
            raise ValueError(f"{name} must contain at least one value.")
        try:
            for value in values:
                hash(value)
        except TypeError as error:
            raise ValueError(f"{name} values must be hashable.") from error
        return values

    @staticmethod
    def _observation_rows(
        item: "Series", observations: tuple[Hashable, ...] | None
    ) -> list[int]:
        if not item.df.columns.is_unique:
            raise ValueError("DataFrame column names must be unique.")
        if item.x not in item.df or item.y not in item.df:
            raise ValueError("Retained data no longer contains the plotted columns.")
        if item.df.empty:
            raise ValueError("Data must contain at least one row.")
        if observations is None:
            return list(range(len(item.df)))
        values = item.df[item.x]
        missing = [value for value in observations if not values.isin([value]).any()]
        if missing:
            raise ValueError(
                f"Values {missing!r} not found in series with value={item.y!r}."
            )
        return np.flatnonzero(values.isin(observations).to_numpy()).tolist()

    def _validate_highlight_style(self, style: "_HighlightStyle") -> None:
        if "color" in style and not is_color_like(style["color"]):
            raise ValueError("color must be a single valid matplotlib color.")
        if "edgecolor" in style and not is_color_like(style["edgecolor"]):
            raise ValueError("edgecolor must be a single valid matplotlib color.")
        sizes = (
            ("linewidth", style.get("linewidth")),
            ("markersize", style.get("markersize")),
            ("edgewidth", style.get("edgewidth")),
            ("alpha", style.get("alpha")),
        )
        for name, value in sizes:
            if value is not None:
                if not self._is_finite_number(value) or value < 0:
                    raise ValueError(f"{name} must be a non-negative finite number.")
                if name == "alpha" and value > 1:
                    raise ValueError("alpha must be between 0 and 1.")

    def _label_options(
        self,
        *,
        format: Literal["number", "percent"] | None,
        decimals: int | None,
        thousands: bool | None,
        content: Literal["value", "series", "both"] | None,
        fmt: str | None,
        text: str | None,
    ) -> tuple[str | None, str | None]:
        """Resolve friendly label content and number options without drawing."""
        friendly = any(
            option is not None for option in (format, decimals, thousands, content)
        )
        if friendly and fmt is not None:
            raise ValueError("Use fmt or friendly formatting options, not both.")
        if content is not None:
            if text is not None:
                raise ValueError("Use content or text, not both.")
            if content == "value":
                text = "{value}"
            elif content == "series":
                text = "{series}"
            elif content == "both":
                text = "{series}: {value}"
            else:
                raise ValueError("content must be 'value', 'series', or 'both'.")
        value_format = None
        if friendly:
            value_format = self._stylist.label_number_format(
                format="number" if format is None else format,
                decimals=0 if decimals is None else decimals,
                thousands=False if thousands is None else thousands,
            )
        return text, value_format

    def _validate_label(self, request: "_LabelRequest") -> None:
        if request.fmt is not None and request.text is not None:
            raise ValueError("Use either fmt or text, not both.")
        if request.text is not None:
            if not isinstance(request.text, str) or not request.text:
                raise ValueError("text must be a non-empty template.")
            try:
                parts = list(Formatter().parse(request.text))
            except ValueError as error:
                raise ValueError(f"Invalid label template: {request.text!r}.") from error
            fields = [field for _, field, _, _ in parts]
            if any(
                field is not None and field not in ("series", "value", "label")
                for field in fields
            ):
                raise ValueError("Label templates accept only {series}, {value}, and {label}.")
            if "label" in fields and request.label_column is None:
                raise ValueError("{label} requires label_column.")
            if request.value_format is not None and any(
                field == "value" and spec for _, field, spec, _ in parts
            ):
                raise ValueError(
                    "With friendly formatting options, use {value} without a format spec."
                )
        if request.fmt is not None:
            if not isinstance(request.fmt, str) or not request.fmt:
                raise ValueError("fmt must be a non-empty number format.")
            try:
                self._stylist.tick_formatter(request.fmt)(1234.5, 0)
            except (ValueError, TypeError, KeyError, IndexError) as error:
                raise ValueError(f"Invalid label number format: {request.fmt!r}.") from error
        if request.color is not None and not is_color_like(request.color):
            raise ValueError("color must be a single valid matplotlib color.")
        if request.fontsize is not None:
            if not self._is_finite_number(request.fontsize) or request.fontsize <= 0:
                raise ValueError("fontsize must be a positive finite number.")
        if not self._is_finite_number(request.padding) or request.padding < 0:
            raise ValueError("padding must be a non-negative finite number.")
        if request.offset is not None:
            if len(request.offset) != 2 or not all(
                self._is_finite_number(value) for value in request.offset
            ):
                raise ValueError("offset must contain two finite numbers.")
        self._stylist.label_style(fontweight=request.fontweight)

    def _format_label(
        self, item: "Series", row: int, request: "_LabelRequest"
    ) -> str | None:
        value = item.df[item.y].iloc[row]
        label = None
        if request.label_column is not None:
            if request.label_column not in item.df.columns:
                raise ValueError(f"Label column {request.label_column!r} not found.")
            label = item.df[request.label_column].iloc[row]
            if pd.isna(label):
                return None
        if pd.isna(value):
            return None
        try:
            if request.value_format is not None:
                value = format(value, request.value_format)
            if request.text is not None:
                return request.text.format(
                    series=item.label if item.label is not None else str(item.y),
                    value=value,
                    label=label,
                )
            if request.value_format is not None:
                return value
            return self._stylist.tick_formatter(request.fmt or "{:.0f}")(value, 0)
        except (ValueError, TypeError, KeyError, IndexError) as error:
            raise ValueError(
                f"Cannot format label for series {item.y!r}, row {row}."
            ) from error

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

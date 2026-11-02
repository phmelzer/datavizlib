"""
Chart - base class for the data/series lifecycle on top of a Frame.

Owns adding data, drawing series, and the show/save workflow. Chrome
(title, subtitle, footnote, axis labels, spines) is delegated to a Frame.
"""

from abc import ABC, abstractmethod
from numbers import Real

import matplotlib.pyplot as plt
import numpy as np

from datavizlib.frame import Frame


class Chart(ABC):
    """
    Base chart class owning the data/series lifecycle: add_data, show, save.
    """

    def __init__(
        self,
        title=None,
        x_label=None,
        y_label=None,
        footnote=None,
        subtitle=None,
        *,
        look="explain",
        show_legend_if_labeled=True,
    ):
        """
        Initialize chart with required elements.

        Args:
            title (str)
            subtitle (str, optional in exploration Look)
            x_label (str, optional)
            y_label (str, optional)
            footnote (str)
            look: "explain" (default) or "explore"
            show_legend_if_labeled: display a legend if series labels are provided

        Raises:
            ValueError: If required parameters for the Look are missing.
        """

        # Frame validates the Look before building the Stylist that both share.
        self.frame = Frame(
            title=title,
            x_label=x_label,
            y_label=y_label,
            footnote=footnote,
            subtitle=subtitle,
            look=look,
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
    def look(self):
        return self.frame.look

    @abstractmethod
    def add_data(self, df, **kwargs):
        """
        Add data to the chart.

        This is a standard interface for all chart types. Subclasses must
        override this method to implement their specific data handling logic.

        Args:
            df: pandas DataFrame containing the data
            **kwargs: Chart-specific arguments (e.g., x, y for LineChart)

        Returns:
            self for method chaining

        """

    def show(self):
        """Draw the Chart, display it, and return (Figure, Axes)."""
        self._render()
        plt.show()
        return self.frame.fig, self.frame.ax

    def save(self, path, **kwargs):
        """
        Draw the Chart, write it to path, and return (Figure, Axes).

        kwargs go to Figure.savefig. bbox_inches defaults to "tight" because the
        Frame places the y label and tick labels outside the figure's left edge.
        """
        self._render()
        kwargs.setdefault("bbox_inches", "tight")
        self.frame.fig.savefig(path, **kwargs)
        return self.frame.fig, self.frame.ax

    def limit(self, x=None, y=None):
        """Set axis limits as (min, max) pairs. Applied when the Chart is drawn."""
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

    def format_numbers(self, x=None, y=None):
        """Format tick labels, e.g. '{:,.0f}'. Applied when the Chart is drawn."""
        if x is not None:
            self._x_format = x
        if y is not None:
            self._y_format = y
        return self

    def order_categories(self, categories):
        """Draw categories in this order. Applied when the Chart is drawn."""
        self._category_order = list(categories)
        return self

    def _render(self):
        """Draw Series (if any), then the Frame. Called by show and save."""
        self._clear_marks()
        self._draw_marks()
        self._apply_finish()
        return self.frame.build()

    def _draw_marks(self):
        """Draw Series onto the Axes. Frame-only Charts have nothing to draw."""

    def _apply_finish(self):
        ax = self.frame.ax
        if self._x_lim is not None:
            ax.set_xlim(*self._x_lim)
        if self._y_lim is not None:
            ax.set_ylim(*self._y_lim)
        self._stylist.apply_number_format(ax, x=self._x_format, y=self._y_format)

    def _clear_marks(self):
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

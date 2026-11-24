"""
Stylist - applies a Theme's colors, fonts, and formats to matplotlib artists.

Sits between a Theme (raw settings) and a Frame or Chart (matplotlib artists),
so drawing code asks the Stylist for styling instead of reading Theme fields.
"""

from collections.abc import Callable
from numbers import Integral
from typing import Any, Literal

from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import FuncFormatter, StrMethodFormatter
from matplotlib.typing import ColorType

from datavizlib.theme import Theme


class Stylist:
    """Turns a Theme's raw settings into ready-to-use styling for a Frame or Chart."""

    def __init__(self, theme: Theme) -> None:
        """
        Initialize the Stylist from a Theme.

        Args:
            theme (Theme): The Theme whose settings are applied.
        """
        self.theme = theme
        self.data_color = theme.data_color

    def style_backgrounds(self, fig: Figure, ax: Axes) -> None:
        """Apply separate figure and plotting-area backgrounds."""
        fig.set_facecolor(self.theme.figure_background)
        ax.set_facecolor(self.theme.axes_background)

    def style_spines(self, ax: Axes) -> None:
        """
        Set spine visibility and color per the Theme.

        Args:
            ax (Axes): The Axes whose spines are styled.
        """
        theme = self.theme
        ax.spines["top"].set_visible(theme.spine_top)
        ax.spines["right"].set_visible(theme.spine_right)
        ax.spines["left"].set_visible(theme.spine_left)
        ax.spines["bottom"].set_visible(theme.spine_bottom)
        for spine in ax.spines.values():
            spine.set_color(theme.axis_color)

    def style_ticks(self, ax: Axes) -> None:
        """
        Set tick label color and size per the Theme.

        Args:
            ax (Axes): The Axes whose ticks are styled.
        """
        ax.tick_params(
            axis="both",
            colors=self.theme.axis_color,
            labelsize=self.theme.tick_label_size,
            labelfontfamily=self.theme.font_family,
        )
        for axis in (ax.xaxis, ax.yaxis):
            offset = axis.get_offset_text()
            offset.set_fontfamily(self.theme.font_family)
            offset.set_fontsize(self.theme.tick_label_size)
            offset.set_color(self.theme.axis_color)

    def style_legend(self, ax: Axes) -> None:
        """Style existing legend text as supporting chart text."""
        legend = ax.get_legend()
        if legend is not None:
            for text in [*legend.get_texts(), legend.get_title()]:
                text.set_fontfamily(self.theme.font_family)
                text.set_fontsize(self.theme.tick_label_size)
                text.set_color(self.theme.axis_color)

    def axis_label_style(self) -> dict[str, float | str]:
        """
        Return text keyword arguments for axis labels.

        Returns:
            dict: Font size, family, and color for matplotlib text calls.
        """
        return {
            "fontsize": self.theme.axis_label_size,
            "fontfamily": self.theme.font_family,
            "color": self.theme.axis_color,
        }

    def title_style(self) -> dict[str, float | str]:
        """
        Return text keyword arguments for the title.

        Returns:
            dict: Font size, family, and color for matplotlib text calls.
        """
        return {
            "fontsize": self.theme.title_size,
            "fontfamily": self.theme.font_family,
            "color": self.theme.title_color,
        }

    def subtitle_style(self) -> dict[str, float | str]:
        """
        Return text keyword arguments for the subtitle.

        Returns:
            dict: Font size, family, and color for matplotlib text calls.
        """
        return {
            "fontsize": self.theme.subtitle_size,
            "fontfamily": self.theme.font_family,
            "color": self.theme.subtitle_color,
        }

    def footnote_style(self) -> dict[str, float | str]:
        """
        Return text keyword arguments for the footnote.

        Returns:
            dict: Font size, family, and color for matplotlib text calls.
        """
        return {
            "fontsize": self.theme.footnote_size,
            "fontfamily": self.theme.font_family,
            "color": self.theme.footnote_color,
        }

    def label_style(
        self,
        *,
        color: ColorType | None = None,
        fontsize: float | None = None,
        fontweight: str | int | None = None,
    ) -> dict[str, Any]:
        """Resolve direct-label typography without selecting data or placement."""
        return {
            "color": self.theme.axis_color if color is None else color,
            "fontfamily": self.theme.font_family,
            "fontsize": self.theme.tick_label_size if fontsize is None else fontsize,
            "fontweight": FontProperties(
                weight="normal" if fontweight is None else fontweight
            ).get_weight(),
        }

    @staticmethod
    def label_number_format(
        format: Literal["number", "percent"] = "number",
        decimals: int = 0,
        thousands: bool = False,
    ) -> str:
        """Convert plain-language number options into a format specification.

        Percent formatting scales ratios by 100: 0.88 becomes 88%.
        """
        if format not in ("number", "percent"):
            raise ValueError("format must be 'number' or 'percent'.")
        if (
            not isinstance(decimals, Integral)
            or isinstance(decimals, bool)
            or decimals < 0
        ):
            raise ValueError("decimals must be a non-negative integer.")
        if not isinstance(thousands, bool):
            raise ValueError("thousands must be a boolean.")
        grouping = "," if thousands else ""
        kind = "%" if format == "percent" else "f"
        return f"{grouping}.{decimals}{kind}"

    @staticmethod
    def tick_formatter(fmt: str) -> StrMethodFormatter | FuncFormatter:
        """
        Build a tick formatter from a format string.

        Accepts three forms:
            - "{x:,.0f}": a str.format template using `x`, e.g. for matplotlib's
              StrMethodFormatter.
            - "{:,.0f}": a positional str.format template.
            - ",.0f": a bare format spec, as used by `format()`.

        Args:
            fmt (str): The format string.

        Returns:
            StrMethodFormatter | FuncFormatter: A formatter for an Axis.
        """
        if "{x" in fmt:
            return StrMethodFormatter(fmt)

        def _format(value: float, _pos: int | None) -> str:
            if fmt.startswith("{"):
                return fmt.format(value)
            return format(value, fmt)

        return FuncFormatter(_format)

    def apply_number_format(self, ax: Axes, x: str | None = None, y: str | None = None) -> None:
        """
        Apply tick label formats, e.g. '{:,.0f}', to an Axes.

        Args:
            ax (Axes): The Axes to format.
            x (str, optional): Format string for x tick labels. Left unchanged if omitted.
            y (str, optional): Format string for y tick labels. Left unchanged if omitted.
        """
        if x is not None:
            ax.xaxis.set_major_formatter(self.tick_formatter(x))
        if y is not None:
            ax.yaxis.set_major_formatter(self.tick_formatter(y))

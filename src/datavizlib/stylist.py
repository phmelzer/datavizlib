"""
Stylist - applies a Theme's colors, fonts, and formats to matplotlib artists.

Sits between a Theme (raw settings) and a Frame or Chart (matplotlib artists),
so drawing code asks the Stylist for styling instead of reading Theme fields.
"""

from collections.abc import Callable

from matplotlib.axes import Axes
from matplotlib.ticker import FuncFormatter, StrMethodFormatter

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
        self.color_palette = list(theme.palette)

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
            spine.set_color(theme.axis_grey)

    def style_ticks(self, ax: Axes) -> None:
        """
        Set tick label color and size per the Theme.

        Args:
            ax (Axes): The Axes whose ticks are styled.
        """
        ax.tick_params(
            axis="both",
            colors=self.theme.axis_grey,
            labelsize=self.theme.font_sizes["tick_label"],
        )

    def axis_label_style(self) -> dict[str, float | str]:
        """
        Return text keyword arguments for axis labels.

        Returns:
            dict: "fontsize" and "color", ready to pass to matplotlib text calls.
        """
        return {"fontsize": self.theme.font_sizes["axis_label"], "color": self.theme.axis_grey}

    def title_style(self) -> dict[str, float | str]:
        """
        Return text keyword arguments for the title.

        Returns:
            dict: "fontsize" and "color", ready to pass to matplotlib text calls.
        """
        return {"fontsize": self.theme.font_sizes["title"], "color": self.theme.title_color}

    def subtitle_style(self) -> dict[str, float | str]:
        """
        Return text keyword arguments for the subtitle.

        Returns:
            dict: "fontsize" and "color", ready to pass to matplotlib text calls.
        """
        return {"fontsize": self.theme.font_sizes["subtitle"], "color": self.theme.subtitle_color}

    def footnote_style(self) -> dict[str, float | str]:
        """
        Return text keyword arguments for the footnote.

        Returns:
            dict: "fontsize" and "color", ready to pass to matplotlib text calls.
        """
        return {"fontsize": self.theme.font_sizes["footnote"], "color": self.theme.footnote_color}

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

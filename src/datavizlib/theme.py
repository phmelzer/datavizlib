"""
Theme - semantic colors, backgrounds, typography, and spine defaults.

A Look ("explain" or "explore") picks a default Theme. A Stylist applies it.
"""

from math import isfinite
from numbers import Real

from matplotlib.colors import is_color_like


# SWD-inspired defaults, not an official book theme.
GREY = "#7F7F7F"
BLUE = "#4472C4"
BLACK = "#000000"
WHITE = "#FFFFFF"


class Theme:
    """Visual defaults, independent of chart data, content, and layout.

    Only the name is required. Unspecified settings retain their defaults.
    Colors describe available roles; authors decide which data to emphasize.

    Default color rationale:
        Grey gives ordinary data a neutral baseline, leaving stronger visual
        emphasis available for highlights. The same grey is used for axes,
        ticks, subtitles, and footnotes so supporting elements do not compete
        with the message or introduce unnecessary color distinctions.

        Blue is the default accent for deliberate attention, not an automatic
        signal of success or failure. It avoids relying on a red/green
        distinction, but accessibility and grayscale readability still depend
        on contrast, mark size, and additional identifying cues.

        Black gives the explanatory title a clear reading hierarchy without
        spending the highlight color on every title. White backgrounds keep
        the canvas visually quiet and work naturally on white printed pages.

        Explain uses this grey/blue/black/white foundation. Explore overrides
        both the title and highlight to grey, avoiding default color emphasis
        before the author has chosen an explanatory message. Custom themes
        can override each role independently to suit their audience and tone.

    These choices follow Cole Nussbaumer Knaflic's Storytelling with Data
    principle of using color sparingly and purposefully. The role assignments
    are library design choices, not an official theme from the book.
    See:
        https://www.storytellingwithdata.com/blog/2015/03/the-biggest-bang-for-your-buck
        https://www.storytellingwithdata.com/blog/2014/03/color-considerations-with-dark
    """

    def __init__(
        self,
        name: str,
        *,
        data_color: str = GREY,
        highlight_color: str = BLUE,
        figure_background: str = WHITE,
        axes_background: str = WHITE,
        font_family: str = "sans-serif",
        title_size: float = 14,
        subtitle_size: float = 10,
        axis_label_size: float = 10,
        tick_label_size: float = 10,
        footnote_size: float = 8,
        axis_color: str = GREY,
        title_color: str = BLACK,
        subtitle_color: str = GREY,
        footnote_color: str = GREY,
        spine_top: bool = False,
        spine_right: bool = False,
        spine_left: bool = True,
        spine_bottom: bool = True,
    ) -> None:
        """
        Initialize the Theme.

        Args:
            name (str): Descriptive name; does not determine the chart's Look.
            title_size (float): Title font size in points (default: 14).
            subtitle_size (float): Subtitle font size in points (default: 10).
            axis_label_size (float): Axis-label font size in points (default: 10).
            tick_label_size (float): Tick-label font size in points (default: 10).
            footnote_size (float): Footnote font size in points (default: 8).
            axis_color (str): Color for spines, ticks, and axis labels.
            title_color (str): Color for the title.
            subtitle_color (str): Color for the subtitle.
            footnote_color (str): Color for the footnote.
            spine_top (bool): Show the top spine (default: False).
            spine_right (bool): Show the right spine (default: False).
            spine_left (bool): Show the left spine (default: True).
            spine_bottom (bool): Show the bottom spine (default: True).
            data_color (str): Neutral default color for ordinary data.
            highlight_color (str): Accent for explicitly emphasized data.
            figure_background (str): Background surrounding the plotting area.
            axes_background (str): Background of the plotting area.
            font_family (str): Matplotlib font family name.

        Raises:
            ValueError: A color, font size, or font family is invalid.
        """
        colors = {
            "data_color": data_color,
            "highlight_color": highlight_color,
            "figure_background": figure_background,
            "axes_background": axes_background,
            "axis_color": axis_color,
            "title_color": title_color,
            "subtitle_color": subtitle_color,
            "footnote_color": footnote_color,
        }
        for role, color in colors.items():
            if not isinstance(color, str) or not is_color_like(color):
                raise ValueError(f"{role} must be a valid Matplotlib color string.")

        sizes = {
            "title_size": title_size,
            "subtitle_size": subtitle_size,
            "axis_label_size": axis_label_size,
            "tick_label_size": tick_label_size,
            "footnote_size": footnote_size,
        }
        for role, size in sizes.items():
            if (
                isinstance(size, bool)
                or not isinstance(size, Real)
                or not isfinite(size)
                or size <= 0
            ):
                raise ValueError(f"{role} must be positive and finite.")
        if not isinstance(font_family, str) or not font_family.strip():
            raise ValueError("font_family must be a non-empty string.")

        self.name = name
        self.data_color = data_color
        self.highlight_color = highlight_color
        self.figure_background = figure_background
        self.axes_background = axes_background
        self.font_family = font_family
        self.title_size = title_size
        self.subtitle_size = subtitle_size
        self.axis_label_size = axis_label_size
        self.tick_label_size = tick_label_size
        self.footnote_size = footnote_size
        self.axis_color = axis_color
        self.title_color = title_color
        self.subtitle_color = subtitle_color
        self.footnote_color = footnote_color
        self.spine_top = spine_top
        self.spine_right = spine_right
        self.spine_left = spine_left
        self.spine_bottom = spine_bottom


EXPLAIN_THEME = Theme(
    name="explain",
)

EXPLORE_THEME = Theme(
    name="explore",
    highlight_color=GREY,
    title_size=12,
    title_color=GREY,
)

THEMES_BY_LOOK: dict[str, Theme] = {
    "explain": EXPLAIN_THEME,
    "explore": EXPLORE_THEME,
}

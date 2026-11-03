"""
Theme - named non-data settings: palette, font sizes, colors, and spines.

A Look ("explain" or "explore") picks a default Theme. A Stylist applies it.
"""

from collections.abc import Iterable, Mapping

ALDI_PALETTE = (
    "#00005F",  # Navy
    "#FF7800",  # Orange
    "#FFC800",  # Yellow
    "#55C3F0",  # Light blue
    "#D70000",  # Red
    "#439538",  # Green
)


class Theme:
    """Holds the non-data settings a Stylist applies to a Frame or Chart."""

    def __init__(
        self,
        name: str,
        palette: Iterable[str],
        font_sizes: Mapping[str, float],
        axis_grey: str,
        title_color: str,
        subtitle_color: str,
        footnote_color: str,
        spine_top: bool = False,
        spine_right: bool = False,
        spine_left: bool = True,
        spine_bottom: bool = True,
    ) -> None:
        """
        Initialize the Theme.

        Args:
            name (str): Theme name, e.g. "explain".
            palette (Iterable[str]): Hex colors, taken in order for new series.
            font_sizes (Mapping[str, float]): Font sizes in points, keyed by
                "title", "subtitle", "axis_label", "tick_label", and "footnote".
            axis_grey (str): Hex color for spines, ticks, and axis labels.
            title_color (str): Hex color for the title.
            subtitle_color (str): Hex color for the subtitle.
            footnote_color (str): Hex color for the footnote.
            spine_top (bool): Show the top spine (default: False).
            spine_right (bool): Show the right spine (default: False).
            spine_left (bool): Show the left spine (default: True).
            spine_bottom (bool): Show the bottom spine (default: True).
        """
        self.name = name
        self.palette = tuple(palette)
        self.font_sizes = dict(font_sizes)
        self.axis_grey = axis_grey
        self.title_color = title_color
        self.subtitle_color = subtitle_color
        self.footnote_color = footnote_color
        self.spine_top = spine_top
        self.spine_right = spine_right
        self.spine_left = spine_left
        self.spine_bottom = spine_bottom


EXPLAIN_THEME = Theme(
    name="explain",
    palette=ALDI_PALETTE,
    font_sizes={
        "title": 14,
        "subtitle": 10,
        "axis_label": 10,
        "tick_label": 10,
        "footnote": 8,
    },
    axis_grey="#808080",
    title_color="#000000",
    subtitle_color="#808080",
    footnote_color="#808080",
)

EXPLORE_THEME = Theme(
    name="explore",
    palette=ALDI_PALETTE,
    font_sizes={
        "title": 12,
        "subtitle": 10,
        "axis_label": 10,
        "tick_label": 10,
        "footnote": 8,
    },
    axis_grey="#808080",
    title_color="#808080",
    subtitle_color="#808080",
    footnote_color="#808080",
)

THEMES_BY_LOOK: dict[str, Theme] = {
    "explain": EXPLAIN_THEME,
    "explore": EXPLORE_THEME,
}

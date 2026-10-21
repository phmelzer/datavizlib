"""Named non-data settings. A Look picks a default Theme."""

ALDI_PALETTE = (
    "#00005F",  # Navy
    "#FF7800",  # Orange
    "#FFC800",  # Yellow
    "#55C3F0",  # Light blue
    "#D70000",  # Red
    "#439538",  # Green
)


class Theme:
    def __init__(
        self,
        name,
        palette,
        font_sizes,
        axis_grey,
        title_color,
        subtitle_color,
        footnote_color,
        spine_top=False,
        spine_right=False,
        spine_left=True,
        spine_bottom=True,
    ):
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

THEMES_BY_LOOK = {
    "explain": EXPLAIN_THEME,
    "explore": EXPLORE_THEME,
}

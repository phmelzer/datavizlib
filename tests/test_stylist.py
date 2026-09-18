"""Stylist applies a Theme's palette, fonts, colors, and formats."""

from datavizlib.frame import Frame
from datavizlib.stylist import Stylist
from datavizlib.theme import EXPLAIN_THEME, EXPLORE_THEME


def _explain(**kwargs):
    defaults = dict(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F")
    defaults.update(kwargs)
    return Frame(**defaults)


def test_color_palette_and_next_color():
    stylist = Stylist(EXPLAIN_THEME)
    assert stylist.color_palette
    assert len(stylist.color_palette) >= 1
    assert stylist.next_color(0) == stylist.color_palette[0]
    assert stylist.next_color(len(stylist.color_palette)) == stylist.color_palette[0]


def test_explain_look_uses_explain_theme():
    frame = _explain()
    theme = frame.stylist.theme
    assert theme is EXPLAIN_THEME
    assert theme.palette[0] == "#00005F"
    assert theme.font_sizes["title"] == 14
    assert theme.title_color == "#000000"
    assert theme.subtitle_color == "#808080"
    assert theme.footnote_color == "#808080"
    assert theme.axis_grey == "#808080"
    assert theme.spine_top is False
    assert theme.spine_right is False
    assert theme.spine_left is True
    assert theme.spine_bottom is True


def test_explore_look_uses_explore_theme():
    frame = Frame(look="explore")
    theme = frame.stylist.theme
    assert theme is EXPLORE_THEME
    assert theme.palette == EXPLAIN_THEME.palette
    assert theme.title_color == "#808080"
    assert theme.font_sizes["title"] == 12


def test_explain_title_uses_theme_colour_and_size():
    fig, _ax = _explain().build()
    title = next(t for t in fig.texts if t.get_text() == "T")
    assert title.get_color() == EXPLAIN_THEME.title_color
    assert title.get_fontsize() == EXPLAIN_THEME.font_sizes["title"]


def test_explore_title_uses_quieter_theme_colour():
    frame = Frame(title="T", subtitle="S", footnote="F", look="explore")
    fig, _ax = frame.build()
    title = next(t for t in fig.texts if t.get_text() == "T")
    assert title.get_color() == EXPLORE_THEME.title_color
    assert title.get_fontsize() == EXPLORE_THEME.font_sizes["title"]


def test_spines_follow_theme():
    fig, ax = _explain().build()
    assert ax.spines["top"].get_visible() is False
    assert ax.spines["right"].get_visible() is False
    assert ax.spines["left"].get_visible() is True
    assert ax.spines["bottom"].get_visible() is True

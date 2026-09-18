"""Look selects a default Theme for palette, type, greys, and spines."""

from datavizlib.charts.base import BaseChart
from datavizlib.theme import EXPLAIN_THEME, EXPLORE_THEME


def _explain(**kwargs):
    defaults = dict(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F")
    defaults.update(kwargs)
    return BaseChart(**defaults)


def test_explain_look_uses_explain_theme():
    chart = _explain()
    assert chart.theme is EXPLAIN_THEME
    assert chart.theme.palette[0] == "#00005F"
    assert chart.theme.font_sizes["title"] == 14
    assert chart.theme.title_color == "#000000"
    assert chart.theme.subtitle_color == "#808080"
    assert chart.theme.footnote_color == "#808080"
    assert chart.theme.axis_grey == "#808080"
    assert chart.theme.spine_top is False
    assert chart.theme.spine_right is False
    assert chart.theme.spine_left is True
    assert chart.theme.spine_bottom is True


def test_explore_look_uses_explore_theme():
    chart = BaseChart(look="explore")
    assert chart.theme is EXPLORE_THEME
    assert chart.theme.palette == EXPLAIN_THEME.palette
    assert chart.theme.title_color == "#808080"
    assert chart.theme.font_sizes["title"] == 12


def test_explain_title_uses_theme_colour_and_size():
    fig, _ax = _explain().build()
    title = next(t for t in fig.texts if t.get_text() == "T")
    assert title.get_color() == EXPLAIN_THEME.title_color
    assert title.get_fontsize() == EXPLAIN_THEME.font_sizes["title"]


def test_explore_title_uses_quieter_theme_colour():
    chart = BaseChart(title="T", subtitle="S", footnote="F", look="explore")
    fig, _ax = chart.build()
    title = next(t for t in fig.texts if t.get_text() == "T")
    assert title.get_color() == EXPLORE_THEME.title_color
    assert title.get_fontsize() == EXPLORE_THEME.font_sizes["title"]


def test_spines_follow_theme():
    fig, ax = _explain().build()
    assert ax.spines["top"].get_visible() is False
    assert ax.spines["right"].get_visible() is False
    assert ax.spines["left"].get_visible() is True
    assert ax.spines["bottom"].get_visible() is True

"""Tests for Frame construction and Look chrome rules."""

import pytest

from datavizlib.charts.base import BaseChart


@pytest.fixture
def base_chart():
    return BaseChart(
        title="Test",
        subtitle="Context",
        x_label="X",
        y_label="Y",
        footnote="Source",
    )


def test_constructor_and_attrs(base_chart):
    assert base_chart.title == "Test"
    assert base_chart.subtitle == "Context"
    assert base_chart.x_label == "X"
    assert base_chart.y_label == "Y"
    assert base_chart.footnote == "Source"
    assert base_chart.look == "explain"


def test_explain_look_is_the_default():
    chart = BaseChart(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F")
    assert chart.look == "explain"


def test_explain_look_requires_title_subtitle_and_footnote():
    with pytest.raises(ValueError, match="title"):
        BaseChart(title="", subtitle="S", x_label="X", y_label="Y", footnote="F")
    with pytest.raises(ValueError, match="subtitle"):
        BaseChart(title="T", subtitle="", x_label="X", y_label="Y", footnote="F")
    with pytest.raises(ValueError, match="footnote"):
        BaseChart(title="T", subtitle="S", x_label="X", y_label="Y", footnote="")


def test_explain_look_allows_empty_axis_labels():
    BaseChart(title="T", subtitle="S", x_label="", y_label="Y", footnote="F")
    BaseChart(title="T", subtitle="S", x_label="X", y_label="", footnote="F")


def test_explore_look_allows_missing_chrome():
    chart = BaseChart(look="explore")
    assert chart.look == "explore"
    fig, ax = chart.build()
    assert fig is not None and ax is not None
    assert fig.texts == []


def test_look_cannot_be_changed_after_construction():
    chart = BaseChart(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F")
    with pytest.raises(AttributeError):
        chart.look = "explore"


def test_unknown_look_is_rejected():
    with pytest.raises(ValueError, match="look"):
        BaseChart(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F", look="print")


def test_color_palette_and_helpers(base_chart):
    assert getattr(base_chart, "color_palette")
    assert len(base_chart.color_palette) >= 1
    assert base_chart._get_color_palette() == base_chart.color_palette
    assert base_chart._get_next_color(0) == base_chart.color_palette[0]
    assert (
        base_chart._get_next_color(len(base_chart.color_palette))
        == base_chart.color_palette[0]
    )


def test_build_returns_fig_and_ax(base_chart):
    fig, ax = base_chart.build()
    assert fig is not None and ax is not None

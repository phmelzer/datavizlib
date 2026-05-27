# filepath: tests/test_base.py
"""Lean tests for BaseChart class."""

import pytest

from datavizlib.charts.base import BaseChart


@pytest.fixture
def base_chart():
    return BaseChart(title="Test", x_label="X", y_label="Y", footnote="Source")


def test_constructor_and_attrs(base_chart):
    assert base_chart.title == "Test"
    assert base_chart.x_label == "X"
    assert base_chart.y_label == "Y"
    assert base_chart.footnote == "Source"


def test_optional_subtitle():
    chart = BaseChart(title="T", x_label="X", y_label="Y", footnote="S", subtitle="Sub")
    assert chart.subtitle == "Sub"


def test_validation_errors():
    with pytest.raises(ValueError, match="title"):
        BaseChart(title="", x_label="X", y_label="Y", footnote="S")

    with pytest.raises(ValueError, match="x_label"):
        BaseChart(title="T", x_label="", y_label="Y", footnote="S")

    with pytest.raises(ValueError, match="y_label"):
        BaseChart(title="T", x_label="X", y_label="", footnote="S")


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

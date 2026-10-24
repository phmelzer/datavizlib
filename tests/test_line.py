# filepath: tests/test_line.py
"""Lean tests for LineChart class."""

import pandas as pd
import pytest

from datavizlib.charts.line import LineChart


@pytest.fixture
def sample_data():
    return pd.DataFrame({"year": [2020, 2021, 2022], "sales": [100, 150, 130]})


@pytest.fixture
def line_chart():
    return LineChart(title="Test", x_label="X", y_label="Y", footnote="Source")


def test_constructor(line_chart):
    assert line_chart.title == "Test"
    assert getattr(line_chart, "_lines", []) == []


def test_add_data_basic(line_chart, sample_data):
    result = line_chart.add_data(sample_data, x="year", y="sales")
    assert result is line_chart
    entry = line_chart._lines[0]
    assert entry["df"] is sample_data
    assert entry["x"] == "year" and entry["y"] == "sales"
    assert entry["linestyle"] == "solid"
    assert entry["color"]


@pytest.mark.parametrize("linestyle,color", [("dotted", None), ("solid", "#FF0000")])
def test_add_data_styles(line_chart, sample_data, linestyle, color):
    line_chart.add_data(
        sample_data, x="year", y="sales", linestyle=linestyle, color=color
    )
    entry = line_chart._lines[-1]
    assert entry["linestyle"] == linestyle
    if color:
        assert entry["color"] == color
    else:
        assert entry["color"]


def test_add_data_validation(line_chart):
    with pytest.raises(ValueError):
        line_chart.add_data([1, 2, 3], x="a", y="b")

    with pytest.raises(ValueError):
        line_chart.add_data(pd.DataFrame({"a": [1]}), x="invalid", y="a")

    with pytest.raises(ValueError):
        line_chart.add_data(pd.DataFrame({"a": [1]}), x="a", y="invalid")


def test_render_flow(line_chart, sample_data):
    with pytest.raises(ValueError):
        line_chart.render()

    line_chart.build()
    line_chart.add_data(sample_data, x="year", y="sales")
    fig, ax = line_chart.render()
    assert fig is not None and ax is not None


def test_multiple_lines_render(line_chart, sample_data):
    line_chart.add_data(sample_data, x="year", y="sales")
    line_chart.add_data(
        sample_data, x="year", y="sales", linestyle="dotted", color="#FF0000"
    )
    fig, ax = line_chart.render()
    assert len(ax.lines) == 2


def test_draw_marks_raises_without_data():
    chart = LineChart(
        title="Test", x_label="X", y_label="Y", footnote="Source", subtitle="Sub"
    )
    with pytest.raises(ValueError, match="No data added. Call add_data"):
        chart._draw_marks()


def test_draw_marks_registers_artists_and_adds_legend():
    chart = LineChart(
        title="Test", x_label="X", y_label="Y", footnote="Source", subtitle="Sub"
    )
    df = pd.DataFrame({"year": [2020, 2021, 2022], "sales": [100, 150, 130]})
    chart.add_data(df, x="year", y="sales", label="Sales")
    chart._draw_marks()
    assert len(chart._mark_artists) > 0
    assert chart.frame.ax.get_legend() is not None


def test_draw_marks_does_not_add_legend_without_label():
    chart = LineChart(
        title="Test", x_label="X", y_label="Y", footnote="Source", subtitle="Sub"
    )
    df = pd.DataFrame({"year": [2020, 2021, 2022], "sales": [100, 150, 130]})
    chart.add_data(df, x="year", y="sales")
    chart._draw_marks()
    assert len(chart._mark_artists) > 0
    assert chart.frame.ax.get_legend() is None

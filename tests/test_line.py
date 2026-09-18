"""Tests for LineChart through the public lifecycle."""

import pandas as pd
import pytest

from datavizlib.charts.line import LineChart


@pytest.fixture
def sample_data():
    return pd.DataFrame({"year": [2020, 2021, 2022], "sales": [100, 150, 130]})


@pytest.fixture
def line_chart():
    return LineChart(
        title="Test",
        subtitle="Context",
        x_label="X",
        y_label="Y",
        footnote="Source",
    )


def test_constructor(line_chart):
    assert line_chart.frame.title == "Test"
    assert line_chart.frame.subtitle == "Context"


def test_add_data_returns_self(line_chart, sample_data):
    result = line_chart.add_data(sample_data, x="year", y="sales")
    assert result is line_chart


def test_add_data_assigns_a_colour(line_chart, sample_data):
    fig, ax = line_chart.add_data(sample_data, x="year", y="sales").show()
    assert ax.lines[0].get_color()


@pytest.mark.parametrize("linestyle,color", [("dotted", None), ("solid", "#FF0000")])
def test_add_data_styles(line_chart, sample_data, linestyle, color):
    fig, ax = line_chart.add_data(
        sample_data, x="year", y="sales", linestyle=linestyle, color=color
    ).show()
    line = ax.lines[0]
    assert line.get_linestyle() in ("-", ":", "--", "-.")
    if color:
        assert line.get_color() == color


def test_add_data_validation(line_chart):
    with pytest.raises(ValueError):
        line_chart.add_data([1, 2, 3], x="a", y="b")

    with pytest.raises(ValueError):
        line_chart.add_data(pd.DataFrame({"a": [1]}), x="invalid", y="a")

    with pytest.raises(ValueError):
        line_chart.add_data(pd.DataFrame({"a": [1]}), x="a", y="invalid")


def test_show_without_data_raises(line_chart):
    with pytest.raises(ValueError):
        line_chart.show()


def test_multiple_lines_show(line_chart, sample_data):
    line_chart.add_data(sample_data, x="year", y="sales")
    line_chart.add_data(
        sample_data, x="year", y="sales", linestyle="dotted", color="#FF0000"
    )
    fig, ax = line_chart.show()
    assert len(ax.lines) == 2

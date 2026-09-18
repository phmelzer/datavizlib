"""Shared Series intake: validation and colour chosen at add_data."""

import pandas as pd
import pytest

from datavizlib.charts.bar import BarChart
from datavizlib.charts.line import LineChart


def _explain(**kwargs):
    defaults = dict(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F")
    defaults.update(kwargs)
    return defaults


@pytest.fixture
def df():
    return pd.DataFrame(
        {
            "year": [2020, 2021, 2022],
            "sales": [100, 150, 130],
            "forecast": [90, 140, 160],
        }
    )


def test_line_rejects_non_dataframe():
    chart = LineChart(**_explain())
    with pytest.raises(ValueError, match="DataFrame"):
        chart.add_data([1, 2, 3], x="a", y="b")


def test_line_rejects_missing_columns(df):
    chart = LineChart(**_explain())
    with pytest.raises(ValueError, match="yearx"):
        chart.add_data(df, x="yearx", y="sales")
    with pytest.raises(ValueError, match="salesx"):
        chart.add_data(df, x="year", y="salesx")


def test_line_colour_is_frozen_at_add_data(df):
    chart = LineChart(**_explain())
    chart.add_data(df, x="year", y="sales")
    chart.add_data(df, x="year", y="forecast")

    assert chart.series[0].color == chart._stylist.color_palette[0]
    assert chart.series[1].color == chart._stylist.color_palette[1]

    fig, ax = chart.show()
    assert ax.lines[0].get_color() == chart.series[0].color
    assert ax.lines[1].get_color() == chart.series[1].color


def test_explicit_line_colour_is_kept(df):
    chart = LineChart(**_explain())
    chart.add_data(df, x="year", y="sales", color="#FF0000")
    assert chart.series[0].color == "#FF0000"


def test_bar_colour_is_frozen_at_add_data(df):
    bars = pd.DataFrame({"category": ["A", "B"], "one": [1, 2], "two": [3, 4]})
    chart = BarChart(**_explain())
    chart.add_data(bars, x="category", y="one")
    chart.add_data(bars, x="category", y="two")

    assert chart.series[0].color == chart._stylist.color_palette[0]
    assert chart.series[1].color == chart._stylist.color_palette[1]

    fig, ax = chart.show()
    assert ax.containers[0].patches[0].get_facecolor()[:3] == pytest.approx(
        _hex_to_rgb(chart.series[0].color)
    )


def test_bar_row_colours_are_stored_at_add_data():
    df = pd.DataFrame({"category": ["A", "B"], "value": [1, 2]})
    chart = BarChart(**_explain())
    colors = ["#00005F", "#D3D3D3"]
    chart.add_data(df, x="category", y="value", color=colors)
    assert chart.series[0].color == colors


def _hex_to_rgb(hex_color):
    h = hex_color.lstrip("#")
    return tuple(int(h[i : i + 2], 16) / 255 for i in (0, 2, 4))

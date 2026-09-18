"""Ordinary finishing stays inside the library: limits, formats, bars, labels."""

import pandas as pd
import pytest

from datavizlib.charts.bar import BarChart
from datavizlib.charts.line import LineChart


def _explain(**kwargs):
    defaults = dict(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F")
    defaults.update(kwargs)
    return defaults


def _line():
    df = pd.DataFrame({"year": [2020, 2021, 2022], "sales": [1000, 1500, 1300]})
    chart = LineChart(**_explain())
    chart.add_data(df, x="year", y="sales")
    return chart


def test_limit_sets_axis_range():
    chart = _line()
    chart.limit(x=(2019, 2023), y=(0, 2000))
    _fig, ax = chart.show()

    assert ax.get_xlim() == (2019, 2023)
    assert ax.get_ylim() == (0, 2000)


def test_format_numbers_uses_thousands_separators():
    chart = _line()
    chart.limit(y=(0, 2000))
    chart.format_numbers(y="{:,.0f}")
    fig, ax = chart.show()
    fig.canvas.draw()
    labels = [t.get_text() for t in ax.get_yticklabels() if t.get_text()]

    assert "2,000" in labels
    assert "2000" not in labels


def test_line_marks_are_not_clipped():
    _fig, ax = _line().show()
    assert ax.lines[0].get_clip_on() is False


def test_label_ends_writes_the_last_value():
    chart = _line()
    chart.label_ends(fmt="{:.0f}")
    _fig, ax = chart.show()
    texts = [t.get_text() for t in ax.texts]

    assert "1300" in texts


def test_mark_points_highlights_selected_x():
    chart = _line()
    chart.mark_points(at=[2022])
    _fig, ax = chart.show()
    collections = [c for c in ax.collections if c.get_offsets().size]

    assert collections
    offsets = collections[0].get_offsets()
    assert any(x == 2022 for x, _y in offsets)


def test_filled_bars_are_the_default():
    df = pd.DataFrame({"category": ["A", "B"], "value": [1, 2]})
    chart = BarChart(**_explain())
    chart.add_data(df, x="category", y="value", color="#00005F")
    _fig, ax = chart.show()
    facecolor = ax.containers[0][0].get_facecolor()

    assert facecolor[3] == pytest.approx(1.0)


def test_outline_bars_have_no_fill():
    df = pd.DataFrame({"category": ["A", "B"], "value": [1, 2]})
    chart = BarChart(**_explain())
    chart.add_data(df, x="category", y="value", color="#00005F")
    chart.outline_bars()
    _fig, ax = chart.show()
    patch = ax.containers[0][0]
    facecolor = patch.get_facecolor()
    edgecolor = patch.get_edgecolor()

    assert facecolor[3] == pytest.approx(0.0)
    assert edgecolor[:3] == pytest.approx((0.0, 0.0, 95 / 255))


def test_order_categories_sets_tick_order():
    df = pd.DataFrame({"category": ["B", "A"], "value": [2, 1]})
    chart = BarChart(**_explain())
    chart.add_data(df, x="category", y="value")
    chart.order_categories(["A", "B"])
    _fig, ax = chart.show()
    labels = [t.get_text() for t in ax.get_xticklabels()]

    assert labels == ["A", "B"]


def test_label_values_writes_bar_heights():
    df = pd.DataFrame({"category": ["A", "B"], "value": [8, 12]})
    chart = BarChart(**_explain())
    chart.add_data(df, x="category", y="value")
    chart.label_values(fmt="{:.0f}")
    _fig, ax = chart.show()
    texts = [t.get_text() for t in ax.texts]

    assert "8" in texts
    assert "12" in texts

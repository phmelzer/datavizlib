# filepath: tests/test_line.py
"""Lean tests for LineChart class."""

import matplotlib

matplotlib.use("Agg")

import pandas as pd
import pytest

from datavizlib.charts.line import LineChart


@pytest.fixture
def df():
    return pd.DataFrame({"year": [2020, 2021, 2022], "sales": [100, 150, 130]})


@pytest.fixture
def chart():
    return LineChart(
        title="Title",
        subtitle="Subtitle",
        x_label="X",
        y_label="Y",
        footnote="Footnote",
    )


class TestLineChartAddData:
    """Unit tests for the LineChart.add_data method."""

    def test_add_data_appends_series_with_defaults(self, chart, df):
        chart.add_data(df, x="year", y="sales")

        item = chart.series[0]
        assert item.df is df
        assert (item.x, item.y) == ("year", "sales")
        assert item.label is None
        assert item.style == {
            "linestyle": "solid",
            "linewidth": 2,
            "marker": None,
            "markersize": 6,
            "alpha": 1.0,
        }

    def test_add_data_returns_self_for_chaining(self, chart, df):
        assert chart.add_data(df, x="year", y="sales") is chart

    def test_add_data_uses_the_same_default_color_for_all_series(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.add_data(df, x="year", y="sales")

        assert [item.color for item in chart.series] == [
            chart._stylist.theme.data_color,
            chart._stylist.theme.data_color,
        ]

    def test_add_data_keeps_explicit_color(self, chart, df):
        chart.add_data(df, x="year", y="sales", color="#FF0000")

        assert chart.series[0].color == "#FF0000"

    def test_add_data_rejects_non_dataframe(self, chart):
        with pytest.raises(ValueError, match="DataFrame"):
            chart.add_data([1, 2, 3], x="a", y="b")

    def test_add_data_rejects_missing_column(self, chart, df):
        with pytest.raises(ValueError, match="nope"):
            chart.add_data(df, x="nope", y="sales")

        assert chart.series == []


class TestLineChartDrawMarks:
    """Unit tests for the LineChart._draw_marks method."""

    def test_draw_marks_without_data_raises(self, chart):
        with pytest.raises(ValueError, match="No data added"):
            chart._draw_marks()

    def test_draw_marks_plots_one_line_per_series(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.add_data(df, x="year", y="sales", linestyle="dotted")

        chart._draw_marks()

        assert len(chart.frame.ax.lines) == 2
        assert chart.frame.ax.lines[1].get_linestyle() == ":"
        assert len(chart._mark_artists) == 2

    def test_draw_marks_adds_legend_only_when_labelled(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart._draw_marks()
        assert chart.frame.ax.get_legend() is None

        chart.add_data(df, x="year", y="sales", label="Sales")
        chart._draw_marks()
        assert chart.frame.ax.get_legend() is not None


class TestLineChartLabelEnds:
    """Unit tests for the LineChart.label_ends method."""

    def test_label_ends_annotates_last_value_of_each_series(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.label_ends(fmt="{:.1f}")

        chart._render()

        texts = [t.get_text() for t in chart.frame.ax.texts]
        assert texts == ["130.0"]


class TestLineChartMarkPoints:
    """Unit tests for the LineChart.mark_points method."""

    def test_mark_points_defaults_to_ends(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.mark_points()

        chart._render()

        points = chart.frame.ax.collections[0].get_offsets()
        assert [tuple(p) for p in points] == [(2022, 130)]

    def test_mark_points_at_marks_only_matching_x_values(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.mark_points(at=[2020, 2021, 1999])

        chart._render()

        points = chart.frame.ax.collections[0].get_offsets()
        assert [tuple(p) for p in points] == [(2020, 100), (2021, 150)]

    def test_mark_points_with_no_match_draws_nothing(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.mark_points(at=[1999])

        chart._render()

        assert len(chart.frame.ax.collections) == 0

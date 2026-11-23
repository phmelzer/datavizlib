# filepath: tests/test_line.py
"""Lean tests for LineChart class."""

from io import BytesIO

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

from datavizlib.charts.line import LineChart


@pytest.fixture
def df():
    return pd.DataFrame({"year": [2020, 2021, 2022], "sales": [100, 150, 130]})


@pytest.fixture
def chart():
    instance = LineChart(
        title="Title",
        subtitle="Subtitle",
        x_label="X",
        y_label="Y",
        footnote="Footnote",
    )
    yield instance
    plt.close(instance.frame.fig)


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


class TestLineChartFormatNumbers:
    """Unit and rendering tests for LineChart.format_numbers."""

    def test_format_numbers_returns_self_and_preserves_other_axis(self, chart):
        assert chart.format_numbers(x="{:.0f}") is chart
        chart.format_numbers(y="{:.2f}")

        df = pd.DataFrame({"x": [0, 10], "y": [0, 5]})
        chart.add_data(df, x="x", y="y").limit(x=(0, 10), y=(0, 5))
        chart._render()

        x_labels = [t.get_text() for t in chart.frame.ax.get_xticklabels()]
        y_labels = [t.get_text() for t in chart.frame.ax.get_yticklabels()]
        assert "0" in x_labels and "10" in x_labels
        assert "0.00" in y_labels and "5.00" in y_labels

    @pytest.mark.parametrize(
        "fmt, value, expected",
        [
            ("{:,.0f}", 50_000, "50,000"),
            ("{:.0f}k", 50_000, "50000k"),
            ("{x:.0f}k", 50_000, "50000k"),
            (".3g", 50_000, "5e+04"),
            (".2e", 50_000, "5.00e+04"),
            ("{:.0f}%", 0, "0%"),
            ("{:.0%}", 0, "0%"),
        ],
    )
    def test_unscaled_formats_remain_compatible(self, chart, fmt, value, expected):
        df = pd.DataFrame({"x": [0, 1], "y": [0, max(1, value)]})
        chart.add_data(df, x="x", y="y").format_numbers(y=fmt)
        chart._render()

        formatter = chart.frame.ax.yaxis.get_major_formatter()
        assert formatter(value, 0) == expected

    def test_scales_x_and_y_independently_including_zero_and_negatives(self, chart):
        df = pd.DataFrame(
            {"x": [-1_000_000, 0, 1_500_000], "y": [-100_000, 0, 200_000]}
        )
        (
            chart.add_data(df, x="x", y="y")
            .limit(x=(-1_000_000, 1_500_000), y=(-100_000, 200_000))
            .format_numbers(
                x="{:.1f}M",
                x_divide_by=1_000_000,
                y="{:.0f}k",
                y_divide_by=1_000,
            )
        )
        chart._render()

        ax = chart.frame.ax
        x_labels = [t.get_text() for t in ax.get_xticklabels()]
        y_labels = [t.get_text() for t in ax.get_yticklabels()]
        assert {"-1.0M", "0", "1.5M"}.issubset(x_labels)
        assert {"-100k", "-50k", "0", "50k", "100k"}.issubset(y_labels)
        assert ax.yaxis.get_major_formatter()(-0.0, 0) == "0"
        assert ax.yaxis.get_major_formatter()(-1e-16, 0) == "0"

    def test_scaled_formatting_supports_named_x_prefixed_and_bare_specs(self, chart):
        df = pd.DataFrame({"x": [0, 2_500_000], "y": [0, 1_250_000]})
        chart.add_data(df, x="x", y="y").format_numbers(
            x="${:.1f}M",
            x_divide_by=1_000_000,
            y="{x:,.1f}k",
            y_divide_by=1_000,
        )
        chart._render()

        x_fmt = chart.frame.ax.xaxis.get_major_formatter()
        y_fmt = chart.frame.ax.yaxis.get_major_formatter()
        assert (x_fmt(0, 0), x_fmt(2_500_000, 0)) == ("0", "$2.5M")
        assert (y_fmt(0, 0), y_fmt(1_250_000, 0)) == ("0", "1,250.0k")

        chart.format_numbers(y=",.1f", y_divide_by=1_000)
        chart._render()
        y_fmt = chart.frame.ax.yaxis.get_major_formatter()
        assert (y_fmt(0, 0), y_fmt(1_250_000, 0)) == ("0", "1,250.0")

    def test_scaling_does_not_change_source_data_line_positions_or_limits(self, chart):
        df = pd.DataFrame({"x": [0, 1_000_000, 2_000_000], "y": [0, 50_000, 100_000]})
        expected_df = df.copy()

        (
            chart.add_data(df, x="x", y="y")
            .limit(x=(0, 2_000_000), y=(0, 150_000))
            .format_numbers(
                x="{:.0f}M",
                x_divide_by=1_000_000,
                y="{:.0f}k",
                y_divide_by=1_000,
            )
        )
        chart._render()

        ax = chart.frame.ax
        pd.testing.assert_frame_equal(df, expected_df)
        np.testing.assert_array_equal(ax.lines[0].get_xdata(), [0, 1_000_000, 2_000_000])
        np.testing.assert_array_equal(ax.lines[0].get_ydata(), [0, 50_000, 100_000])
        assert ax.get_xlim() == (0, 2_000_000)
        assert ax.get_ylim() == (0, 150_000)

    def test_overwriting_scaled_format_with_unscaled_format_clears_scaling(self, chart):
        df = pd.DataFrame({"x": [0, 1], "y": [0, 50_000]})
        chart.add_data(df, x="x", y="y")
        chart.format_numbers(y="{:.0f}k", y_divide_by=1_000)
        chart.format_numbers(y="{:,.0f}")
        chart._render()

        assert chart.frame.ax.yaxis.get_major_formatter()(50_000, 0) == "50,000"

    def test_repeated_render_and_save_preserve_scaled_tick_labels(self, chart):
        df = pd.DataFrame({"x": [2010, 2011, 2012], "y": [0, 50_000, 100_000]})
        (
            chart.add_data(df, x="x", y="y")
            .limit(y=(0, 100_000))
            .format_numbers(y="{:.0f}k", y_divide_by=1_000)
        )

        chart._render()
        first_labels = [t.get_text() for t in chart.frame.ax.get_yticklabels()]

        buffer = BytesIO()
        chart.save(buffer, format="png")
        second_labels = [t.get_text() for t in chart.frame.ax.get_yticklabels()]

        assert {"0", "100k"}.issubset(first_labels)
        assert second_labels == first_labels
        assert buffer.getvalue().startswith(b"\x89PNG")

    @pytest.mark.parametrize(
        "kwargs",
        [
            {"y": "{x/1000:.0f}k"},
            {"y": ""},
            {"y": 123},
            {"x_divide_by": 1_000},
            {"y_divide_by": 1_000},
            {"y": "{:.0f}k", "y_divide_by": 0},
            {"y": "{:.0f}k", "y_divide_by": -1_000},
            {"y": "{:.0f}k", "y_divide_by": True},
            {"y": "{:.0f}k", "y_divide_by": np.bool_(True)},
            {"y": "{:.0f}k", "y_divide_by": float("nan")},
            {"y": "{:.0f}k", "y_divide_by": float("inf")},
            {"y": "{:.0f}k", "y_divide_by": "thousands"},
        ],
    )
    def test_rejects_invalid_format_or_divisor(self, chart, kwargs):
        with pytest.raises(ValueError):
            chart.format_numbers(**kwargs)

    def test_invalid_y_does_not_partially_update_x(self, chart):
        chart.format_numbers(x="{:.0f}")
        with pytest.raises(ValueError):
            chart.format_numbers(x="{:.2f}", y="{:.0f}k", y_divide_by=-10)

        df = pd.DataFrame({"x": [0, 10], "y": [0, 5]})
        chart.add_data(df, x="x", y="y")
        chart._render()
        assert chart.frame.ax.xaxis.get_major_formatter()(10, 0) == "10"

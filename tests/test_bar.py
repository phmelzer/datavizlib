# filepath: tests/test_bar.py
"""Lean tests for BarChart class."""

from io import BytesIO

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest
from matplotlib.colors import to_hex

from datavizlib.charts.bar import BarChart
from datavizlib.theme import EXPLAIN_THEME, EXPLORE_THEME, Theme


@pytest.fixture
def df():
    return pd.DataFrame({"category": ["A", "B", "C"], "sales": [10, 20, 30]})


def make_chart(**kwargs):
    return BarChart(
        title="Title",
        subtitle="Subtitle",
        footnote="Footnote",
        category_label="Category",
        value_label="Value",
        **kwargs,
    )


@pytest.fixture
def chart():
    instance = make_chart()
    yield instance
    plt.close(instance.frame.fig)


class TestBarChartInit:
    """Unit tests for the BarChart constructor."""

    def test_init_maps_labels_to_axes_by_orientation(self):
        horizontal = make_chart(orientation="horizontal")

        assert horizontal.frame.x_label == "Value"
        assert horizontal.frame.y_label == "Category"

    @pytest.mark.parametrize(
        "kwargs",
        [
            {"orientation": "diagonal"},
            {"group_width": 0},
            {"inner_gap": -0.1},
            {"stacked": "yes"},
        ],
    )
    def test_init_rejects_invalid_settings(self, kwargs):
        with pytest.raises(ValueError):
            make_chart(**kwargs)


class TestBarChartAddData:
    """Unit tests for the BarChart.add_data method."""

    def test_add_data_appends_series_with_defaults(self, chart, df):
        chart.add_data(df, category="category", value="sales")

        item = chart.series[0]
        assert item.df is df
        assert (item.x, item.y) == ("category", "sales")
        assert item.label is None
        assert item.style == {"alpha": 1.0}

    def test_add_data_returns_self_for_chaining(self, chart, df):
        assert chart.add_data(df, category="category", value="sales") is chart

    def test_add_data_uses_the_same_default_color_for_all_series(self, chart, df):
        chart.add_data(df, category="category", value="sales")
        chart.add_data(df, category="category", value="sales")

        assert [item.color for item in chart.series] == [
            chart._stylist.theme.data_color,
            chart._stylist.theme.data_color,
        ]

    def test_add_data_keeps_explicit_per_bar_colors(self, chart, df):
        colors = ["#FF0000", "#00FF00", "#0000FF"]

        chart.add_data(df, category="category", value="sales", color=colors)

        assert chart.series[0].color == colors

    def test_add_data_rejects_non_dataframe(self, chart):
        with pytest.raises(ValueError, match="DataFrame"):
            chart.add_data([1, 2, 3], category="a", value="b")

    def test_add_data_rejects_missing_column(self, chart, df):
        with pytest.raises(ValueError, match="nope"):
            chart.add_data(df, category="category", value="nope")

        assert chart.series == []

    def test_add_data_rejects_duplicate_categories(self, chart):
        df = pd.DataFrame({"category": ["A", "A"], "sales": [1, 2]})

        with pytest.raises(ValueError, match="unique"):
            chart.add_data(df, category="category", value="sales")

    def test_add_data_rejects_mismatched_categories(self, chart, df):
        chart.add_data(df, category="category", value="sales")

        with pytest.raises(ValueError, match="same categories"):
            chart.add_data(df.iloc[::-1], category="category", value="sales")


class TestBarChartDrawMarks:
    """Unit tests for the BarChart._draw_marks method."""

    def test_draw_marks_without_data_raises(self, chart):
        with pytest.raises(ValueError, match="No data added"):
            chart._draw_marks()

    def test_draw_marks_draws_one_container_per_series(self, chart, df):
        chart.add_data(df, category="category", value="sales")
        chart.add_data(df, category="category", value="sales")

        chart._draw_marks()

        ax = chart.frame.ax
        assert len(ax.containers) == 2
        assert all(len(container) == 3 for container in ax.containers)
        assert [t.get_text() for t in ax.get_xticklabels()] == ["A", "B", "C"]
        assert len(chart._mark_artists) == 2

    def test_draw_marks_stacks_series_on_previous_values(self, df):
        chart = make_chart(stacked=True)
        chart.add_data(df, category="category", value="sales")
        chart.add_data(df, category="category", value="sales")

        chart._draw_marks()

        assert [bar.get_y() for bar in chart.frame.ax.containers[1]] == [10, 20, 30]

    def test_draw_marks_horizontal_puts_categories_on_y_axis(self, df):
        chart = make_chart(orientation="horizontal")
        chart.add_data(df, category="category", value="sales")

        chart._draw_marks()

        ax = chart.frame.ax
        assert [bar.get_width() for bar in ax.containers[0]] == [10, 20, 30]
        assert [t.get_text() for t in ax.get_yticklabels()] == ["A", "B", "C"]

    def test_draw_marks_follows_category_order(self, chart, df):
        chart.add_data(df, category="category", value="sales")
        chart.order_categories(["C", "A", "B"])

        chart._draw_marks()

        ax = chart.frame.ax
        assert [t.get_text() for t in ax.get_xticklabels()] == ["C", "A", "B"]
        assert [bar.get_height() for bar in ax.containers[0]] == [30, 10, 20]

    def test_draw_marks_adds_legend_only_when_labelled(self, chart, df):
        chart.add_data(df, category="category", value="sales")
        chart._draw_marks()
        assert chart.frame.ax.get_legend() is None

        chart.add_data(df, category="category", value="sales", label="Sales")
        chart._draw_marks()
        assert chart.frame.ax.get_legend() is not None


class TestBarChartHighlight:
    """Unit tests for the BarChart.highlight method."""

    @pytest.mark.parametrize(
        "look, theme", [("explore", EXPLORE_THEME), ("explain", EXPLAIN_THEME)]
    )
    @pytest.mark.parametrize("kwargs", [{}, {"color": None}])
    def test_highlight_defaults_to_theme_color(self, df, look, theme, kwargs):
        chart = make_chart(look=look)
        chart.add_data(df, category="category", value="sales", color="#808080")

        assert chart.highlight(["B"], **kwargs) is chart
        chart._render()

        assert chart.series[0].color == ["#808080", theme.highlight_color, "#808080"]
        assert [to_hex(bar.get_facecolor()) for bar in chart.frame.ax.patches] == [
            "#808080", theme.highlight_color.lower(), "#808080",
        ]

    def test_highlight_reads_custom_theme_color(self, df):
        custom_theme = Theme(name="custom", highlight_color="#123456")
        chart = make_chart(theme=custom_theme)
        chart.add_data(df, category="category", value="sales")

        chart.highlight(["B"])

        assert chart.series[0].color == [
            custom_theme.data_color, "#123456", custom_theme.data_color,
        ]

    def test_explicit_highlight_overrides_theme_color(self, df):
        chart = make_chart(theme=Theme(name="custom", highlight_color="#123456"))
        chart.add_data(df, category="category", value="sales")

        chart.highlight(["B"], color="#FF0000")

        assert chart.series[0].color[1] == "#FF0000"

    def test_default_highlight_respects_series_selection_and_category_order(self, chart, df):
        chart.add_data(df, category="category", value="sales")
        other = df.assign(forecast=[12, 22, 32])
        chart.add_data(other, category="category", value="forecast", color="#808080")

        chart.highlight(["B"], value="sales")
        chart.order_categories(["C", "A", "B"])
        chart._render()

        assert chart.series[1].color == "#808080"
        assert to_hex(chart.frame.ax.containers[0][-1].get_facecolor()) == EXPLAIN_THEME.highlight_color.lower()
        assert all(
            to_hex(bar.get_facecolor()) == "#808080"
            for bar in chart.frame.ax.containers[1]
        )

    def test_invalid_explicit_color_does_not_change_series(self, chart, df):
        chart.add_data(df, category="category", value="sales")
        original_color = chart.series[0].color

        with pytest.raises(ValueError, match="color"):
            chart.highlight(["B"], color="invalid")

        assert chart.series[0].color == original_color

    def test_highlight_recolors_only_selected_bars(self, chart, df):
        chart.add_data(df, category="category", value="sales", color="#808080")

        chart.highlight(["B"], color="#FF0000")

        assert chart.series[0].color == ["#808080", "#FF0000", "#808080"]

    def test_highlight_rejects_unknown_category(self, chart, df):
        chart.add_data(df, category="category", value="sales")

        with pytest.raises(ValueError, match="not found"):
            chart.highlight(["Z"], color="#FF0000")


class TestBarChartFormatNumbers:
    """Unit and rendering tests for BarChart.format_numbers."""

    def test_exercise_2_2_bar_chart_scales_y_ticks_to_thousands(self, chart):
        df = pd.DataFrame(
            {
                "Campaign Year": [str(y) for y in range(2010, 2020)],
                "Meals Served": [
                    40139, 127020, 168193, 153115, 202102,
                    232897, 277912, 205350, 233389, 232797,
                ],
            }
        )
        expected_df = df.copy()
        (
            chart.add_data(df, category="Campaign Year", value="Meals Served")
            .limit(value=(0, 300_000))
            .format_numbers(value="{:.0f}k", divide_by=1_000)
        )
        chart._render()

        ax = chart.frame.ax
        assert [t.get_text() for t in ax.get_yticklabels()] == [
            "0", "50k", "100k", "150k", "200k", "250k", "300k",
        ]
        pd.testing.assert_frame_equal(df, expected_df)
        assert [bar.get_height() for bar in ax.containers[0]] == df["Meals Served"].tolist()
        assert ax.get_ylim() == (0, 300_000)

    def test_horizontal_bar_chart_scales_x_value_axis_and_preserves_widths_and_limits(self):
        df = pd.DataFrame(
            {"category": ["A", "B", "C"], "sales": [-500_000, 0, 1_500_000]}
        )
        chart = make_chart(orientation="horizontal")
        try:
            (
                chart.add_data(df, category="category", value="sales")
                .limit(value=(-1_000_000, 2_000_000))
                .format_numbers(value="{:.1f}M", divide_by=1_000_000)
            )
            chart._render()

            ax = chart.frame.ax
            x_labels = [t.get_text() for t in ax.get_xticklabels()]
            assert {"-1.0M", "-0.5M", "0", "0.5M", "1.5M", "2.0M"}.issubset(x_labels)
            assert [t.get_text() for t in ax.get_yticklabels()] == ["A", "B", "C"]
            assert [bar.get_width() for bar in ax.containers[0]] == [-500_000, 0, 1_500_000]
            assert ax.get_xlim() == (-1_000_000, 2_000_000)
        finally:
            plt.close(chart.frame.fig)

    def test_unscaled_formats_preserve_zero_suffix_and_scientific_notation(self, chart):
        df = pd.DataFrame({"category": ["A", "B"], "sales": [0, 50_000]})
        chart.add_data(df, category="category", value="sales")

        chart.format_numbers(value="{:.0f}%")
        chart._render()
        assert chart.frame.ax.yaxis.get_major_formatter()(0, 0) == "0%"
        assert chart.frame.ax.yaxis.get_major_formatter()(50, 0) == "50%"

        chart.format_numbers(value=".2e")
        chart._render()
        assert chart.frame.ax.yaxis.get_major_formatter()(50_000, 0) == "5.00e+04"

    def test_repeated_render_and_save_keep_scaled_tick_labels(self, chart):
        df = pd.DataFrame({"category": ["A", "B"], "sales": [50_000, 100_000]})
        assert (
            chart.add_data(df, category="category", value="sales")
            .limit(value=(0, 300_000))
            .format_numbers(value="{:.0f}k", divide_by=1_000)
            is chart
        )

        chart._render()
        first_labels = [t.get_text() for t in chart.frame.ax.get_yticklabels()]

        buffer = BytesIO()
        chart.save(buffer, format="png")
        second_labels = [t.get_text() for t in chart.frame.ax.get_yticklabels()]

        assert {"0", "50k", "100k"}.issubset(first_labels)
        assert second_labels == first_labels
        assert buffer.getvalue().startswith(b"\x89PNG")

    @pytest.mark.parametrize(
        "kwargs",
        [
            {"value": "{x/1000:.0f}k"},
            {"value": ""},
            {"divide_by": 1_000},
            {"value": "{:.0f}k", "divide_by": 0},
            {"value": "{:.0f}k", "divide_by": -100},
            {"value": "{:.0f}k", "divide_by": True},
            {"value": "{:.0f}k", "divide_by": np.bool_(False)},
            {"value": "{:.0f}k", "divide_by": float("nan")},
            {"value": "{:.0f}k", "divide_by": float("inf")},
            {"value": "{:.0f}k", "divide_by": "thousands"},
        ],
    )
    def test_rejects_invalid_value_format_or_divisor(self, chart, kwargs):
        with pytest.raises(ValueError):
            chart.format_numbers(**kwargs)

    def test_rejects_x_and_y_arguments(self, chart):
        with pytest.raises(TypeError):
            chart.format_numbers(y="{:,.0f}")
        with pytest.raises(TypeError):
            chart.format_numbers("{:,.0f}")

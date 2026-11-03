# filepath: tests/test_bar.py
"""Lean tests for BarChart class."""

import matplotlib

matplotlib.use("Agg")

import pandas as pd
import pytest

from datavizlib.charts.bar import BarChart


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
    return make_chart()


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

    def test_add_data_cycles_palette_for_default_colors(self, chart, df):
        palette = chart._stylist.color_palette

        chart.add_data(df, category="category", value="sales")
        chart.add_data(df, category="category", value="sales")

        assert [item.color for item in chart.series] == palette[:2]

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

    def test_highlight_recolors_only_selected_bars(self, chart, df):
        chart.add_data(df, category="category", value="sales", color="#808080")

        chart.highlight(["B"], color="#FF0000")

        assert chart.series[0].color == ["#808080", "#FF0000", "#808080"]

    def test_highlight_rejects_unknown_category(self, chart, df):
        chart.add_data(df, category="category", value="sales")

        with pytest.raises(ValueError, match="not found"):
            chart.highlight(["Z"], color="#FF0000")

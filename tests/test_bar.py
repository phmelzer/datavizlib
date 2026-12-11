# filepath: tests/test_bar.py
"""Lean tests for BarChart class."""

import matplotlib

matplotlib.use("Agg")

import pandas as pd
import pytest
import numpy as np
from io import BytesIO
from matplotlib.colors import to_hex, to_rgba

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

    @pytest.mark.parametrize("kwargs", [
        {"bordercolor": "invalid"}, {"borderwidth": -1},
    ])
    def test_invalid_borders_report_public_parameter_names(self, chart, df, kwargs):
        with pytest.raises(ValueError, match=next(iter(kwargs))):
            chart.add_data(df, category="category", value="sales", **kwargs)
        assert chart.series == []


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

        assert chart.series[0].color == "#808080"
        assert [to_hex(bar.get_facecolor()) for bar in chart.frame.ax.patches] == [
            "#808080", theme.highlight_color.lower(), "#808080",
        ]

    @pytest.mark.parametrize("kwargs", [
        {}, {"borderwidth": 3}, {"bordercolor": "navy"}, {"opacity": 0.5},
    ])
    def test_highlight_reads_custom_theme_color(self, df, kwargs):
        custom_theme = Theme(name="custom", highlight_color="#123456")
        chart = make_chart(theme=custom_theme)
        chart.add_data(df, category="category", value="sales")

        chart.highlight(["B"], **kwargs)
        chart._render()
        assert [to_hex(bar.get_facecolor()) for bar in chart.frame.ax.patches] == [
            custom_theme.data_color.lower(), "#123456", custom_theme.data_color.lower(),
        ]

    def test_explicit_highlight_overrides_theme_color(self, df):
        chart = make_chart(theme=Theme(name="custom", highlight_color="#123456"))
        chart.add_data(df, category="category", value="sales")

        chart.highlight(["B"], color="#FF0000")
        chart._render()
        assert to_hex(chart.frame.ax.patches[1].get_facecolor()) == "#ff0000"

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
        chart._render()
        assert [to_hex(bar.get_facecolor()) for bar in chart.frame.ax.patches] == [
            "#808080", "#ff0000", "#808080",
        ]

    def test_highlight_rejects_unknown_category(self, chart, df):
        chart.add_data(df, category="category", value="sales")

        with pytest.raises(ValueError, match="not found"):
            chart.highlight(["Z"], color="#FF0000")

    def test_border_overrides_keep_default_highlight_fill_and_merge_with_later_calls(self, chart, df):
        chart.add_data(
            df, category="category", value="sales",
            color=["red", "green", "blue"], bordercolor="black", borderwidth=1,
        )
        chart.highlight(["B"], bordercolor="navy", borderwidth=3)
        chart.highlight(["B"], opacity=0.5)
        chart._render()
        first, selected, last = chart.frame.ax.patches
        assert to_hex(selected.get_facecolor()) == chart.theme.highlight_color.lower()
        assert to_hex(selected.get_edgecolor()) == to_hex("navy")
        assert selected.get_linewidth() == 3
        assert selected.get_alpha() == 0.5
        assert first.get_linewidth() == last.get_linewidth() == 1
        assert first.get_alpha() == last.get_alpha() == 1

    @pytest.mark.parametrize("color", ["red", "none"])
    def test_later_highlights_preserve_explicit_fill_and_border(self, chart, df, color):
        chart.add_data(df, category="category", value="sales")
        chart.highlight(["B"], color=color, bordercolor="navy", borderwidth=3)
        chart.highlight(["B"], opacity=0.5)
        chart.highlight(["B"])
        chart._render()

        first, selected, last = chart.frame.ax.patches
        assert selected.get_facecolor() == to_rgba(color, alpha=0.5)
        assert selected.get_edgecolor() == to_rgba("navy", alpha=0.5)
        assert selected.get_linewidth() == 3
        assert selected.get_alpha() == 0.5
        assert to_hex(first.get_facecolor()) == chart.theme.data_color.lower()
        assert to_hex(last.get_facecolor()) == chart.theme.data_color.lower()

    def test_transparent_fill_keeps_visible_border(self, chart, df):
        chart.add_data(df, category="category", value="sales")
        chart.highlight(value="sales", color="none", bordercolor="navy", borderwidth=2)
        chart._render()
        assert all(bar.get_facecolor()[3] == 0 for bar in chart.frame.ax.patches)
        assert all(bar.get_edgecolor() == to_rgba("navy") for bar in chart.frame.ax.patches)

    def test_highlights_select_multiple_series_and_follow_source_order(self, chart, df):
        chart.add_data(df, category="category", value="sales")
        other = df.assign(forecast=[11, 22, 33])
        chart.add_data(other, category="category", value="forecast", color="green")
        chart.highlight(["B"], value=["sales", "forecast"])
        df.sort_values("category", ascending=False, inplace=True)
        other.sort_values("category", ascending=False, inplace=True)
        chart.order_categories(["B", "A", "C"])
        chart._render()
        for container in chart.frame.ax.containers:
            assert to_hex(container[0].get_facecolor()) == chart.theme.highlight_color.lower()
        assert to_hex(chart.frame.ax.containers[1][1].get_facecolor()) == to_hex("green")

    @pytest.mark.parametrize("kwargs", [
        {"categories": []}, {"categories": "A"}, {"value": ["sales", "missing"]},
        {"bordercolor": "invalid"}, {"borderwidth": -1}, {"opacity": 1.1},
    ])
    def test_invalid_settings_leave_existing_highlights_unchanged(self, chart, df, kwargs):
        chart.add_data(df, category="category", value="sales")
        chart.highlight(["A"])
        with pytest.raises(ValueError):
            chart.highlight(**kwargs)
        chart._render()
        assert [to_hex(bar.get_facecolor()) for bar in chart.frame.ax.patches] == [
            chart.theme.highlight_color.lower(),
            chart.theme.data_color.lower(),
            chart.theme.data_color.lower(),
        ]


class TestBarChartLabel:
    @pytest.mark.parametrize("orientation", ["vertical", "horizontal"])
    @pytest.mark.parametrize("stacked", [False, True])
    @pytest.mark.parametrize("placement", ["inside", "outside"])
    def test_label_geometry_includes_negative_and_zero_segments(
        self, orientation, stacked, placement
    ):
        data = pd.DataFrame({
            "category": ["A", "B", "C"],
            "first": [10, -6, 0],
            "second": [4, -2, 0],
        })
        chart = make_chart(orientation=orientation, stacked=stacked)
        chart.add_data(data, category="category", value="first")
        chart.add_data(data, category="category", value="second")
        chart.order_categories(["C", "A", "B"])
        chart.label(value="second", placement=placement, spacing=7)
        chart._render()

        category_offset = 0 if stacked else 0.204
        if placement == "inside":
            texts = ["4", "-2"]
            values = [12, -7] if stacked else [2, -1]
            categories = [1 + category_offset, 2 + category_offset]
            offsets = [(0, 0), (0, 0)]
        else:
            texts = ["0", "4", "-2"]
            values = [0, 14, -8] if stacked else [0, 4, -2]
            categories = [category_offset, 1 + category_offset, 2 + category_offset]
            offsets = [(0, 7), (0, 7), (0, -7)]
            if orientation == "horizontal":
                offsets = [(7, 0), (7, 0), (-7, 0)]
        expected = list(zip(categories, values))
        if orientation == "horizontal":
            expected = list(zip(values, categories))

        labels = chart.frame.ax.texts
        assert [label.get_text() for label in labels] == texts
        np.testing.assert_allclose([label.xy for label in labels], expected)
        assert [label.get_position() for label in labels] == offsets
        if placement == "outside":
            if orientation == "horizontal":
                assert [label.get_ha() for label in labels] == ["left", "left", "right"]
            else:
                assert [label.get_va() for label in labels] == ["bottom", "bottom", "top"]

    @pytest.mark.parametrize("placement", ["inside", "outside"])
    def test_label_content_column_styling_and_ordering(self, df, placement):
        data = df.assign(caption=["Above target", None, "Leading"], pct=[0.1, 0.2, 0.3])
        theme = Theme(name="custom", font_family="monospace", tick_label_size=9)
        chart = make_chart(theme=theme)
        chart.add_data(data, category="category", value="pct", label="Share")
        chart.label(
            text="{series}: {value:.0%} - {label}", label_column="caption",
            color="navy", fontsize=11, fontweight="bold", placement=placement,
        )
        chart.label(fontsize=12)
        chart.highlight(["C"])
        chart.order_categories(["C", "A", "B"])
        chart._render()
        labels = chart.frame.ax.texts
        assert [label.get_text() for label in labels] == [
            "Share: 30% - Leading", "Share: 10% - Above target",
        ]
        assert all(label.get_color() == "navy" for label in labels)
        assert all(label.get_fontfamily() == ["monospace"] for label in labels)
        assert all(label.get_fontsize() == 12 for label in labels)
        assert all(label.get_fontweight() == "bold" for label in labels)

    def test_custom_column_defaults_and_numeric_column_templates(self, chart, df):
        chart.add_data(df.assign(caption=["First", None, "Last"]), category="category", value="sales")
        chart.label(label_column="caption")
        chart.label(["C"], label_column="sales", text="{label:.1f}")
        chart._render()
        assert [label.get_text() for label in chart.frame.ax.texts] == ["First", "30.0"]

    def test_default_placement_and_labeling_do_not_highlight(self, df):
        for stacked, expected in [(False, (0, 6)), (True, (0, 0))]:
            chart = make_chart(stacked=stacked)
            chart.add_data(df, category="category", value="sales")
            assert chart.label() is chart
            chart._render()
            assert chart.frame.ax.texts[0].get_position() == expected
            assert all(
                to_hex(bar.get_facecolor()) == chart.theme.data_color.lower()
                for bar in chart.frame.ax.patches
            )
            expected_color = "#000000" if stacked else chart.theme.axis_color.lower()
            assert all(
                to_hex(label.get_color()) == expected_color
                for label in chart.frame.ax.texts
            )

    def test_inside_label_colors_follow_highlighted_fills_and_ordering(self, df):
        chart = make_chart(stacked=True)
        chart.add_data(
            df, category="category", value="sales",
            color=["navy", "lightgrey", "black"],
        )
        chart.highlight(["C"], color="yellow")
        chart.label()
        chart.order_categories(["C", "A", "B"])
        chart._render()

        assert [label.get_text() for label in chart.frame.ax.texts] == ["30", "10", "20"]
        assert [to_hex(label.get_color()) for label in chart.frame.ax.texts] == [
            "#000000", "#ffffff", "#000000",
        ]

        chart.highlight(["A"], color="yellow")
        chart.save(BytesIO(), format="svg")
        assert len(chart.frame.ax.texts) == 3
        assert all(
            to_hex(label.get_color()) == "#000000"
            for label in chart.frame.ax.texts
        )

    @pytest.mark.parametrize(
        "fill, opacity, axes_background, figure_background, expected",
        [
            ("navy", 0.1, "white", "white", "#000000"),
            ("none", 1, "navy", "white", "#ffffff"),
            ("none", 1, "none", "navy", "#ffffff"),
        ],
    )
    def test_inside_label_colors_account_for_visible_background(
        self, df, fill, opacity, axes_background, figure_background, expected
    ):
        theme = Theme(
            name="custom",
            axes_background=axes_background,
            figure_background=figure_background,
        )
        chart = make_chart(theme=theme)
        chart.add_data(df, category="category", value="sales", color=fill, alpha=opacity)
        chart.label(placement="inside")
        chart._render()

        assert all(
            to_hex(label.get_color()) == expected
            for label in chart.frame.ax.texts
        )

    def test_label_validation_is_atomic_across_series(self, chart, df):
        chart.add_data(df.assign(caption=["a", "b", "c"]), category="category", value="sales")
        chart.add_data(df, category="category", value="sales")
        with pytest.raises(ValueError, match="Label column"):
            chart.label(label_column="caption")
        assert all(item.labels == [] for item in chart.series)

    @pytest.mark.parametrize("kwargs", [
        {"categories": ["missing"]}, {"placement": "above"}, {"text": "{unknown}"},
        {"decimals": 1, "text": "{value:.0f}"}, {"text": "{value:invalid}"},
        {"color": "invalid"}, {"fontsize": -1}, {"fontweight": "invalid"},
    ])
    def test_invalid_labels_do_not_change_configuration(self, chart, df, kwargs):
        chart.add_data(df, category="category", value="sales")
        with pytest.raises(ValueError):
            chart.label(**kwargs)
        assert chart.series[0].labels == []

    def test_repeated_exports_replace_overlapping_labels_without_duplicate_artists(self, chart, df):
        chart.add_data(df, category="category", value="sales")
        chart.label().label(["B"], text="{series}: {value}")
        chart.highlight(["B"])
        for _ in range(2):
            chart.save(BytesIO(), format="png")
            assert len(chart.frame.ax.containers) == 1
            assert len(chart.frame.ax.patches) == 3
            assert [label.get_text() for label in chart.frame.ax.texts] == ["10", "sales: 20", "30"]

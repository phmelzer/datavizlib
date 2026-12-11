# filepath: tests/test_line.py
"""Lean tests for LineChart class."""

import matplotlib

matplotlib.use("Agg")

import pandas as pd
import pytest
from io import BytesIO
from matplotlib.colors import to_hex

from datavizlib.charts.line import LineChart
from datavizlib.theme import Theme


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


class TestLineChartLabel:
    """Direct labels through the public API."""

    def test_label_at_annotates_last_selected_value(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.label(at=df["year"].iloc[[-1]], decimals=1)

        chart._render()

        texts = [t.get_text() for t in chart.frame.ax.texts]
        assert texts == ["130.0"]


    def test_labels_selected_series_with_names_and_values(self, chart, df):
        chart.add_data(df, x="year", y="sales", label="Sales")
        chart.add_data(df.assign(other=[1, 2, 3]), x="year", y="other")
        assert chart.label(
            y="sales", at=df["year"].iloc[[0, -1]], text="{series}: {value:.1f}",
            color="navy", fontsize=12, fontweight="bold", spacing=9,
        ) is chart
        chart._render()
        labels = chart.frame.ax.texts
        assert [text.get_text() for text in labels] == ["Sales: 100.0", "Sales: 130.0"]
        assert [text.xy for text in labels] == [(2020, 100), (2022, 130)]
        assert all(text.get_color() == "navy" for text in labels)
        assert all(text.get_fontsize() == 12 for text in labels)
        assert all(text.get_fontweight() == "bold" for text in labels)

    def test_custom_columns_and_overlapping_calls_replace_labels(self, chart, df):
        chart.add_data(df.assign(caption=["Start", None, "Finish"]), x="year", y="sales")
        chart.label(label_column="caption")
        chart.label(at=[2022], text="{series}: {value}", offset=(0, 8))
        chart._render()
        assert [t.get_text() for t in chart.frame.ax.texts] == ["Start", "sales: 130"]
        assert chart.frame.ax.texts[-1].get_position() == (0, 8)

    @pytest.mark.parametrize("kwargs", [
        {"at": [1999]}, {"at": []}, {"at": "2020"},
        {"decimals": 1, "text": "{value:.0f}"},
        {"text": "{unknown}"}, {"text": "{label}"}, {"label_column": "missing"},
        {"text": "{value:invalid}"}, {"fontsize": 0}, {"spacing": -1},
    ])
    def test_invalid_labels_do_not_change_configuration(self, chart, df, kwargs):
        chart.add_data(df, x="year", y="sales")
        with pytest.raises(ValueError):
            chart.label(**kwargs)
        assert chart.series[0].labels == []

    def test_duplicate_at_values_do_not_duplicate_marks_and_missing_values_are_skipped(self, chart, df):
        chart.add_data(df.iloc[:1], x="year", y="sales")
        selected = df["year"].iloc[[0, 0]]
        chart.highlight(at=selected).label(at=selected)
        chart._render()
        assert len(chart.frame.ax.texts) == 1
        assert len(chart.frame.ax.lines) == 2
        missing = chart.series[0].df.copy()
        missing["sales"] = float("nan")
        chart.series[0].df = missing
        chart._render()
        assert len(chart.frame.ax.texts) == 0
        assert len(chart.frame.ax.lines) == 1

    def test_negative_offset_places_selected_label_to_the_left(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.label(at=[2020], offset=(-9, 0))
        chart._render()
        label = chart.frame.ax.texts[0]
        assert label.xy == (2020, 100)
        assert label.get_position() == (-9, 0)
        assert label.get_ha() == "right"

    def test_labels_follow_point_colors_unless_explicitly_overridden(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.highlight(at=[2021], color="red")
        chart.label(at=[2020, 2021])
        chart._render()
        assert [label.get_color() for label in chart.frame.ax.texts] == [
            chart.theme.data_color, "red",
        ]

        chart.label(at=[2021], color="navy")
        chart.highlight(at=[2021], color="green")
        chart.save(BytesIO(), format="svg")
        assert [label.get_color() for label in chart.frame.ax.texts] == [
            chart.theme.data_color, "navy",
        ]

    def test_automatic_labels_clear_the_line_and_selected_markers(self):
        data = pd.DataFrame({
            "quarter": ["Q1", "Q2", "Q3", "Q4"],
            "completion": [0.91, 0.88, 0.86, 0.83],
        })
        chart = LineChart(look="explore", x_label="Quarter", y_label="Completion rate")
        chart.add_data(data, x="quarter", y="completion")
        chart.highlight(at=["Q2", "Q4"], markerbordercolor="navy", marker="X", markersize=8)
        chart.label(at=["Q2", "Q4"], format="percent", decimals=0)
        chart.limit(y=(0.80, 0.95))
        chart._render()
        renderer = chart.frame.fig._get_renderer()
        assert [label.get_text() for label in chart.frame.ax.texts] == ["88%", "83%"]
        for label in chart.frame.ax.texts:
            bounds = label.get_window_extent(renderer)
            for line in chart.frame.ax.lines:
                path = line.get_transform().transform_path(line.get_path())
                stroke = renderer.points_to_pixels(line.get_linewidth() / 2)
                assert not path.intersects_bbox(bounds.padded(stroke), filled=False)
            anchor = chart.frame.ax.transData.transform(
                (chart.frame.ax.convert_xunits(label.xy[0]), label.xy[1])
            )
            marker_radius = renderer.points_to_pixels(8 / 2)
            assert not bounds.overlaps(
                matplotlib.transforms.Bbox.from_extents(
                    anchor[0] - marker_radius, anchor[1] - marker_radius,
                    anchor[0] + marker_radius, anchor[1] + marker_radius,
                )
            )

    @pytest.mark.parametrize("values", [
        [0, 1, 2], [2, 1, 0], [1, 1, 1], [0, 100, 0],
    ])
    def test_automatic_placement_uses_text_bounds_and_other_series(self, values):
        data = pd.DataFrame({
            "x": [0, 1, 2], "y": values, "other": [values[1] + 0.04] * 3,
        })
        chart = LineChart(look="explore")
        chart.add_data(data, x="x", y="y")
        chart.add_data(data, x="x", y="other")
        chart.label(at=[1], y="y", text="A longer label", fontsize=14)
        chart._render()
        label = chart.frame.ax.texts[0]
        renderer = chart.frame.fig._get_renderer()
        bounds = label.get_window_extent(renderer)
        for line in chart.frame.ax.lines:
            path = line.get_transform().transform_path(line.get_path())
            assert not path.intersects_bbox(
                bounds.padded(renderer.points_to_pixels(line.get_linewidth() / 2)),
                filled=False,
            )

    def test_explicit_offset_bypasses_automatic_placement(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.label(at=[2021], offset=(6, 0))
        chart._render()
        label = chart.frame.ax.texts[0]
        assert label.get_position() == (6, 0)
        assert label.get_ha() == "left"
        assert label.get_va() == "center"


class TestLineChartHighlight:
    """Whole-series and independent point styling."""

    def test_highlight_at_uses_theme_color_without_changing_line(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        assert chart.highlight(at=df["year"].iloc[[-1]]) is chart

        chart._render()

        line, point = chart.frame.ax.lines
        assert tuple(point.get_xdata()) == (2022,)
        assert tuple(point.get_ydata()) == (130,)
        assert point.get_color() == chart.theme.highlight_color
        assert line.get_color() == chart.theme.data_color

    def test_point_overrides_merge_and_preserve_baseline_markers(self, chart, df):
        chart.add_data(df, x="year", y="sales", marker="o", color="grey")
        chart.highlight(at=[2020, 2021], color="navy", marker="D", markersize=9)
        chart.highlight(
            at=[2021], markerbordercolor="red", markerborderwidth=2, opacity=0.5
        )
        chart._render()
        line, first, second = chart.frame.ax.lines
        assert line.get_markevery() == [2]
        assert first.get_marker() == second.get_marker() == "D"
        assert first.get_markersize() == second.get_markersize() == 9
        assert first.get_color() == second.get_color() == "navy"
        assert second.get_markeredgecolor() == "red"
        assert second.get_markeredgewidth() == 2
        assert second.get_alpha() == 0.5
        assert first.get_alpha() == 1
        assert line.get_color() == "grey"

    def test_highlight_whole_series_leaves_other_series_unchanged(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.add_data(df.assign(other=[1, 2, 3]), x="year", y="other")
        chart.highlight(y=["sales"], linewidth=4, linestyle="dashed")
        chart._render()
        first, second = chart.frame.ax.lines
        assert first.get_linewidth() == 4
        assert first.get_linestyle() == "--"
        assert first.get_color() == chart.theme.highlight_color
        assert second.get_color() == chart.theme.data_color
        assert second.get_linewidth() == 2

    @pytest.mark.parametrize("at", [None, [2021]])
    def test_styling_does_not_suppress_theme_highlight_color(self, df, at):
        chart = LineChart(
            look="explore", theme=Theme(name="custom", highlight_color="navy")
        )
        chart.add_data(
            df, x="year", y="sales", color="green", marker="s", alpha=0.5
        )
        chart.highlight(at=at, markersize=9)
        chart._render()

        highlighted = chart.frame.ax.lines[-1]
        assert highlighted.get_color() == "navy"
        assert highlighted.get_marker() == "s"
        assert highlighted.get_markersize() == 9
        assert highlighted.get_alpha() == 0.5
        if at is not None:
            baseline = chart.frame.ax.lines[0]
            assert baseline.get_color() == "green"
            assert baseline.get_markersize() == 6

    @pytest.mark.parametrize("at", [None, [2021]])
    def test_later_style_overrides_preserve_explicit_highlight_color(self, chart, df, at):
        chart.add_data(df, x="year", y="sales")
        chart.highlight(at=at, color="red")
        chart.highlight(at=at, markersize=9)
        chart.highlight(at=at)
        chart._render()

        highlighted = chart.frame.ax.lines[-1]
        assert highlighted.get_color() == "red"
        assert highlighted.get_markersize() == 9

    def test_linewidth_override_preserves_other_highlight_settings(self, chart, df):
        chart.add_data(
            df, x="year", y="sales", linestyle="dotted", marker="D",
            markersize=8, alpha=0.5,
        )
        chart.highlight(color="red", markerbordercolor="black", markerborderwidth=2)
        chart.highlight(linewidth=3)
        chart._render()

        line = chart.frame.ax.lines[0]
        assert line.get_linewidth() == 3
        assert line.get_color() == "red"
        assert line.get_linestyle() == ":"
        assert line.get_marker() == "D"
        assert line.get_markersize() == 8
        assert line.get_markeredgecolor() == "black"
        assert line.get_markeredgewidth() == 2
        assert line.get_alpha() == 0.5

    @pytest.mark.parametrize("opacity", [0, 0.5])
    def test_whole_series_opacity_preserves_unselected_series(self, chart, df, opacity):
        chart.add_data(df, x="year", y="sales", alpha=0.75)
        chart.add_data(df.assign(other=[1, 2, 3]), x="year", y="other")
        chart.highlight(y="sales", opacity=opacity)
        chart.highlight(y="sales", linewidth=3, opacity=None)
        chart._render()

        selected, other = chart.frame.ax.lines
        assert selected.get_alpha() == opacity
        assert selected.get_linewidth() == 3
        assert other.get_alpha() == 1
        assert other.get_linewidth() == 2

    @pytest.mark.parametrize("kwargs", [
        {"at": [1999]}, {"at": []}, {"at": "2020"}, {"y": "missing"},
        {"at": [2020], "linewidth": 3}, {"at": [2020], "linestyle": "dashed"},
        {"color": "invalid"}, {"markersize": -1}, {"opacity": 2},
        {"marker": "invalid"}, {"markerborderwidth": float("nan")},
        {"markerbordercolor": "invalid"},
    ])
    def test_invalid_highlights_do_not_change_configuration(self, chart, df, kwargs):
        chart.add_data(df, x="year", y="sales")
        with pytest.raises(ValueError):
            chart.highlight(**kwargs)
        assert chart.series[0].highlights == []

    def test_show_and_repeated_exports_do_not_duplicate_artists(self, chart, df, monkeypatch):
        chart.add_data(df, x="year", y="sales")
        selected = df["year"].iloc[[0, -1]]
        chart.highlight(at=selected).label(at=selected)
        monkeypatch.setattr("matplotlib.pyplot.show", lambda: None)
        chart.show()
        for output_format in ("png", "svg", "png"):
            chart.save(BytesIO(), format=output_format)
            assert len(chart.frame.ax.lines) == 3
            assert len(chart.frame.ax.texts) == 2

    def test_selection_tracks_values_after_source_reordering(self, chart, df):
        chart.add_data(df, x="year", y="sales")
        chart.highlight(at=[2020]).label(at=[2020])
        df.sort_values("year", ascending=False, inplace=True)
        chart._render()
        assert chart.frame.ax.lines[1].get_xdata().tolist() == [2020]
        assert chart.frame.ax.texts[0].xy == (2020, 100)

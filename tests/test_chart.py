"""Tests for the Chart abstract base class."""

from unittest.mock import MagicMock, call, patch

import pandas as pd
import pytest
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from datavizlib.chart import Chart
from datavizlib.charts.line import LineChart
from datavizlib.charts.bar import BarChart


@pytest.fixture(params=[LineChart, BarChart])
def label_chart(request):
    data = pd.DataFrame({
        "x": ["A", "B"], "y": [0.88, 1234.56], "caption": ["Starting", None],
    })
    chart = request.param(look="explore")
    if isinstance(chart, LineChart):
        chart.add_data(data, x="x", y="y", label="Sales")
    else:
        chart.add_data(data, category="x", value="y", label="Sales")
    yield chart
    plt.close(chart.frame.fig)


class TestChartLabelFormatting:
    @pytest.mark.parametrize("options, expected", [
        ({}, ["0.88", "1234.56"]),
        ({"content": "value"}, ["0.88", "1234.56"]),
        ({"text": "{value}"}, ["0.88", "1234.56"]),
        ({"text": "Value: {value}", "thousands": True}, ["Value: 0.88", "Value: 1,234.56"]),
        ({"text": "{{share}}: {value}", "decimals": 2}, ["{share}: 0.88", "{share}: 1234.56"]),
        ({"format": "percent", "decimals": 1}, ["88.0%", "123456.0%"]),
        ({"format": "number", "decimals": 2, "thousands": True}, ["0.88", "1,234.56"]),
        ({"content": "series"}, ["Sales", "Sales"]),
        ({"content": "both", "thousands": True}, ["Sales: 0.88", "Sales: 1,234.56"]),
    ])
    def test_plain_language_formats_and_content(self, label_chart, options, expected):
        assert label_chart.label(**options) is label_chart
        label_chart._render()
        assert [label.get_text() for label in label_chart.frame.ax.texts] == expected

    def test_custom_text_combines_with_friendly_number_options(self, label_chart):
        label_chart.label(
            text="{series}: {value}", format="number", decimals=1, thousands=True,
        )
        label_chart._render()
        assert [label.get_text() for label in label_chart.frame.ax.texts] == [
            "Sales: 0.9", "Sales: 1,234.6",
        ]

    def test_column_content_and_missing_labels_with_percent_format(self, label_chart):
        label_chart.label(
            label_column="caption", text="{label}: {value}",
            format="percent", decimals=1,
        )
        label_chart._render()
        assert [label.get_text() for label in label_chart.frame.ax.texts] == [
            "Starting: 88.0%",
        ]

    def test_default_precision_preserves_small_and_large_fractional_values(self, label_chart):
        label_chart.series[0].df["y"] = [0.004, 1234567.89]
        label_chart.label(thousands=True)
        label_chart._render()
        assert [label.get_text() for label in label_chart.frame.ax.texts] == [
            "0.004", "1,234,567.89",
        ]

    def test_repeated_labels_merge_only_supplied_settings(self, label_chart):
        label_chart.label(format="percent", decimals=1, color="red", spacing=9)
        if isinstance(label_chart, LineChart):
            label_chart.label(at=["B"], fontsize=12)
            label_chart.label(at=["B"], decimals=2)
        else:
            label_chart.label(categories=["B"], fontsize=12)
            label_chart.label(categories=["B"], decimals=2)
        label_chart.label()
        label_chart._render()

        first, second = label_chart.frame.ax.texts
        assert [first.get_text(), second.get_text()] == ["88.0%", "123456.00%"]
        assert first.get_color() == second.get_color() == "red"
        assert first.get_fontsize() == label_chart.theme.tick_label_size
        assert second.get_fontsize() == 12
        if isinstance(label_chart, BarChart):
            assert first.get_position() == second.get_position() == (0, 9)

    def test_new_selections_use_defaults_without_resetting_existing_labels(self, label_chart):
        if isinstance(label_chart, LineChart):
            label_chart.label(at=["A"], format="percent", decimals=1, color="red")
        else:
            label_chart.label(categories=["A"], format="percent", decimals=1, color="red")
        label_chart.label(fontsize=12)
        label_chart._render()

        first, second = label_chart.frame.ax.texts
        assert [first.get_text(), second.get_text()] == ["88.0%", "1234.56"]
        assert first.get_color() == "red"
        assert second.get_color() == label_chart.theme.data_color
        assert first.get_fontsize() == second.get_fontsize() == 12

    def test_zero_and_false_options_override_previous_choices(self, label_chart):
        label_chart.label(thousands=True, decimals=2, spacing=9)
        label_chart.label(thousands=False, decimals=0, spacing=0)
        label_chart._render()
        assert [label.get_text() for label in label_chart.frame.ax.texts] == ["1", "1235"]
        if isinstance(label_chart, BarChart):
            assert all(label.get_position() == (0, 0) for label in label_chart.frame.ax.texts)

    def test_content_changes_preserve_formatting_and_style(self, label_chart):
        label_chart.label(text="Share: {value}", format="percent", decimals=2, color="red")
        label_chart.label(content="both")
        label_chart._render()
        assert [label.get_text() for label in label_chart.frame.ax.texts] == [
            "Sales: 88.00%", "Sales: 123456.00%",
        ]
        assert all(label.get_color() == "red" for label in label_chart.frame.ax.texts)

    def test_explicit_template_format_replaces_previous_number_options(self, label_chart):
        label_chart.label(format="percent", decimals=2, color="red")
        label_chart.label(text="Value: {value:+.1f}")
        label_chart._render()
        assert [label.get_text() for label in label_chart.frame.ax.texts] == [
            "Value: +0.9", "Value: +1234.6",
        ]
        assert all(label.get_color() == "red" for label in label_chart.frame.ax.texts)

        label_chart.label(text="Value: {value}", decimals=2)
        label_chart._render()
        assert [label.get_text() for label in label_chart.frame.ax.texts] == [
            "Value: 0.88", "Value: 1234.56",
        ]

    def test_conflicting_merged_formats_do_not_partially_update_labels(self, label_chart):
        if isinstance(label_chart, LineChart):
            label_chart.label(at=["A"], text="{value:.1f}")
        else:
            label_chart.label(categories=["A"], text="{value:.1f}")
        before = list(label_chart.series[0].labels)
        with pytest.raises(ValueError, match="format"):
            label_chart.label(decimals=2, color="red")
        assert label_chart.series[0].labels == before
        label_chart._render()
        assert [label.get_text() for label in label_chart.frame.ax.texts] == ["0.9"]

    def test_value_labels_do_not_depend_on_unused_caption_values(self, label_chart):
        label_chart.label(label_column="caption")
        label_chart.label(content="value")
        label_chart._render()
        assert [label.get_text() for label in label_chart.frame.ax.texts] == [
            "0.88", "1234.56",
        ]

    @pytest.mark.parametrize("options", [
        {"format": "currency"}, {"content": "unknown"},
        {"decimals": -1}, {"decimals": 1.5}, {"decimals": True},
        {"thousands": "yes"},
        {"text": "{value:invalid}"},
        {"text": "{series}", "content": "both"},
        {"format": "percent", "text": "{value:.0f}"},
    ])
    def test_invalid_options_do_not_store_labels(self, label_chart, options):
        with pytest.raises(ValueError):
            label_chart.label(**options)
        assert label_chart.series[0].labels == []


def test_chart_cannot_be_instantiated():
    with pytest.raises(TypeError, match="add_data"):
        Chart(title="T", footnote="S")


def test_subclass_without_add_data_cannot_be_instantiated():
    class Incomplete(Chart):
        pass

    with pytest.raises(TypeError, match="add_data"):
        Incomplete(title="T", footnote="S")


def test_concrete_chart_can_be_instantiated():
    assert isinstance(LineChart(look="explore"), Chart)


class TestChartSave:
    """Unit tests for the Chart.save method."""

    def setup_method(self):
        self.chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
        )
        self.render_mock = MagicMock(return_value=(self.chart.frame.fig, self.chart.frame.ax))
        self.savefig_mock = MagicMock()
        self.chart._render = self.render_mock
        self.chart.frame.fig.savefig = self.savefig_mock

    def teardown_method(self):
        del self.chart._render
        del self.chart.frame.fig.savefig

    def test_save_renders_chart_before_saving(self):
        workflow = MagicMock()
        workflow.render.return_value = (self.chart.frame.fig, self.chart.frame.ax)
        self.chart._render = workflow.render
        self.chart.frame.fig.savefig = workflow.savefig

        self.chart.save("out.png")

        assert workflow.mock_calls == [
            call.render(),
            call.savefig("out.png", bbox_inches="tight"),
        ]

    def test_save_renders_chart_once(self):
        self.chart.save("out.png")
        self.render_mock.assert_called_once()

    def test_save_saves_with_default_bbox_inches(self):
        self.chart.save("out.png")
        self.savefig_mock.assert_called_once_with("out.png", bbox_inches="tight")

    def test_save_forwards_custom_kwargs_to_savefig(self):
        self.chart.save("out.png", dpi=300, transparent=True)
        self.savefig_mock.assert_called_once_with(
            "out.png", dpi=300, transparent=True, bbox_inches="tight"
        )

    def test_save_allows_caller_to_override_bbox_inches(self):
        self.chart.save("out.pdf", bbox_inches="standard")
        self.savefig_mock.assert_called_once_with("out.pdf", bbox_inches="standard")

    def test_save_returns_fig_and_ax(self):
        fig, ax = self.chart.save("out.png")
        assert fig is self.chart.frame.fig
        assert ax is self.chart.frame.ax


class TestChartShow:
    """Unit tests for the Chart.show method."""

    def setup_method(self):
        self.chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
        )
        self.workflow = MagicMock()
        self.workflow.render.return_value = (self.chart.frame.fig, self.chart.frame.ax)
        self.workflow.show.return_value = (self.chart.frame.fig, self.chart.frame.ax)
        self.chart._render = self.workflow.render

        self.plt_patch = patch("datavizlib.chart.plt")
        self.plt_mock = self.plt_patch.start()
        self.plt_mock.show = self.workflow.show

    def teardown_method(self):
        del self.chart._render
        self.plt_patch.stop()

    def test_show_renders_chart_before_displaying(self):
        self.chart.show()

        assert self.workflow.mock_calls == [
            call.render(),
            call.show(),
        ]

    def test_show_displays_the_chart(self):
        self.chart.show()
        self.plt_mock.show.assert_called_once()

    def test_show_returns_fig_and_ax(self):
        fig, ax = self.chart.show()
        assert fig is self.chart.frame.fig
        assert ax is self.chart.frame.ax


class TestChartRender:
    """Unit tests for the Chart._render method."""

    def setup_method(self):
        self.chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
        )
        self.workflow = MagicMock()
        self.workflow.build.return_value = (self.chart.frame.fig, self.chart.frame.ax)
        self.chart._clear_marks = self.workflow.clear_marks
        self.chart._draw_marks = self.workflow.draw_marks
        self.chart._apply_finish = self.workflow.apply_finish
        self.chart.frame.build = self.workflow.build

    def teardown_method(self):
        del self.chart._clear_marks
        del self.chart._draw_marks
        del self.chart._apply_finish
        del self.chart.frame.build

    def test_render_runs_clear_draw_apply_build_in_order(self):
        self.chart._render()

        assert self.workflow.mock_calls == [
            call.clear_marks(),
            call.draw_marks(),
            call.apply_finish(),
            call.build(),
        ]

    def test_render_returns_fig_and_ax_from_build(self):
        result = self.chart._render()
        assert result == (self.chart.frame.fig, self.chart.frame.ax)


class TestChartLimit:
    """Unit tests for the Chart.limit method."""

    def setup_method(self):
        self.chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
        )

    def test_limit_sets_x_lim(self):
        self.chart.limit(x=(0, 10))
        assert self.chart._x_lim == (0, 10)

    def test_limit_sets_y_lim(self):
        self.chart.limit(y=(0, 10))
        assert self.chart._y_lim == (0, 10)

    def test_limit_sets_both(self):
        self.chart.limit(x=(0, 10), y=(0, 5))
        assert self.chart._x_lim == (0, 10)
        assert self.chart._y_lim == (0, 5)

    def test_limit_set_x_then_y_keeps_both(self):
        self.chart.limit(x=(0, 10))
        self.chart.limit(y=(0, 5))
        assert self.chart._x_lim == (0, 10)
        assert self.chart._y_lim == (0, 5)

    def test_limit_returns_self_for_chaining(self):
        assert self.chart.limit(x=(0, 10)) is self.chart

    def test_limit_partial_leaves_other_unset(self):
        self.chart.limit(x=(0, 10))
        assert self.chart._x_lim == (0, 10)
        assert self.chart._y_lim is None


class TestChartFormatNumbers:
    """Unit tests for the Chart.format_numbers method."""

    def setup_method(self):
        self.chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
        )

    def test_format_numbers_sets_x_format(self):
        self.chart.format_numbers(x="{:.0f}")
        assert self.chart._x_format == "{:.0f}"

    def test_format_numbers_sets_y_format(self):
        self.chart.format_numbers(y="{:.2f}")
        assert self.chart._y_format == "{:.2f}"

    def test_format_numbers_sets_both(self):
        self.chart.format_numbers(x="{:.0f}", y="{:.2f}")
        assert self.chart._x_format == "{:.0f}"
        assert self.chart._y_format == "{:.2f}"

    def test_format_numbers_returns_self_for_chaining(self):
        assert self.chart.format_numbers(x="{:.0f}") is self.chart

    def test_format_numbers_partial_leaves_other_unset(self):
        self.chart.format_numbers(x="{:.0f}")
        assert self.chart._x_format == "{:.0f}"
        assert self.chart._y_format is None


class TestChartOrderCategories:
    """Unit tests for the Chart.order_categories method."""

    def setup_method(self):
        self.chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
        )

    def test_order_categories_sets_order(self):
        self.chart.order_categories(["b", "a"])
        assert self.chart._category_order == ["b", "a"]

    def test_order_categories_stores_a_copy(self):
        categories = ["b", "a"]
        self.chart.order_categories(categories)
        categories.append("c")
        assert self.chart._category_order == ["b", "a"]

    def test_order_categories_returns_self_for_chaining(self):
        assert self.chart.order_categories(["b", "a"]) is self.chart


class TestChartLook:
    """Unit tests for the Chart.look property."""

    def test_default_look_is_explain(self):
        chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
        )
        assert chart.look == "explain"

    def test_look_can_be_explore(self):
        chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
            look="explore",
        )
        assert chart.look == "explore"


class TestChartInit:
    """Unit tests for the Chart.__init__ method."""

    def test_init_default_state(self):
        chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
        )
        assert chart.series == []
        assert chart._mark_artists == []
        assert chart._x_lim is None
        assert chart._y_lim is None
        assert chart._x_format is None
        assert chart._y_format is None
        assert chart._clip_on is False
        assert chart._category_order is None
        assert chart.look == "explain"

    def test_init_look_can_be_explore(self):
        chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
            look="explore",
        )
        assert chart.look == "explore"

    def test_init_invalid_look_raises_value_error(self):
        with pytest.raises(ValueError, match="look must be 'explain' or 'explore'"):
            LineChart(
                title="Title",
                subtitle="Subtitle",
                x_label="X",
                y_label="Y",
                footnote="Source",
                look="invalid",
            )

    def test_init_missing_required_elements_raise_value_error(self):
        with pytest.raises(ValueError, match="title is required"):
            LineChart(
                title="",
                subtitle="Subtitle",
                x_label="X",
                y_label="Y",
                footnote="Source",
            )
        with pytest.raises(ValueError, match="subtitle is required"):
            LineChart(
                title="Title",
                subtitle="",
                x_label="X",
                y_label="Y",
                footnote="Source",
            )
        with pytest.raises(ValueError, match="footnote is required"):
            LineChart(
                title="Title",
                subtitle="Subtitle",
                x_label="X",
                y_label="Y",
                footnote="",
            )


class TestChartClearMarks:
    """Unit tests for the Chart._clear_marks method."""

    def setup_method(self):
        self.chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
        )
        self.artist1 = MagicMock()
        self.artist2 = MagicMock()
        self.chart._mark_artists = [self.artist1, self.artist2]
        self.chart.frame.ax = MagicMock()

    def test_clear_marks_removes_all_mark_artists(self):
        self.chart._clear_marks()

        self.artist1.remove.assert_called_once()
        self.artist2.remove.assert_called_once()

    def test_clear_marks_resets_mark_artists(self):
        self.chart._clear_marks()

        assert self.chart._mark_artists == []

    def test_clear_marks_removes_legend_when_present(self):
        legend = MagicMock()
        self.chart.frame.ax.get_legend.return_value = legend

        self.chart._clear_marks()

        legend.remove.assert_called_once()

    def test_clear_marks_skips_legend_removal_when_absent(self):
        self.chart.frame.ax.get_legend.return_value = None

        self.chart._clear_marks()

        assert self.chart._mark_artists == []


class TestChartApplyFinish:
    """Unit tests for the Chart._apply_finish method."""

    def setup_method(self):
        self.chart = LineChart(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Source",
        )

    def test_apply_finish_sets_xlim_from_limit(self):
        self.chart.limit(x=(0, 10))
        self.chart._apply_finish()
        assert self.chart.frame.ax.get_xlim() == (0, 10)

    def test_apply_finish_sets_ylim_from_limit(self):
        self.chart.limit(y=(0, 5))
        self.chart._apply_finish()
        assert self.chart.frame.ax.get_ylim() == (0, 5)

    def test_apply_finish_sets_both_x_and_y_limits(self):
        self.chart.limit(x=(0, 10), y=(0, 5))
        self.chart._apply_finish()
        assert self.chart.frame.ax.get_xlim() == (0, 10)
        assert self.chart.frame.ax.get_ylim() == (0, 5)

    def test_apply_finish_applies_number_format(self):
        self.chart.format_numbers(x="{:.0f}")
        self.chart._apply_finish()
        assert isinstance(
            self.chart.frame.ax.xaxis.get_major_formatter(), FuncFormatter
        )

    def test_apply_finish_skips_unset_limits_and_formats(self):
        ax_mock = MagicMock()
        self.chart.frame.ax = ax_mock

        self.chart._apply_finish()

        ax_mock.set_xlim.assert_not_called()
        ax_mock.set_ylim.assert_not_called()
        ax_mock.xaxis.set_major_formatter.assert_not_called()
        ax_mock.yaxis.set_major_formatter.assert_not_called()

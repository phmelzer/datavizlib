"""Tests for the Chart abstract base class."""

from unittest.mock import MagicMock, call, patch

import pytest

from datavizlib.chart import Chart
from datavizlib.charts.line import LineChart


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

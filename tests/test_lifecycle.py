"""Public Chart lifecycle: build, add_data, show, save."""

import pandas as pd
import pytest

from datavizlib.chart import Chart
from datavizlib.charts.line import LineChart


def _explain(**kwargs):
    defaults = dict(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F")
    defaults.update(kwargs)
    return defaults


def test_show_returns_figure_and_displays(monkeypatch):
    shown = []
    monkeypatch.setattr("matplotlib.pyplot.show", lambda *args, **kwargs: shown.append(True))

    chart = Chart(**_explain())
    fig, ax = chart.show()

    assert fig is chart.frame.fig
    assert ax is chart.frame.ax
    assert shown == [True]


def test_save_writes_file_and_returns_figure(tmp_path):
    path = tmp_path / "chart.png"
    chart = Chart(**_explain())
    fig, ax = chart.save(path)

    assert path.exists()
    assert path.stat().st_size > 0
    assert fig is chart.frame.fig
    assert ax is chart.frame.ax


def _spy_savefig(monkeypatch, chart):
    calls = []
    monkeypatch.setattr(chart.frame.fig, "savefig", lambda path, **kwargs: calls.append(kwargs))
    return calls


def test_save_keeps_chrome_outside_the_axes_by_default(tmp_path, monkeypatch):
    # The Frame sets a zero left margin, so the y label and ticks sit outside the figure
    # unless the saved image is cropped to its contents.
    chart = Chart(**_explain())
    calls = _spy_savefig(monkeypatch, chart)

    chart.save(tmp_path / "chart.png", dpi=100)

    assert calls == [{"bbox_inches": "tight", "dpi": 100}]


def test_save_lets_caller_override_bbox_inches(tmp_path, monkeypatch):
    chart = Chart(**_explain())
    calls = _spy_savefig(monkeypatch, chart)

    chart.save(tmp_path / "chart.png", bbox_inches=None)

    assert calls == [{"bbox_inches": None}]


def test_line_chart_show_draws_series_after_add_data():
    df = pd.DataFrame({"year": [2020, 2021], "sales": [10, 20]})
    chart = LineChart(**_explain())
    chart.add_data(df, x="year", y="sales")
    fig, ax = chart.show()

    assert len(ax.lines) == 1
    assert fig is chart.frame.fig


def test_line_chart_show_twice_does_not_duplicate_series():
    df = pd.DataFrame({"year": [2020, 2021], "sales": [10, 20]})
    chart = LineChart(**_explain())
    chart.add_data(df, x="year", y="sales")
    chart.show()
    _fig, ax = chart.show()

    assert len(ax.lines) == 1


def test_line_chart_show_without_data_raises():
    chart = LineChart(**_explain())
    with pytest.raises(ValueError, match="No data"):
        chart.show()


def test_line_chart_frame_builds_without_data():
    fig, ax = LineChart(**_explain()).frame.build()
    assert fig is not None and ax is not None


def test_render_is_private():
    chart = LineChart(**_explain())
    assert not hasattr(chart, "render")


def test_bar_chart_save_twice_does_not_duplicate_value_labels(tmp_path):
    from datavizlib.charts.bar import BarChart

    df = pd.DataFrame({"x": ["a", "b"], "y": [1, 2]})
    chart = BarChart(title="T", subtitle="S", footnote="F")
    chart.add_data(df, x="x", y="y").label_values()

    chart.save(tmp_path / "one.png")
    ax = chart.frame.ax
    assert len(ax.texts) == 2
    assert len(ax.containers) == 1

    chart.save(tmp_path / "two.png")
    assert len(ax.texts) == 2
    assert len(ax.containers) == 1


def test_stacked_horizontal_bar_chart_redraw_keeps_one_label_per_bar(tmp_path):
    from datavizlib.charts.bar import BarChart

    df = pd.DataFrame({"x": ["a", "b"], "y": [1, 2]})
    chart = BarChart(
        title="T", subtitle="S", footnote="F", stacked=True, orientation="horizontal"
    )
    chart.add_data(df, x="x", y="y").add_data(df, x="x", y="y").label_values()

    for name in ("one", "two", "three"):
        chart.save(tmp_path / f"{name}.png")

    assert len(chart.frame.ax.texts) == 4
    assert len(chart.frame.ax.containers) == 2

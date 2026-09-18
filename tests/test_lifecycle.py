"""Public Chart lifecycle: build, add_data, show, save."""

import pandas as pd
import pytest

from datavizlib.charts.base import BaseChart
from datavizlib.charts.line import LineChart


def _explain(**kwargs):
    defaults = dict(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F")
    defaults.update(kwargs)
    return defaults


def test_build_twice_does_not_duplicate_chrome():
    chart = BaseChart(**_explain())
    chart.build()
    first = [t.get_text() for t in chart.fig.texts]
    chart.build()
    second = [t.get_text() for t in chart.fig.texts]

    assert first == ["T", "S", "F"]
    assert second == first


def test_show_returns_figure_and_displays(monkeypatch):
    shown = []
    monkeypatch.setattr("matplotlib.pyplot.show", lambda *args, **kwargs: shown.append(True))

    chart = BaseChart(**_explain())
    fig, ax = chart.show()

    assert fig is chart.fig
    assert ax is chart.ax
    assert shown == [True]


def test_save_writes_file_and_returns_figure(tmp_path):
    path = tmp_path / "chart.png"
    chart = BaseChart(**_explain())
    fig, ax = chart.save(path)

    assert path.exists()
    assert path.stat().st_size > 0
    assert fig is chart.fig
    assert ax is chart.ax


def test_line_chart_show_draws_series_after_add_data():
    df = pd.DataFrame({"year": [2020, 2021], "sales": [10, 20]})
    chart = LineChart(**_explain())
    chart.add_data(df, x="year", y="sales")
    fig, ax = chart.show()

    assert len(ax.lines) == 1
    assert fig is chart.fig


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


def test_line_chart_build_without_data_is_allowed():
    fig, ax = LineChart(**_explain()).build()
    assert fig is not None and ax is not None


def test_render_is_private():
    chart = LineChart(**_explain())
    assert not hasattr(chart, "render")

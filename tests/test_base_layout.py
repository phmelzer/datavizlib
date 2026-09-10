"""Characterisation tests for today's BaseChart Frame layout (issue #12)."""

import matplotlib

matplotlib.use("Agg")

from datavizlib.charts.base import BaseChart


def _texts(fig):
    return {t.get_text(): t for t in fig.texts}


def _axis_origin_x(fig, ax):
    x_display, _ = ax.transAxes.transform((0, 0))
    x_fig, _ = fig.transFigure.inverted().transform((x_display, 0))
    return x_fig


def _frame(**kwargs):
    defaults = dict(title="T", x_label="X", y_label="Y", footnote="F")
    defaults.update(kwargs)
    return BaseChart(**defaults)


def test_title_and_subtitle_share_left_edge():
    fig, _ax = _frame(subtitle="S").build()
    texts = _texts(fig)

    assert texts["T"].get_position()[0] == texts["S"].get_position()[0]


def test_title_sits_higher_when_there_is_no_subtitle():
    with_sub, _ = _frame(subtitle="S").build()
    without, _ = _frame().build()

    assert _texts(with_sub)["T"].get_position()[1] == 0.91
    assert _texts(without)["T"].get_position()[1] == 0.94
    assert "S" not in _texts(without)


def test_footnote_aligns_to_x_axis_start():
    fig, ax = _frame(subtitle="S").build()
    footnote_x = _texts(fig)["F"].get_position()[0]

    assert footnote_x == _axis_origin_x(fig, ax)
    assert _texts(fig)["F"].get_position()[1] == 0.0


def test_title_aligns_to_y_label_when_present():
    chart = _frame(subtitle="S")
    fig, _ax = chart.build()
    title_x = _texts(fig)["T"].get_position()[0]

    assert title_x == chart._get_ylabel_bbox()["x0"]


def test_title_aligns_to_y_tick_labels_when_y_label_omitted():
    chart = _frame(y_label="", subtitle="S")
    fig, ax = chart.build()

    assert ax.get_ylabel() == ""
    tick_texts = [t.get_text() for t in ax.get_yticklabels() if t.get_text()]
    assert tick_texts, "expected default numeric y ticks so the tick-label path runs"

    title_x = _texts(fig)["T"].get_position()[0]
    assert title_x == chart._get_ylabel_bbox()["x0"]
    assert title_x != _axis_origin_x(fig, ax)


def test_title_aligns_to_axes_left_when_y_ticks_and_label_are_absent():
    chart = _frame(y_label="", subtitle="S")
    chart.ax.set_yticks([])
    fig, ax = chart.build()

    title_x = _texts(fig)["T"].get_position()[0]
    origin_x = _axis_origin_x(fig, ax)
    bbox = chart._get_ylabel_bbox()

    assert not [t.get_text() for t in ax.get_yticklabels() if t.get_text()]
    assert bbox["width"] == 0.0
    assert title_x == origin_x
    assert title_x == bbox["x0"]


def test_empty_x_label_still_places_title_and_footnote():
    fig, ax = _frame(x_label="", subtitle="S").build()
    texts = _texts(fig)

    assert ax.get_xlabel() == ""
    assert texts["T"].get_position()[0] == texts["S"].get_position()[0]
    assert texts["F"].get_position()[0] == _axis_origin_x(fig, ax)


def test_empty_y_label_is_not_drawn():
    fig, ax = _frame(y_label="", x_label="X").build()

    assert ax.get_ylabel() == ""
    assert set(_texts(fig)) == {"T", "F"}

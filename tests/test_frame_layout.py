"""Characterisation tests for Frame layout."""

import pytest
from matplotlib.backend_bases import FigureCanvasBase

from datavizlib.frame import Frame


def _texts(fig):
    return {t.get_text(): t for t in fig.texts}


def _axis_origin_x(fig, ax):
    x_display, _ = ax.transAxes.transform((0, 0))
    x_fig, _ = fig.transFigure.inverted().transform((x_display, 0))
    return x_fig


def _frame(**kwargs):
    defaults = dict(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F")
    defaults.update(kwargs)
    return Frame(**defaults)


def test_title_and_subtitle_share_left_edge():
    fig, _ax = _frame().build()
    texts = _texts(fig)

    assert texts["T"].get_position()[0] == texts["S"].get_position()[0]


def test_title_sits_higher_when_explore_look_omits_subtitle():
    with_sub, _ = _frame().build()
    without, _ = Frame(title="T", footnote="F", look="explore").build()

    assert _texts(with_sub)["T"].get_position()[1] == 0.91
    assert _texts(without)["T"].get_position()[1] == 0.94
    assert "S" not in _texts(without)


def test_footnote_aligns_to_x_axis_start():
    fig, ax = _frame().build()
    footnote_x = _texts(fig)["F"].get_position()[0]

    assert footnote_x == _axis_origin_x(fig, ax)
    assert _texts(fig)["F"].get_position()[1] == 0.0


def test_title_aligns_to_y_label_when_present():
    frame = _frame()
    fig, _ax = frame.build()
    title_x = _texts(fig)["T"].get_position()[0]

    assert title_x == frame._get_ylabel_bbox()["x0"]


def test_title_aligns_to_y_tick_labels_when_y_label_omitted():
    frame = _frame(y_label="")
    fig, ax = frame.build()

    assert ax.get_ylabel() == ""
    tick_texts = [t.get_text() for t in ax.get_yticklabels() if t.get_text()]
    assert tick_texts, "expected default numeric y ticks so the tick-label path runs"

    title_x = _texts(fig)["T"].get_position()[0]
    assert title_x == frame._get_ylabel_bbox()["x0"]
    assert title_x != _axis_origin_x(fig, ax)


def test_title_aligns_to_axes_left_when_y_ticks_and_label_are_absent():
    frame = _frame(y_label="")
    frame.ax.set_yticks([])
    fig, ax = frame.build()

    title_x = _texts(fig)["T"].get_position()[0]
    origin_x = _axis_origin_x(fig, ax)
    bbox = frame._get_ylabel_bbox()

    assert not [t.get_text() for t in ax.get_yticklabels() if t.get_text()]
    assert bbox["width"] == 0.0
    assert title_x == origin_x
    assert title_x == bbox["x0"]


def test_empty_x_label_still_places_title_and_footnote():
    fig, ax = _frame(x_label="").build()
    texts = _texts(fig)

    assert ax.get_xlabel() == ""
    assert texts["T"].get_position()[0] == texts["S"].get_position()[0]
    assert texts["F"].get_position()[0] == _axis_origin_x(fig, ax)


def test_empty_y_label_is_not_drawn():
    fig, ax = _frame(y_label="", x_label="X").build()

    assert ax.get_ylabel() == ""
    assert set(_texts(fig)) == {"T", "S", "F"}


@pytest.mark.parametrize("y_label", ["Y", ""])
def test_layout_does_not_depend_on_an_agg_canvas(y_label):
    # IPython can leave a figure on a bare FigureCanvasBase, which has no
    # get_renderer() and whose draw() does nothing.
    def _positions(frame):
        fig, ax = frame.build()
        texts = _texts(fig)
        return [
            *ax.yaxis.label.get_position(),
            *ax.xaxis.label.get_position(),
            *texts["T"].get_position(),
            *texts["F"].get_position(),
        ]

    expected = _positions(_frame(y_label=y_label))
    frame = _frame(y_label=y_label)
    FigureCanvasBase(frame.fig)

    assert _positions(frame) == pytest.approx(expected)

"""Tests for Frame construction and Look chrome rules."""

import pytest

from datavizlib.frame import Frame


@pytest.fixture
def frame():
    return Frame(
        title="Test",
        subtitle="Context",
        x_label="X",
        y_label="Y",
        footnote="Source",
    )


def test_constructor_and_attrs(frame):
    assert frame.title == "Test"
    assert frame.subtitle == "Context"
    assert frame.x_label == "X"
    assert frame.y_label == "Y"
    assert frame.footnote == "Source"
    assert frame.look == "explain"


def test_explain_look_is_the_default():
    frame = Frame(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F")
    assert frame.look == "explain"


def test_explain_look_requires_title_subtitle_and_footnote():
    with pytest.raises(ValueError, match="title"):
        Frame(title="", subtitle="S", x_label="X", y_label="Y", footnote="F")
    with pytest.raises(ValueError, match="subtitle"):
        Frame(title="T", subtitle="", x_label="X", y_label="Y", footnote="F")
    with pytest.raises(ValueError, match="footnote"):
        Frame(title="T", subtitle="S", x_label="X", y_label="Y", footnote="")


def test_explain_look_allows_empty_axis_labels():
    Frame(title="T", subtitle="S", x_label="", y_label="Y", footnote="F")
    Frame(title="T", subtitle="S", x_label="X", y_label="", footnote="F")


def test_explore_look_allows_missing_chrome():
    frame = Frame(look="explore")
    assert frame.look == "explore"
    fig, ax = frame.build()
    assert fig is not None and ax is not None
    assert fig.texts == []


def test_look_cannot_be_changed_after_construction():
    frame = Frame(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F")
    with pytest.raises(AttributeError):
        frame.look = "explore"


def test_unknown_look_is_rejected():
    with pytest.raises(ValueError, match="look"):
        Frame(title="T", subtitle="S", x_label="X", y_label="Y", footnote="F", look="print")


def test_build_returns_fig_and_ax(frame):
    fig, ax = frame.build()
    assert fig is not None and ax is not None


def test_build_twice_does_not_duplicate_chrome(frame):
    frame.build()
    first = [t.get_text() for t in frame.fig.texts]
    frame.build()
    second = [t.get_text() for t in frame.fig.texts]

    assert first == ["Test", "Context", "Source"]
    assert second == first


def test_frame_can_be_used_standalone_without_a_chart():
    frame = Frame(title="Chrome only", look="explore")
    fig, ax = frame.build()
    assert fig is not None and ax is not None

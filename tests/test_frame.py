# filepath: tests/test_frame.py
"""Lean tests for Frame class."""

import pytest

from datavizlib.frame import Frame


class TestFrameInit:
    """Unit tests for the Frame.__init__ method."""

    def test_frame_explain_look_accepts_valid_inputs(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )

        assert frame.title == "Title"
        assert frame.subtitle == "Subtitle"
        assert frame.x_label == "X"
        assert frame.y_label == "Y"
        assert frame.footnote == "Footnote"
        assert frame.look == "explain"

    def test_frame_explain_look_requires_title(self):
        with pytest.raises(ValueError, match="title"):
            Frame(
                title="",
                subtitle="Subtitle",
                x_label="X",
                y_label="Y",
                footnote="Footnote",
            )

    def test_frame_explain_look_requires_subtitle(self):
        with pytest.raises(ValueError, match="subtitle"):
            Frame(
                title="Title",
                subtitle="",
                x_label="X",
                y_label="Y",
                footnote="Footnote",
            )

    def test_frame_explain_look_requires_footnote(self):
        with pytest.raises(ValueError, match="footnote"):
            Frame(
                title="Title",
                subtitle="Subtitle",
                x_label="X",
                y_label="Y",
                footnote="",
            )

    def test_frame_rejects_invalid_look(self):
        with pytest.raises(ValueError, match="look"):
            Frame(
                title="Title",
                subtitle="Subtitle",
                x_label="X",
                y_label="Y",
                footnote="Footnote",
                look="banana",
            )

    def test_frame_explore_look_skips_required_fields(self):
        frame = Frame(look="explore")

        assert frame.look == "explore"

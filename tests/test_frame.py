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


class TestFrameBuild:
    """Unit tests for the Frame.build method."""

    def test_build_returns_fig_and_ax(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )

        fig, ax = frame.build()

        assert fig is frame.fig
        assert ax is frame.ax

    def test_build_is_idempotent(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )

        frame.build()
        frame.build()

        assert len(frame.fig.texts) == 3
        assert [text.get_text() for text in frame.fig.texts] == ["Title", "Subtitle", "Footnote"]


class TestFrameConfigureLayout:
    """Unit tests for the Frame._configure_layout method."""

    def test_subtitle_increases_top_margin(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )

        assert frame.fig.subplotpars.top == 0.80

    def test_no_subtitle_uses_default_top_margin(self):
        frame = Frame(look="explore")

        assert frame.fig.subplotpars.top == 0.88

    def test_x_label_increases_bottom_margin(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )

        assert frame.fig.subplotpars.bottom == 0.15

    def test_missing_x_label_uses_default_bottom_margin(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            y_label="Y",
            footnote="Footnote",
        )

        assert frame.fig.subplotpars.bottom == 0.10


class TestFrameAddTitle:
    """Unit tests for the Frame._add_title method."""

    def test_add_title_stores_title_text_and_position(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )

        frame._add_title()

        assert frame._title_artist.get_text() == "Title"
        assert frame._title_artist.get_position()[1] == 0.91

    def test_add_title_without_subtitle_is_positioned_lower(self):
        frame = Frame(title="Title", look="explore")

        frame._add_title()

        assert frame._title_artist.get_text() == "Title"
        assert frame._title_artist.get_position()[1] == 0.94

    def test_add_title_without_title_does_nothing(self):
        frame = Frame(look="explore")

        frame._add_title()

        assert frame._title_artist is None


class TestFrameAddSubtitle:
    """Unit tests for the Frame._add_subtitle method."""

    def test_add_subtitle_stores_subtitle_text_and_position(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )

        frame._add_subtitle()

        assert frame._subtitle_artist.get_text() == "Subtitle"
        assert frame._subtitle_artist.get_position()[1] == 0.86

    def test_add_subtitle_without_subtitle_does_nothing(self):
        frame = Frame(look="explore")

        frame._add_subtitle()

        assert frame._subtitle_artist is None


class TestFrameAddFootnote:
    """Unit tests for the Frame._add_footnote method."""

    def test_add_footnote_stores_footnote_text_and_position(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )

        frame._add_footnote()

        assert frame._footnote_artist.get_text() == "Footnote"
        assert frame._footnote_artist.get_position() == (0.0, 0.0)


class TestFrameGetYLabelBBox:
    """Unit tests for the Frame._get_ylabel_bbox method."""

    def test_with_y_label_returns_label_bbox(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )
        frame.build()

        bbox = frame._get_ylabel_bbox()

        assert bbox["x0"] < bbox["x1"]
        assert bbox["width"] > 0

    def test_without_y_label_falls_back_to_tick_labels(self):
        frame = Frame(look="explore")

        bbox = frame._get_ylabel_bbox()

        assert bbox["x0"] < bbox["x1"]
        assert bbox["width"] > 0

    def test_no_content_returns_degenerate_bbox(self):
        frame = Frame(look="explore")
        frame.ax.set_yticks([])

        bbox = frame._get_ylabel_bbox()

        assert bbox["x0"] == bbox["x1"]
        assert bbox["width"] == 0

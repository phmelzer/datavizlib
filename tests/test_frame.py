# filepath: tests/test_frame.py
"""Lean tests for Frame class."""

import pytest
from matplotlib.ticker import StrMethodFormatter

from datavizlib.frame import Frame
from datavizlib.stylist import Stylist
from datavizlib.theme import THEMES_BY_LOOK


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

    def test_frame_accepts_custom_stylist(self):
        stylist = Stylist(THEMES_BY_LOOK["explain"])

        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
            stylist=stylist,
        )

        assert frame.stylist is stylist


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

    def test_build_sets_axis_labels(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="x axis",
            y_label="y axis",
            footnote="Footnote",
        )

        frame.build()

        assert frame.ax.get_xlabel() == "X AXIS"
        assert frame.ax.get_ylabel() == "Y AXIS"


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


class TestFrameAddAxisLabels:
    """Unit tests for the Frame._add_axis_labels method."""

    def test_add_axis_labels_sets_uppercased_labels(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="revenue",
            y_label="profit",
            footnote="Footnote",
        )

        frame._add_axis_labels()

        assert frame.ax.get_xlabel() == "REVENUE"
        assert frame.ax.get_ylabel() == "PROFIT"

    def test_add_axis_labels_skips_empty_labels(self):
        frame = Frame(look="explore")

        frame._add_axis_labels()

        assert frame.ax.get_xlabel() == ""
        assert frame.ax.get_ylabel() == ""

    def test_add_axis_labels_uses_readable_alignment(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )
        frame._add_axis_labels()

        assert frame.ax.xaxis.label.get_rotation() == 0
        assert frame.ax.xaxis.label.get_ha() == "left"
        assert frame.ax.xaxis.label.get_va() == "top"

        assert frame.ax.yaxis.label.get_rotation() == 90
        assert frame.ax.yaxis.label.get_ha() == "left"
        assert frame.ax.yaxis.label.get_va() == "top"


class TestFrameAlignXLabelToTick:
    """Unit tests for the Frame._align_x_label_to_tick method."""

    def test_align_x_label_starts_at_axis_start(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )

        frame.build()
        frame._align_x_label_to_tick()

        frame.fig.draw_without_rendering()
        renderer = frame.fig._get_renderer()
        bbox_axes = frame.ax.xaxis.label.get_window_extent(renderer=renderer).transformed(frame.ax.transAxes.inverted())

        assert bbox_axes.x0 == pytest.approx(0.0, abs=1e-6)


class TestFrameAlignYLabelToTick:
    """Unit tests for the Frame._align_y_label_to_tick method."""

    def test_align_y_label_top_matches_axis_top(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )

        frame.build()
        frame._align_y_label_to_tick()

        frame.fig.draw_without_rendering()
        renderer = frame.fig._get_renderer()
        bbox_axes = frame.ax.yaxis.label.get_window_extent(renderer=renderer).transformed(frame.ax.transAxes.inverted())

        assert bbox_axes.y1 == pytest.approx(1.0, abs=1e-6)

    @staticmethod
    def _build_with_y_ticks(ymax, fmt, figsize=None):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Number of project hours",
            footnote="Footnote",
        )
        if figsize:
            frame.fig.set_size_inches(*figsize)
        frame.ax.set_ylim(0, ymax)
        frame.ax.yaxis.set_major_formatter(StrMethodFormatter(fmt))
        frame.build()
        return frame

    @staticmethod
    def _label_to_ticks_gap_px(frame):
        renderer = frame.fig._get_renderer()
        label = frame.ax.yaxis.label.get_window_extent(renderer=renderer)
        tick_x0 = min(
            t.get_window_extent(renderer=renderer).x0
            for t in frame.ax.get_yticklabels()
            if t.get_text()
        )
        return tick_x0 - label.x1

    @pytest.mark.parametrize(
        "ymax, fmt, figsize",
        [
            (300_000, "{x:.0f}", None),
            (50_000, "{x:,.0f}", None),
            (300_000, "{x:,.2f}", None),
            (50_000, "{x:,.0f}", (4, 4.8)),
        ],
        ids=["six-digit", "comma-five-digit", "comma-two-decimals", "narrow-figure"],
    )
    def test_align_y_label_clears_wide_tick_labels(self, ymax, fmt, figsize):
        frame = self._build_with_y_ticks(ymax, fmt, figsize)

        assert self._label_to_ticks_gap_px(frame) > 0

    def test_align_y_label_keeps_default_offset_when_ticks_fit(self):
        frame = self._build_with_y_ticks(3, "{x:.1f}")

        assert frame.ax.yaxis.label.get_position()[0] == pytest.approx(-0.10)


class TestFrameRemoveChrome:
    """Unit tests for the Frame._remove_chrome method."""

    def test_remove_chrome_clears_title_subtitle_footnote(self):
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            x_label="X",
            y_label="Y",
            footnote="Footnote",
        )
        frame.build()

        assert len(frame.fig.texts) == 3

        frame._remove_chrome()

        assert frame._title_artist is None
        assert frame._subtitle_artist is None
        assert frame._footnote_artist is None
        assert len(frame.fig.texts) == 0


class TestFrameLookProperty:
    """Unit tests for the Frame.look property."""

    def test_look_is_read_only(self):
        frame = Frame(look="explore")

        with pytest.raises(AttributeError):
            frame.look = "explain"

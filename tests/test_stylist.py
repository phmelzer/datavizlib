# filepath: tests/test_stylist.py
"""Lean tests for Stylist class."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest
from matplotlib.colors import to_hex
from matplotlib.ticker import FuncFormatter, StrMethodFormatter

from datavizlib.frame import Frame
from datavizlib.stylist import Stylist
from datavizlib.theme import EXPLAIN_THEME, Theme


@pytest.fixture
def stylist():
    return Stylist(EXPLAIN_THEME)


@pytest.fixture
def ax():
    fig, ax = plt.subplots()
    yield ax
    plt.close(fig)


class TestStylistInit:
    """Unit tests for the Stylist.__init__ method."""

    def test_stores_theme(self):
        stylist = Stylist(EXPLAIN_THEME)

        assert stylist.theme is EXPLAIN_THEME

    def test_default_data_color_comes_from_theme(self):
        stylist = Stylist(EXPLAIN_THEME)

        assert stylist.data_color == EXPLAIN_THEME.data_color

    def test_custom_data_color_comes_from_theme(self):
        theme = Theme(name="custom", data_color="#123456")
        stylist = Stylist(theme)

        assert stylist.data_color == "#123456"


class TestStylistStyleSpines:
    """Unit tests for the Stylist.style_spines method."""

    def test_default_theme_shows_only_left_and_bottom(self, stylist, ax):
        stylist.style_spines(ax)

        assert not ax.spines["top"].get_visible()
        assert not ax.spines["right"].get_visible()
        assert ax.spines["left"].get_visible()
        assert ax.spines["bottom"].get_visible()

    def test_custom_theme_visibility_is_applied(self, ax):
        theme = Theme(
            name="custom",
            data_color="#000000",
            axis_color="#111111",
            title_color="#000000",
            subtitle_color="#000000",
            footnote_color="#000000",
            spine_top=True,
            spine_right=True,
            spine_left=False,
            spine_bottom=False,
        )

        Stylist(theme).style_spines(ax)

        assert ax.spines["top"].get_visible()
        assert ax.spines["right"].get_visible()
        assert not ax.spines["left"].get_visible()
        assert not ax.spines["bottom"].get_visible()

    def test_all_spines_use_axis_color(self, stylist, ax):
        stylist.style_spines(ax)

        for spine in ax.spines.values():
            assert to_hex(spine.get_edgecolor()) == EXPLAIN_THEME.axis_color.lower()


class TestStylistStyleTicks:
    """Unit tests for the Stylist.style_ticks method."""

    def test_tick_label_size_and_color_applied_to_both_axes(self, stylist, ax):
        stylist.style_ticks(ax)
        fig = ax.figure
        fig.canvas.draw()

        for axis in (ax.xaxis, ax.yaxis):
            tick = axis.get_major_ticks()[0]
            assert tick.label1.get_fontsize() == EXPLAIN_THEME.tick_label_size
            assert to_hex(tick.label1.get_color()) == EXPLAIN_THEME.axis_color.lower()


class TestStylistTextStyles:
    """Unit tests for the Stylist label/title/subtitle/footnote style methods."""

    def test_custom_font_sizes_are_applied_to_frame_text_and_ticks(self):
        theme = Theme(
            name="custom",
            title_size=18.5,
            subtitle_size=12.5,
            axis_label_size=11.5,
            tick_label_size=9.5,
            footnote_size=7.5,
        )
        frame = Frame(
            title="Title",
            subtitle="Subtitle",
            footnote="Source",
            x_label="X",
            y_label="Y",
            stylist=Stylist(theme),
        )
        try:
            fig, ax = frame.build()

            assert {text.get_text(): text.get_fontsize() for text in fig.texts} == {
                "Title": 18.5,
                "Subtitle": 12.5,
                "Source": 7.5,
            }
            assert ax.xaxis.label.get_fontsize() == 11.5
            assert ax.yaxis.label.get_fontsize() == 11.5
            assert all(
                label.get_fontsize() == 9.5
                for label in ax.get_xticklabels() + ax.get_yticklabels()
            )
        finally:
            plt.close(frame.fig)

    def test_axis_label_style(self, stylist):
        assert stylist.axis_label_style() == {
            "fontsize": EXPLAIN_THEME.axis_label_size,
            "fontfamily": EXPLAIN_THEME.font_family,
            "color": EXPLAIN_THEME.axis_color,
        }

    def test_title_style(self, stylist):
        assert stylist.title_style() == {
            "fontsize": EXPLAIN_THEME.title_size,
            "fontfamily": EXPLAIN_THEME.font_family,
            "color": EXPLAIN_THEME.title_color,
        }

    def test_subtitle_style(self, stylist):
        assert stylist.subtitle_style() == {
            "fontsize": EXPLAIN_THEME.subtitle_size,
            "fontfamily": EXPLAIN_THEME.font_family,
            "color": EXPLAIN_THEME.subtitle_color,
        }

    def test_footnote_style(self, stylist):
        assert stylist.footnote_style() == {
            "fontsize": EXPLAIN_THEME.footnote_size,
            "fontfamily": EXPLAIN_THEME.font_family,
            "color": EXPLAIN_THEME.footnote_color,
        }


class TestStylistTickFormatter:
    """Unit tests for the Stylist.tick_formatter method."""

    def test_named_x_placeholder_returns_str_method_formatter(self):
        formatter = Stylist.tick_formatter("{x:,.0f}")

        assert isinstance(formatter, StrMethodFormatter)
        assert formatter(1234567) == "1,234,567"

    def test_positional_braces_format_via_str_format(self):
        formatter = Stylist.tick_formatter("{:,.1f}%")

        assert isinstance(formatter, FuncFormatter)
        assert formatter(12.34) == "12.3%"

    def test_prefixed_braces_format_via_str_format(self):
        formatter = Stylist.tick_formatter("${:,.1f}M")

        assert isinstance(formatter, FuncFormatter)
        assert formatter(1.5) == "$1.5M"

    def test_bare_format_spec_uses_builtin_format(self):
        formatter = Stylist.tick_formatter(".2f")

        assert isinstance(formatter, FuncFormatter)
        assert formatter(3.14159) == "3.14"

    def test_can_be_called_on_instance(self, stylist):
        assert stylist.tick_formatter(",.0f")(1000) == "1,000"


class TestStylistApplyNumberFormat:
    """Unit tests for the Stylist.apply_number_format method."""

    def test_x_only_leaves_y_formatter_unchanged(self, stylist, ax):
        y_before = ax.yaxis.get_major_formatter()

        stylist.apply_number_format(ax, x=",.0f")

        assert isinstance(ax.xaxis.get_major_formatter(), FuncFormatter)
        assert ax.yaxis.get_major_formatter() is y_before

    def test_y_only_leaves_x_formatter_unchanged(self, stylist, ax):
        x_before = ax.xaxis.get_major_formatter()

        stylist.apply_number_format(ax, y="{x:.1f}")

        assert isinstance(ax.yaxis.get_major_formatter(), StrMethodFormatter)
        assert ax.xaxis.get_major_formatter() is x_before

    def test_no_formats_changes_nothing(self, stylist, ax):
        x_before = ax.xaxis.get_major_formatter()
        y_before = ax.yaxis.get_major_formatter()

        stylist.apply_number_format(ax)

        assert ax.xaxis.get_major_formatter() is x_before
        assert ax.yaxis.get_major_formatter() is y_before

    def test_both_formats_applied_to_tick_labels(self, stylist, ax):
        ax.plot([0, 2000], [0, 5])
        ax.set_xticks([0, 2000])
        ax.set_yticks([0, 5])

        stylist.apply_number_format(ax, x=",.0f", y="{:.1f}")
        ax.figure.canvas.draw()

        assert [t.get_text() for t in ax.get_xticklabels()] == ["0", "2,000"]
        assert [t.get_text() for t in ax.get_yticklabels()] == ["0.0", "5.0"]

    def test_accepts_existing_formatter_instance(self, stylist, ax):
        custom = FuncFormatter(lambda value, _pos: f"{int(value)}x")

        stylist.apply_number_format(ax, x=custom)

        assert ax.xaxis.get_major_formatter() is custom

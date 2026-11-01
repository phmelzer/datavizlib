# filepath: tests/test_theme.py
"""Lean tests for Theme class and the built-in themes."""

import pytest

from datavizlib.theme import EXPLAIN_THEME, EXPLORE_THEME, THEMES_BY_LOOK, Theme


def make_theme(**overrides):
    kwargs = {
        "name": "custom",
        "palette": ["#111111", "#222222"],
        "font_sizes": {"title": 12},
        "axis_grey": "#808080",
        "title_color": "#000000",
        "subtitle_color": "#444444",
        "footnote_color": "#888888",
    }
    kwargs.update(overrides)
    return Theme(**kwargs)


class TestThemeInit:
    """Unit tests for the Theme.__init__ method."""

    def test_spine_defaults_show_left_and_bottom_only(self):
        """Default spines hide top and right, and show left and bottom."""
        theme = make_theme()

        assert (theme.spine_top, theme.spine_right) == (False, False)
        assert (theme.spine_left, theme.spine_bottom) == (True, True)

    def test_palette_is_converted_to_tuple(self):
        """A list palette is stored as an immutable tuple."""
        theme = make_theme(palette=["#111111", "#222222"])

        assert theme.palette == ("#111111", "#222222")

    def test_font_sizes_is_copied(self):
        """Mutating the source dict afterwards does not change the theme."""
        font_sizes = {"title": 12}
        theme = make_theme(font_sizes=font_sizes)

        font_sizes["title"] = 99

        assert theme.font_sizes == {"title": 12}


class TestBuiltInThemes:
    """Unit tests for EXPLAIN_THEME and EXPLORE_THEME."""

    @pytest.mark.parametrize("theme", [EXPLAIN_THEME, EXPLORE_THEME])
    def test_theme_defines_all_font_sizes(self, theme):
        """Both built-in themes define every font size the Stylist reads."""
        assert set(theme.font_sizes) == {"title", "subtitle", "axis_label", "tick_label", "footnote"}


class TestThemesByLook:
    """Unit tests for the THEMES_BY_LOOK mapping."""

    def test_keys_match_theme_names(self):
        """Each look maps to the theme of the same name."""
        assert set(THEMES_BY_LOOK) == {"explain", "explore"}
        for look, theme in THEMES_BY_LOOK.items():
            assert theme.name == look

# filepath: tests/test_theme.py
"""Lean tests for Theme class and the built-in themes."""

import pytest

from datavizlib.theme import (
    BLACK,
    BLUE,
    EXPLAIN_THEME,
    EXPLORE_THEME,
    GREY,
    THEMES_BY_LOOK,
    WHITE,
    Theme,
)


def make_theme(**overrides):
    kwargs = {
        "name": "custom",
        "data_color": "#111111",
        "title_size": 12,
        "axis_color": "#808080",
        "title_color": "#000000",
        "subtitle_color": "#444444",
        "footnote_color": "#888888",
    }
    kwargs.update(overrides)
    return Theme(**kwargs)


class TestThemeInit:
    """Unit tests for the Theme.__init__ method."""

    def test_only_name_is_required(self):
        theme = Theme(name="custom")

        assert theme.data_color == GREY
        assert theme.highlight_color == BLUE
        assert theme.title_color == BLACK
        assert theme.figure_background == WHITE
        assert theme.axes_background == WHITE
        assert theme.axis_color == GREY
        assert theme.font_family == "sans-serif"

    def test_custom_theme_only_overrides_selected_settings(self):
        theme = Theme(name="company", highlight_color="#005A9C")

        assert theme.highlight_color == "#005A9C"
        assert theme.data_color == GREY
        assert theme.axis_color == GREY

    def test_shared_color_defaults_can_be_overridden_independently(self):
        theme = Theme(name="custom", axis_color="#123456")

        assert theme.axis_color == "#123456"
        assert theme.subtitle_color == GREY

    def test_spine_defaults_show_left_and_bottom_only(self):
        """Default spines hide top and right, and show left and bottom."""
        theme = make_theme()

        assert (theme.spine_top, theme.spine_right) == (False, False)
        assert (theme.spine_left, theme.spine_bottom) == (True, True)

    def test_palette_is_not_part_of_the_theme(self):
        assert not hasattr(Theme(name="custom"), "palette")

    def test_muted_color_is_not_part_of_the_theme(self):
        assert not hasattr(Theme(name="custom"), "muted_color")

    def test_font_sizes_have_independent_defaults(self):
        theme = Theme(name="custom", title_size=18)

        assert theme.title_size == 18
        assert theme.subtitle_size == 10
        assert theme.axis_label_size == 10
        assert theme.tick_label_size == 10
        assert theme.footnote_size == 8
        assert not hasattr(theme, "font_sizes")

    @pytest.mark.parametrize(
        "role",
        ["title_size", "subtitle_size", "axis_label_size", "tick_label_size", "footnote_size"],
    )
    def test_each_font_size_can_be_overridden(self, role):
        theme = Theme(name="custom", **{role: 15.5})

        assert getattr(theme, role) == 15.5

    def test_font_size_changes_are_not_shared(self):
        first = Theme(name="first")
        second = Theme(name="second")

        first.title_size = 99

        assert second.title_size == 14
        assert EXPLAIN_THEME.title_size == 14

    @pytest.mark.parametrize(
        "role",
        [
            "data_color", "highlight_color",
            "figure_background", "axes_background", "axis_color",
            "title_color", "subtitle_color", "footnote_color",
        ],
    )
    def test_invalid_colors_name_the_role(self, role):
        with pytest.raises(ValueError, match=role):
            Theme(name="invalid", **{role: "#83192"})

    @pytest.mark.parametrize(
        "role",
        ["title_size", "subtitle_size", "axis_label_size", "tick_label_size", "footnote_size"],
    )
    @pytest.mark.parametrize("size", [0, -1, float("inf"), float("nan"), True, "big"])
    def test_invalid_font_sizes_are_rejected(self, role, size):
        with pytest.raises(ValueError, match=role):
            Theme(name="invalid", **{role: size})

    def test_unknown_font_size_parameter_is_rejected(self):
        with pytest.raises(TypeError, match="titel_size"):
            Theme(name="invalid", titel_size=14)

    @pytest.mark.parametrize("family", ["", " "])
    def test_empty_font_family_is_rejected(self, family):
        with pytest.raises(ValueError, match="font_family"):
            Theme(name="invalid", font_family=family)


class TestBuiltInThemes:
    """Unit tests for EXPLAIN_THEME and EXPLORE_THEME."""

    @pytest.mark.parametrize("theme", [EXPLAIN_THEME, EXPLORE_THEME])
    def test_built_ins_start_with_one_neutral_data_color(self, theme):
        assert theme.data_color == GREY

    @pytest.mark.parametrize("theme", [EXPLAIN_THEME, EXPLORE_THEME])
    def test_built_ins_share_one_grey_across_roles(self, theme):
        assert theme.data_color == theme.axis_color == GREY
        assert theme.subtitle_color == theme.footnote_color == GREY
        assert theme.figure_background == theme.axes_background == WHITE

    def test_explore_uses_grey_for_every_foreground_role(self):
        assert {
            EXPLORE_THEME.data_color,
            EXPLORE_THEME.highlight_color,
            EXPLORE_THEME.axis_color,
            EXPLORE_THEME.title_color,
            EXPLORE_THEME.subtitle_color,
            EXPLORE_THEME.footnote_color,
        } == {GREY}

    def test_explain_uses_blue_highlights_and_a_black_title(self):
        assert EXPLAIN_THEME.highlight_color == BLUE
        assert EXPLAIN_THEME.title_color == BLACK

    def test_built_ins_only_use_four_default_colors(self):
        roles = (
            "data_color", "highlight_color", "figure_background", "axes_background",
            "axis_color", "title_color", "subtitle_color", "footnote_color",
        )
        colors = {
            getattr(theme, role)
            for theme in (EXPLAIN_THEME, EXPLORE_THEME)
            for role in roles
        }

        assert colors == {GREY, BLUE, BLACK, WHITE}

    def test_looks_retain_their_title_hierarchy(self):
        assert EXPLAIN_THEME.title_size == 14
        assert EXPLORE_THEME.title_size == 12
        assert EXPLAIN_THEME.title_color != EXPLORE_THEME.title_color

    @pytest.mark.parametrize("theme", [EXPLAIN_THEME, EXPLORE_THEME])
    def test_theme_defines_all_font_sizes(self, theme):
        """Both built-in themes define every font size the Stylist reads."""
        assert all(
            getattr(theme, role) > 0
            for role in (
                "title_size", "subtitle_size", "axis_label_size",
                "tick_label_size", "footnote_size",
            )
        )


class TestThemesByLook:
    """Unit tests for the THEMES_BY_LOOK mapping."""

    def test_keys_match_theme_names(self):
        """Each look maps to the theme of the same name."""
        assert set(THEMES_BY_LOOK) == {"explain", "explore"}
        for look, theme in THEMES_BY_LOOK.items():
            assert theme.name == look

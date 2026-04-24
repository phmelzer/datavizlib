# filepath: tests/test_base.py
"""Tests for BaseChart class."""

import pytest

from datavizlib.base import BaseChart


class TestBaseChart:
    """Test suite for BaseChart."""

    def test_constructor_with_required_params(self):
        """Test that BaseChart can be created with required parameters."""
        chart = BaseChart(title="Test", x_label="X", y_label="Y", footnote="Source")
        assert chart.title == "Test"
        assert chart.x_label == "X"
        assert chart.y_label == "Y"
        assert chart.footnote == "Source"

    def test_constructor_with_optional_subtitle(self):
        """Test that BaseChart accepts optional subtitle."""
        chart = BaseChart(
            title="Test",
            x_label="X",
            y_label="Y",
            footnote="Source",
            subtitle="Subtitle",
        )
        assert chart.subtitle == "Subtitle"
        assert chart.footnote == "Source"

    def test_constructor_raises_on_missing_title(self):
        """Test that ValueError is raised when title is missing."""
        with pytest.raises(ValueError, match="title is required"):
            BaseChart(title="", x_label="X", y_label="Y", footnote="Source")

    def test_constructor_raises_on_missing_x_label(self):
        """Test that ValueError is raised when x_label is missing."""
        with pytest.raises(ValueError, match="x_label and y_label are required"):
            BaseChart(title="Test", x_label="", y_label="Y", footnote="Source")

    def test_constructor_raises_on_missing_y_label(self):
        """Test that ValueError is raised when y_label is missing."""
        with pytest.raises(ValueError, match="x_label and y_label are required"):
            BaseChart(title="Test", x_label="X", y_label="", footnote="Source")

    def test_color_palette_exists(self):
        """Test that color palette is defined."""
        chart = BaseChart(title="Test", x_label="X", y_label="Y", footnote="Source")
        assert hasattr(chart, "color_palette")
        assert len(chart.color_palette) == 6

    def test_get_color_palette(self):
        """Test _get_color_palette returns the palette."""
        chart = BaseChart(title="Test", x_label="X", y_label="Y", footnote="Source")
        palette = chart._get_color_palette()
        assert palette == chart.color_palette

    def test_get_next_color(self):
        """Test _get_next_color returns colors from palette."""
        chart = BaseChart(title="Test", x_label="X", y_label="Y", footnote="Source")
        color = chart._get_next_color(0)
        assert color == chart.color_palette[0]

    def test_get_next_color_wraps(self):
        """Test _get_next_color wraps around the palette."""
        chart = BaseChart(title="Test", x_label="X", y_label="Y", footnote="Source")
        color = chart._get_next_color(6)
        assert color == chart.color_palette[0]

    def test_build_returns_fig_and_ax(self):
        """Test that build() returns figure and axes."""
        chart = BaseChart(title="Test", x_label="X", y_label="Y", footnote="Source")
        fig, ax = chart.build()
        assert fig is not None
        assert ax is not None

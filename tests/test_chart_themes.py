"""End-to-end custom themes through the public chart API."""

from io import BytesIO

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest
from matplotlib.colors import to_hex, to_rgb, to_rgba
from matplotlib.image import imread

from datavizlib import BarChart, Frame, LineChart, Stylist, Theme
from datavizlib.theme import THEMES_BY_LOOK


@pytest.fixture(params=[BarChart, LineChart])
def chart_type(request):
    return request.param


@pytest.fixture(params=["explore", "explain"])
def look(request):
    return request.param


@pytest.fixture
def theme():
    return Theme(
        name="custom",
        data_color="#445566",
        highlight_color="#AA4400",
        figure_background="#F3F4F6",
        axes_background="#E7EEF5",
        font_family="monospace",
        title_color="#223344",
        axis_color="#556677",
        title_size=17,
        subtitle_size=12,
        axis_label_size=11,
        tick_label_size=9,
        footnote_size=7,
        spine_left=False,
    )


@pytest.fixture
def df():
    return pd.DataFrame({"x": [0, 1, 2], "y": [4, 5, 6], "other": [6, 4, 5]})


@pytest.fixture
def chart(chart_type, look, theme):
    labels = (
        {"category_label": "Category", "value_label": "Value"}
        if chart_type is BarChart else {"x_label": "Category", "y_label": "Value"}
    )
    chart = chart_type(
        look=look,
        theme=theme,
        title="Title",
        subtitle="Subtitle",
        footnote="Source",
        **labels,
    )
    yield chart
    plt.close(chart.frame.fig)


def add_series(chart, df, column="y", **kwargs):
    if isinstance(chart, BarChart):
        return chart.add_data(df, category="x", value=column, **kwargs)
    return chart.add_data(df, x="x", y=column, **kwargs)


def test_chart_and_frame_share_supplied_theme(chart, theme):
    assert chart.theme is theme
    assert chart.frame.stylist is chart._stylist
    assert chart.frame.stylist.theme is theme


def test_omitting_theme_preserves_look_default(chart_type, look):
    chart = chart_type(look=look, title="Title", subtitle="Subtitle", footnote="Source")
    try:
        assert chart.theme is THEMES_BY_LOOK[look]
    finally:
        plt.close(chart.frame.fig)


def test_custom_data_color_is_used_for_all_series(chart, df, theme):
    add_series(chart, df)
    add_series(chart, df, column="other")
    chart._render()

    assert [series.color for series in chart.series] == [theme.data_color] * 2
    colors = (
        [to_hex(bar.get_facecolor()) for bar in chart.frame.ax.patches]
        if isinstance(chart, BarChart)
        else [to_hex(line.get_color()) for line in chart.frame.ax.lines]
    )
    assert colors and set(colors) == {theme.data_color}


def test_explicit_series_color_overrides_custom_theme(chart, df):
    add_series(chart, df, color="#AA00CC")
    chart._render()

    artist = (
        chart.frame.ax.patches[0]
        if isinstance(chart, BarChart) else chart.frame.ax.lines[0]
    )
    color = artist.get_facecolor() if isinstance(chart, BarChart) else artist.get_color()
    assert to_hex(color) == "#aa00cc"


def test_custom_frame_styling_is_applied_on_every_render(chart, df, theme):
    add_series(chart, df, label="Data")
    if isinstance(chart, LineChart):
        chart.label(at=df["x"].iloc[[-1]])

    for _ in range(2):
        chart._render()
        fig, ax = chart.frame.fig, chart.frame.ax

        assert to_hex(fig.get_facecolor()) == theme.figure_background.lower()
        assert to_hex(ax.get_facecolor()) == theme.axes_background.lower()
        assert not ax.spines["left"].get_visible()
        assert to_hex(ax.spines["bottom"].get_edgecolor()) == theme.axis_color
        assert to_hex(next(text for text in fig.texts if text.get_text() == "Title").get_color()) == theme.title_color
        assert len(fig.texts) == 3
        assert all(text.get_fontfamily() == ["monospace"] for text in fig.texts)
        assert ax.xaxis.label.get_fontfamily() == ["monospace"]
        assert ax.yaxis.label.get_fontfamily() == ["monospace"]
        assert all(
            text.get_fontfamily() == ["monospace"]
            for text in ax.get_xticklabels() + ax.get_yticklabels()
        )
        assert all(
            axis.get_offset_text().get_fontfamily() == ["monospace"]
            for axis in (ax.xaxis, ax.yaxis)
        )
        assert all(
            text.get_fontfamily() == ["monospace"]
            for text in ax.get_legend().get_texts()
        )
        if isinstance(chart, LineChart):
            assert ax.texts[0].get_fontfamily() == ["monospace"]


def test_saved_png_contains_both_theme_backgrounds(chart, df, theme):
    add_series(chart, df)
    with BytesIO() as output:
        chart.save(output, format="png")
        output.seek(0)
        pixels = imread(output, format="png")

    np.testing.assert_allclose(pixels[0, 0], to_rgba(theme.figure_background), atol=1 / 255)
    axes_pixels = np.all(
        np.isclose(pixels[:, :, :3], to_rgb(theme.axes_background), atol=1 / 255),
        axis=2,
    )
    assert np.count_nonzero(axes_pixels) > 100


def test_saved_svg_contains_custom_font_and_backgrounds(chart, df, theme):
    add_series(chart, df, label="Data")
    with matplotlib.rc_context({"svg.fonttype": "none"}):
        with BytesIO() as output:
            chart.save(output, format="svg")
            svg = output.getvalue().decode()

    assert "DejaVu Sans Mono" in svg
    assert f"fill: {theme.figure_background.lower()}" in svg
    assert f"fill: {theme.axes_background.lower()}" in svg


def test_explicit_save_background_and_transparency_are_preserved(chart, df):
    add_series(chart, df)
    with BytesIO() as output:
        chart.save(output, format="png", facecolor="#112233")
        output.seek(0)
        pixels = imread(output, format="png")
    np.testing.assert_allclose(pixels[0, 0], to_rgba("#112233"), atol=1 / 255)

    with BytesIO() as output:
        chart.save(output, format="png", transparent=True)
        output.seek(0)
        pixels = imread(output, format="png")
    assert pixels[0, 0, 3] == 0


@pytest.mark.parametrize("missing", ["title", "subtitle", "footnote"])
def test_custom_theme_does_not_bypass_explain_requirements(chart_type, theme, missing):
    chrome = {"title": "Title", "subtitle": "Subtitle", "footnote": "Source"}
    del chrome[missing]

    with pytest.raises(ValueError, match=missing):
        chart_type(look="explain", theme=theme, **chrome)


def test_explore_accepts_custom_theme_without_text(chart_type, theme):
    chart = chart_type(look="explore", theme=theme)
    try:
        assert chart.theme is theme
    finally:
        plt.close(chart.frame.fig)


def test_custom_theme_does_not_bypass_invalid_look(chart_type, theme):
    with pytest.raises(ValueError, match="look"):
        chart_type(look="invalid", theme=theme)


@pytest.mark.parametrize("orientation", ["vertical", "horizontal"])
def test_bar_highlights_preserve_explicit_per_bar_colors(df, theme, orientation):
    chart = BarChart(look="explore", theme=theme, orientation=orientation)
    try:
        chart.add_data(df, category="x", value="y", color=["#112233", "#334455", "#556677"])
        chart.highlight([1])
        chart.highlight([2], color="#AABBCC")
        chart._render()

        assert [to_hex(bar.get_facecolor()) for bar in chart.frame.ax.patches] == [
            "#112233", theme.highlight_color.lower(), "#aabbcc",
        ]
    finally:
        plt.close(chart.frame.fig)


def test_standalone_frame_applies_backgrounds_and_font_family(theme):
    frame = Frame(look="explore", x_label="X", stylist=Stylist(theme))
    try:
        frame.build()

        assert to_hex(frame.fig.get_facecolor()) == theme.figure_background.lower()
        assert to_hex(frame.ax.get_facecolor()) == theme.axes_background.lower()
        assert frame.ax.xaxis.label.get_fontfamily() == ["monospace"]
    finally:
        plt.close(frame.fig)

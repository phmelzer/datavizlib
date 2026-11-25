"""Store one series' data and appearance settings, with shared intake checks.

Charts create Series objects and interpret their stored settings when drawing.
This module does not select observations, calculate geometry, or own artists.
"""

from collections.abc import Hashable
from dataclasses import dataclass
from typing import Literal, TypedDict

import pandas as pd
from matplotlib.typing import ColorType

Placement = Literal["inside", "outside"]


class _HighlightStyle(TypedDict, total=False):
    """Optional appearance overrides; omitted properties remain unchanged."""

    color: ColorType
    markerbordercolor: ColorType
    bordercolor: ColorType
    linewidth: float
    borderwidth: float
    opacity: float
    linestyle: str
    marker: str
    markersize: float
    markerborderwidth: float


@dataclass(frozen=True)
class _HighlightRequest:
    """Store appearance overrides and their data-value selection.

    observations contains line x-values or bar categories, not row indices.
    None selects all observations. Charts interpret and validate these settings.
    """

    observations: tuple[Hashable, ...] | None
    style: _HighlightStyle


@dataclass(frozen=True)
class _LabelRequest:
    """Store direct-label content, selection, and appearance settings.

    observations uses the same data-value selection as highlights. None-valued
    options keep earlier settings when requests overlap. Number options apply
    to values both on their own and within text templates.

    placement applies to bars; offset applies to lines. Both offset and spacing
    are in points. This record stores settings without formatting or drawing.
    """

    observations: tuple[Hashable, ...] | None
    format: Literal["number", "percent"] | None = None
    decimals: int | None = None
    thousands: bool | None = None
    content: Literal["value", "series", "both"] | None = None
    text: str | None = None
    label_column: Hashable | None = None
    color: ColorType | None = None
    fontsize: float | None = None
    fontweight: str | int | None = None
    spacing: float | None = None
    placement: Placement | None = None
    offset: tuple[float, float] | None = None

    @property
    def effective_spacing(self) -> float:
        return 6 if self.spacing is None else self.spacing


class Series:
    """Data and appearance settings for one series added to a chart.

    The DataFrame is retained by reference, not copied. Baseline appearance is
    stored separately from highlight and label requests, which the chart
    applies during rendering. Series itself performs no validation or drawing.
    """

    def __init__(self, df, x, y, color, label=None, **style):
        """Store data and baseline appearance supplied by the chart.

        Args:
            df: DataFrame containing the series' observations.
            x: Column key for line x-values or bar categories.
            y: Column key for plotted values, regardless of bar orientation.
            color: Resolved baseline color, or a list of per-row colors.
            label: Optional series name used for legends and direct labels.
            **style: Chart-specific baseline settings, such as line width,
                markers, bar borders, or transparency.

        Highlight and label requests start empty. The chart owns validation,
        theme-default resolution, and subsequent rendering.
        """
        self.df = df
        self.x = x
        self.y = y
        self.color = color
        self.label = label
        self.style = style
        self.highlights: list[_HighlightRequest] = []
        self.labels: list[_LabelRequest] = []


def require_xy_columns(df, x, y):
    """Require a DataFrame containing both plotted column keys.

    Checks only the table type and column presence. Chart-specific checks for
    empty data, duplicate columns/categories, and value validity belong to the
    calling chart.

    Raises:
        ValueError: df is not a DataFrame or a required column is absent.
    """
    if not isinstance(df, pd.DataFrame):
        raise ValueError("df must be a pandas DataFrame")
    if x not in df.columns:
        raise ValueError(f"Column '{x}' not found in DataFrame")
    if y not in df.columns:
        raise ValueError(f"Column '{y}' not found in DataFrame")


def resolve_color(color, default_color, n_rows=None):
    """Resolve a baseline color without validating Matplotlib color syntax.

    Args:
        color: Explicit color, per-row color list, or None to use the default.
        default_color: Fallback color when color is None.
        n_rows: Optional expected length for a per-row color list.

    Returns:
        The supplied color/list unchanged, or default_color. Lists are not copied.

    Raises:
        ValueError: A color list does not match n_rows when it is supplied.
    """
    if isinstance(color, list):
        if n_rows is not None and len(color) != n_rows:
            raise ValueError(
                "color must be a single value or a list matching the number of rows"
            )
        return color
    if color is not None:
        return color
    return default_color

"""Shared Series intake: table checks and colour at add_data."""

import pandas as pd


class Series:
    """One labelled set of values added to a Chart."""

    def __init__(self, df, x, y, color, label=None, **style):
        self.df = df
        self.x = x
        self.y = y
        self.color = color
        self.label = label
        self.style = style


def require_xy_columns(df, x, y):
    if not isinstance(df, pd.DataFrame):
        raise ValueError("df must be a pandas DataFrame")
    if x not in df.columns:
        raise ValueError(f"Column '{x}' not found in DataFrame")
    if y not in df.columns:
        raise ValueError(f"Column '{y}' not found in DataFrame")


def resolve_color(color, palette, index, n_rows=None):
    if isinstance(color, list):
        if n_rows is not None and len(color) != n_rows:
            raise ValueError(
                "color must be a single value or a list matching the number of rows"
            )
        return color
    if color is not None:
        return color
    return palette[index % len(palette)]

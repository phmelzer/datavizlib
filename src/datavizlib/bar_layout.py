"""Bar spacing math. No Figure required."""


def cap_group_width(width=0.8):
    """Total width of one category group, capped so groups do not overlap."""
    return min(0.9, width)

def grouped_bar_positions(n_categories, n_series, width=0.8, inner_gap=0.02):
    """
    Return (centers_per_series, bar_width, category_centers).

    centers_per_series is a list of n_series lists, each n_categories long.
    """
    category_centers = list(range(n_categories))
    group_width = cap_group_width(width)
    gap = float(inner_gap) * group_width
    total_gap = gap * max(0, n_series - 1)
    if total_gap >= group_width:
        gap = 0.0
        total_gap = 0.0
    bar_width = (group_width - total_gap) / n_series
    base = [c - group_width / 2 + bar_width / 2 for c in category_centers]
    centers = [
        [b + idx * (bar_width + gap) for b in base] for idx in range(n_series)
    ]
    return centers, bar_width, category_centers


def stacked_bar_offsets(series_values):
    """
    Return start offsets (bottom or left) for each series.

    series_values is a list of series, each a list of category values.
    """
    n_categories = len(series_values[0]) if series_values else 0
    running = [0] * n_categories
    offsets = []
    for values in series_values:
        offsets.append(list(running))
        running = [total + value for total, value in zip(running, values)]
    return offsets

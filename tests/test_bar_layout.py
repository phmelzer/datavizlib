"""Bar spacing as numbers, independent of a Figure."""

from datavizlib.bar_layout import grouped_bar_positions, stacked_bar_offsets


def test_grouped_two_series_two_categories():
    centers, bar_width, category_centers = grouped_bar_positions(
        n_categories=2, n_series=2, width=0.8, inner_gap=0.02
    )

    assert list(category_centers) == [0, 1]
    assert bar_width == 0.392
    assert [round(v, 3) for v in centers[0]] == [-0.204, 0.796]
    assert [round(v, 3) for v in centers[1]] == [0.204, 1.204]


def test_grouped_single_series_sits_on_category_centers():
    centers, bar_width, category_centers = grouped_bar_positions(
        n_categories=3, n_series=1, width=0.8, inner_gap=0.02
    )

    assert list(category_centers) == [0, 1, 2]
    assert bar_width == 0.8
    assert list(centers[0]) == list(category_centers)


def test_stacked_offsets_accumulate_previous_series():
    offsets = stacked_bar_offsets([[1, 2], [3, 4], [5, 6]])

    assert offsets[0] == [0, 0]
    assert offsets[1] == [1, 2]
    assert offsets[2] == [4, 6]


def test_grouped_zeroes_gap_when_it_would_exceed_width():
    centers, bar_width, _category_centers = grouped_bar_positions(
        n_categories=1, n_series=2, width=0.8, inner_gap=2.0
    )

    assert bar_width == 0.4
    assert centers[0][0] == -0.2
    assert centers[1][0] == 0.2

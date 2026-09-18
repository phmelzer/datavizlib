import pandas as pd

from datavizlib.charts.bar import BarChart


def _explain(**kwargs):
    defaults = dict(
        title="Test Bar Chart",
        subtitle="Context",
        x_label="Category",
        y_label="Value",
        footnote="Source",
    )
    defaults.update(kwargs)
    return defaults


def test_bar_chart_add_data_and_show():
    df = pd.DataFrame(
        {
            "category": ["Direct Sales", "Indirect Sales", "Total Sales"],
            "value": [8, 12, 18],
        }
    )

    chart = BarChart(**_explain())
    chart.add_data(
        df,
        x="category",
        y="value",
        label="Series 1",
        color=["#00005F", "#D3D3D3", "#D3D3D3"],
    )

    fig, ax = chart.show()

    assert fig is not None
    assert ax is not None
    assert len(ax.containers) == 1
    assert len(ax.containers[0]) == 3


def test_bar_chart_stacked_horizontal_show():
    df = pd.DataFrame(
        {
            "category": ["A", "B"],
            "vaccinated": [30, 40],
            "missed": [20, 10],
        }
    )

    chart = BarChart(
        **_explain(
            title="Stacked Horizontal Bar Chart",
            x_label="Count",
            y_label="Center",
        ),
        stacked=True,
        orientation="horizontal",
    )

    chart.add_data(df, x="category", y="missed", label="Missed", color="#D70000")
    chart.add_data(df, x="category", y="vaccinated", label="Vaccinated", color="#55C3F0")

    fig, ax = chart.show()

    assert fig is not None
    assert ax is not None
    assert len(ax.containers) == 2
    assert all(len(container) == 2 for container in ax.containers)

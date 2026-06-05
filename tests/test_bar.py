import pandas as pd

from datavizlib.charts.bar import BarChart


def test_bar_chart_add_data_and_render():
    df = pd.DataFrame(
        {
            "category": ["Direct Sales", "Indirect Sales", "Total Sales"],
            "value": [8, 12, 18],
        }
    )

    chart = BarChart(
        title="Test Bar Chart",
        x_label="Category",
        y_label="Value",
        footnote="Source",
    )

    chart.add_data(
        df,
        x="category",
        y="value",
        label="Series 1",
        color=["#00005F", "#D3D3D3", "#D3D3D3"],
    )

    fig, ax = chart.render()

    assert fig is not None
    assert ax is not None
    assert len(ax.containers) == 1
    assert len(ax.containers[0]) == 3

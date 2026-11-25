# 📊 datavizlib

Tools and practical guidance for creating clear, effective data visualizations.

Build line and bar charts with opinionated Matplotlib-based defaults for layout,
typography, and color. Highlight important data, add direct labels, and customize
the result without repetitive formatting code. The underlying figure and axes
remain accessible when you need more control.

For the reasoning behind visualization design choices, explore the
[principles, techniques, checklists, and visualization guidance](knowledge/README.md).

## Installation

Requires Python 3.12 or newer.

Install from PyPI:

```bash
pip install datavizlib
```

For development, clone the repository and run:

```bash
uv sync
```

This installs the package in editable mode with development tools, including
pytest, pre-commit, and Jupyter. With pip 25.1 or newer, use
`pip install -e . --group dev` instead.

## Quick Start

Create a horizontal bar chart, emphasize the leading region, and label its value:

```python
import pandas as pd

from datavizlib import BarChart

sales = pd.DataFrame({
    "region": ["North", "South", "East", "West"],
    "actual": [1250, 980, 1420, 1680],
})

chart = BarChart(
    title="West leads regional sales",
    subtitle="Regional sales in USD thousands, 2024",
    value_label="Sales (USD thousands)",
    footnote="Source: illustrative data.",
    orientation="horizontal",
)
(
    chart
    .add_data(sales, category="region", value="actual")
    .highlight(categories=["West"])
    .label(categories=["West"], thousands=True)
    .show()
)
```

The default `look="explain"` requires a title, subtitle, and footnote.
Use `look="explore"` for a quick chart without those requirements.

## Guides

The demo notebooks provide sample data, parameter guidance, and focused runnable
examples. Function docstrings explain individual parameters and defaults while
you code.

| Guide | Covers |
| --- | --- |
| [Line charts](snippets/line_chart_demo.ipynb) | Single and multiple series, basic line/marker styling, axes, legends, and export. |
| [Bar charts](snippets/bar_chart_demo.ipynb) | Grouped and stacked bars, orientation, widths/gaps, category ordering, and export. |
| [Highlighting](snippets/highlighting_demo.ipynb) | Selecting and styling lines, points, and bars, including borders and opacity. |
| [Direct labels](snippets/labeling_demo.ipynb) | Label content, number formatting, appearance, placement, and repeated calls. |
| [Themes](snippets/theme_demo.ipynb) | Explore/explain looks, custom colors, typography, backgrounds, and export. |

## Contributing

Contributions to both the library and visualization guidance are welcome.
Have a question, suggestion, or idea for a contribution?
[Open an issue](https://github.com/phmelzer/datavizlib/issues) to get in touch.

## License

`datavizlib` is released under the MIT License. See [LICENSE](LICENSE) for details.

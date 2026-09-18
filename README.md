# 📊 datavizlib

Opinionated matplotlib-based Python tooling for building clean, consistent, presentation-ready charts.

## Installation

Install from PyPI:

```bash
pip install datavizlib
```

Or install locally for development:

```bash
pip install -e .
```

## Quick Start

```python
from datavizlib import LineChart

chart = LineChart(
    title="Monthly revenue",
    subtitle="Actual vs forecast",
    x_label="Month",
    y_label="Revenue",
    footnote="Source: finance team",
)

chart.build()
chart.add_data(df, x="month", y="revenue", linestyle="solid")
chart.add_data(df, x="month", y="forecast", linestyle="dotted")
fig, ax = chart.show()
# or: fig, ax = chart.save("revenue.png")
```

Explanation is the default Look and requires a title, subtitle, and footnote. For a quieter sketch with no required chrome:

```python
chart = LineChart(look="explore")
```

`show()` and `save()` return the matplotlib `(Figure, Axes)` pair. Unusual layouts may still use that pair; ordinary finishing (axis range, number format, end labels) stays on the Chart.

## Contributing

Contributions are welcome.

## License

`datavizlib` is released under the MIT License. See `LICENSE` for details.

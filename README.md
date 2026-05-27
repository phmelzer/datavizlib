# 📊 datavizlib

Opinionated matplotlib-based Python tooling for building clean, consistent, presentation-ready charts.

## Features

- Simple, reusable chart classes for business reporting
- Storytelling-friendly defaults and layout structure
- Built on top of `matplotlib` with minimal ceremony
- Fast setup for line charts and other visualizations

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
    y_label="Revenue"
)

chart.build()
chart.add_data(df, x="month", y="revenue", linestyle="solid")
chart.add_data(df, x="month", y="forecast", linestyle="dotted")
chart.render()
```

## Project Structure

```
src/
└── datavizlib/
    ├── charts/     # chart implementations
    ├── base/       # shared chart and layout logic
    ├── features/   # reusable visualization helpers
    └── utils/      # helper utilities

snippets/           # example notebooks and demos
LICENSE
README.md
pyproject.toml
```

## Contributing

Contributions are welcome. For local development, use editable install and run tests from `tests/`.

## License

`datavizlib` is released under the MIT License. See `LICENSE` for details.

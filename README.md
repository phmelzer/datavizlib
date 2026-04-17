# 📊 datavizlib

**An opinionated Python library for building clean, consistent, and storytelling-focused data visualizations on top of matplotlib.**

## Overview

`datavizlib` provides a structured way to create **clear, high-quality visualizations quickly**, especially in day-to-day business workflows.

Built on top of matplotlib, datavizlib introduces a guided layer that enforces best practices for data visualization and storytelling — without sacrificing low-level control.

It focuses on clarity, consistency, and speed, helping you move from raw plots to presentation-ready visuals quickly and reliably.

## Usage

```python
from datavizlib.line import LineChart

chart = LineChart(
    title="Sales increased",
    x_label="Year",
    y_label="Sales"
)

chart.build()
chart.add_data(df, x="year", y="sales")

chart.render()
```

## Repository Structure

The project is structured to separate core chart logic, reusable features, and practical examples:

```
datavizlib/
├── src/
│   └── datavizlib/
│       ├── base/        # core chart and layout logic
│       ├── charts/      # chart types (e.g. LineChart)
│       ├── features/    # reusable visualization features
│       └── utils/       # helper functions (e.g. transforms, bbox)
│
├── snippets/            # example visualizations
│
├── README.md
```

- `base/` contains the foundational chart structure (layout, styling)  
- `charts/` defines chart types (e.g. line, bar)  
- `features/` implements reusable best practices (e.g. trendlines, highlights)  
- `snippets/` provides real-world examples and inspiration  

## Snippets

The repository includes a collection of reusable visualization snippets located in the `snippets/` directory.

These serve as:

- reference implementations  
- design inspiration  
- practical examples for common use cases  

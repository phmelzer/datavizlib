# filepath: tests/test_line.py
"""Tests for LineChart class."""

import pandas as pd
import pytest

from datavizlib.line import LineChart


class TestLineChart:
    """Test suite for LineChart."""

    @pytest.fixture
    def sample_data(self):
        """Create sample DataFrame for testing."""
        return pd.DataFrame(
            {"year": [2020, 2021, 2022, 2023, 2024], "sales": [100, 150, 130, 180, 200]}
        )

    def test_constructor(self):
        """Test that LineChart can be created."""
        chart = LineChart(title="Test", x_label="X", y_label="Y")
        assert chart.title == "Test"
        assert chart._data is None

    def test_add_data(self, sample_data):
        """Test add_data stores the data correctly."""
        chart = LineChart(title="Test", x_label="X", y_label="Y")
        result = chart.add_data(sample_data, x="year", y="sales")

        assert chart._data is sample_data
        assert chart._x_column == "year"
        assert chart._y_column == "sales"
        assert result is chart  # method chaining

    def test_add_data_returns_self_for_chaining(self, sample_data):
        """Test add_data returns self for method chaining."""
        chart = LineChart(title="Test", x_label="X", y_label="Y")
        result = chart.add_data(sample_data, x="year", y="sales")
        assert result is chart

    def test_add_data_raises_on_non_dataframe(self):
        """Test add_data raises ValueError when given non-DataFrame."""
        chart = LineChart(title="Test", x_label="X", y_label="Y")
        with pytest.raises(ValueError, match="must be a pandas DataFrame"):
            chart.add_data([1, 2, 3], x="a", y="b")

    def test_add_data_raises_on_missing_x_column(self, sample_data):
        """Test add_data raises ValueError when x column is missing."""
        chart = LineChart(title="Test", x_label="X", y_label="Y")
        with pytest.raises(ValueError, match="Column 'invalid' not found"):
            chart.add_data(sample_data, x="invalid", y="sales")

    def test_add_data_raises_on_missing_y_column(self, sample_data):
        """Test add_data raises ValueError when y column is missing."""
        chart = LineChart(title="Test", x_label="X", y_label="Y")
        with pytest.raises(ValueError, match="Column 'invalid' not found"):
            chart.add_data(sample_data, x="year", y="invalid")

    def test_render_raises_without_data(self):
        """Test render raises ValueError when no data has been added."""
        chart = LineChart(title="Test", x_label="X", y_label="Y")
        with pytest.raises(ValueError, match="No data added"):
            chart.render()

    def test_render_returns_fig_and_ax(self, sample_data):
        """Test render returns figure and axes."""
        chart = LineChart(title="Test", x_label="X", y_label="Y")
        chart.add_data(sample_data, x="year", y="sales")
        fig, ax = chart.render()

        assert fig is not None
        assert ax is not None

    def test_full_workflow(self, sample_data):
        """Test complete workflow: create -> build -> add_data -> render."""
        chart = LineChart(title="Sales", x_label="Year", y_label="Sales")
        chart.build()
        chart.add_data(sample_data, x="year", y="sales")
        fig, ax = chart.render()

        assert fig is not None
        assert ax is not None

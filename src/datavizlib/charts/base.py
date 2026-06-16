"""
BaseChart - Base class for building consistent charts.

A minimal, opinionated layer on top of matplotlib that helps create
charts that are easy to read and quick to understand.

It enforces a consistent layout and visual structure, focusing on alignment, hierarchy,
and clarity.
"""

import matplotlib.pyplot as plt
from matplotlib.transforms import Bbox


class BaseChart:
    """
    Base chart class enforcing a clear and consistent layout for data visualizations.
    """

    # ALDI color palette
    ALDI_PALETTE = [
        "#00005F",  # Navy
        "#FF7800",  # Orange
        "#FFC800",  # Yellow
        "#55C3F0",  # Light blue
        "#D70000",  # Red
        "#439538",  # Green
    ]

    FONT_SIZES = {
        "title": 14,
        "subtitle": 10,
        "axis_label": 10,
        "tick_label": 10,
        "footnote": 8,
    }

    def __init__(self, title, x_label, y_label, footnote, subtitle=None):
        """
        Initialize chart with required elements.

        Args:
            title (str)
            subtitle (str, optional)
            x_label (str)
            y_label (str)
            footnote (str)

        Raises:
            ValueError: If required parameters are missing.
        """

        self._validate_inputs(title, x_label, y_label, footnote)

        self.fig, self.ax = plt.subplots()

        self.title = title
        self.subtitle = subtitle
        self.x_label = x_label
        self.y_label = y_label
        self.footnote = footnote

        self._configure_layout()

        self.color_palette = self.ALDI_PALETTE.copy()

        # Grey as background color leaving black and other colors for stronger contrast
        self.background_color = "#808080"

        self.black_color = "#000000"

    def _validate_inputs(self, title, x_label, y_label, footnote):
        """Ensure required elements are provided."""
        if not title:
            raise ValueError("title is required")
        if not footnote:
            raise ValueError("footnote is required")

    def _configure_layout(self):
        """
        Configure layout with intentional white space.

        Ensures that titles and subtitles have sufficient space and do not
        overlap with the chart area.
        """

        if self.subtitle:
            top_margin = 0.80  # More space for subtitle
        else:
            top_margin = 0.88  # Less space needed

        # If no x_label is provided, reduce the bottom margin so footnote
        # and the plot sit closer together.
        if self.x_label and str(self.x_label).strip():
            bottom_margin = 0.15
        else:
            bottom_margin = 0.10

        self.fig.subplots_adjust(
            left=0.0,
            right=1.0,
            top=top_margin,
            bottom=bottom_margin,
        )

    def _get_color_palette(self):
        """Return the chart color palette."""
        return self.color_palette

    def _get_next_color(self, index=0):
        """Return a color from the palette."""
        return self.color_palette[index % len(self.color_palette)]

    def add_data(self, df, **kwargs):
        """
        Add data to the chart.

        This is a standard interface for all chart types. Subclasses must
        override this method to implement their specific data handling logic.

        Args:
            df: pandas DataFrame containing the data
            **kwargs: Chart-specific arguments (e.g., x, y for LineChart)

        Returns:
            self for method chaining

        Raises:
            NotImplementedError: Always (must be overridden by subclass)
        """
        raise NotImplementedError("Subclasses must implement add_data()")

    def build(self):
        """
        Assemble chart following best practices.

        Steps:
        1. Remove visual clutter
        2. Add and style axis labels
        3. Align labels for readability
        4. Add title, subtitle, and footnote

        Returns:
            tuple: (Figure, Axes)
        """

        # Remove unnecessary spines for better readability
        self._clean_spines()

        # Add axis labels with proper styling
        self._add_axis_labels()

        # Style tick labels
        self.ax.tick_params(
            axis="both",
            colors=self.background_color,
            labelsize=self.FONT_SIZES["tick_label"],
        )

        # Force layout calculation
        self.fig.canvas.draw()

        # Align labels to axis boundaries only for labels that were drawn
        if self.y_label and str(self.y_label).strip():
            self._align_y_label_to_tick()
        if self.x_label and str(self.x_label).strip():
            self._align_x_label_to_tick()

        # Re-draw after label movement
        self.fig.canvas.draw()

        # Add title elements
        self._add_title()
        self._add_subtitle()
        self._add_footnote()

        return self.fig, self.ax

    def _clean_spines(self):
        """
        Remove unnecessary spines.

        Reduces cognitive load and keeps the focus on the data.
        """
        self.ax.spines["top"].set_visible(False)
        self.ax.spines["right"].set_visible(False)
        self.ax.spines["left"].set_color(self.background_color)
        self.ax.spines["bottom"].set_color(self.background_color)

    def _add_axis_labels(self):
        """
        Add axis labels.

        Labels are styled and positioned to be easy to locate and read quickly.
        """
        # Only draw axis labels when non-empty to avoid reserving layout space
        if self.x_label and str(self.x_label).strip():
            self.ax.set_xlabel(
                self.x_label.upper(),
                rotation=0,
                ha="left",
                va="top",
                fontsize=self.FONT_SIZES["axis_label"],
                color=self.background_color,
            )
            self.ax.xaxis.label.set_color(self.background_color)

        if self.y_label and str(self.y_label).strip():
            self.ax.set_ylabel(
                self.y_label.upper(),
                rotation=90,
                ha="left",
                va="top",
                fontsize=self.FONT_SIZES["axis_label"],
                color=self.background_color,
            )
            self.ax.yaxis.label.set_color(self.background_color)

    def _align_y_label_to_tick(self):
        """
        Align y-label top with the top of the y-axis.

        The label's top edge aligns with where the axis line ends,
        improving scanability and reducing unnecessary eye movement.
        """
        renderer = self.fig.canvas.get_renderer()

        # Place at a known reference point to measure offset
        ref_y = 0.5
        self.ax.yaxis.set_label_coords(-0.10, ref_y)
        self.fig.canvas.draw()

        # Measure where the top of the label ended up in axes coords
        bbox = self.ax.yaxis.label.get_window_extent(renderer=renderer)
        bbox_axes = bbox.transformed(self.ax.transAxes.inverted())

        # Shift so the label's top (y1) aligns with axis top (1.0)
        shift = 1.0 - bbox_axes.y1
        self.ax.yaxis.set_label_coords(-0.10, ref_y + shift)

    def _align_x_label_to_tick(self):
        """
        Align x-label left with the start of the x-axis.

        The label's left edge aligns with where the axis line begins,
        supporting natural left-to-right reading flow.
        """
        renderer = self.fig.canvas.get_renderer()

        # Place at a known reference point to measure offset
        ref_x = 0.5
        self.ax.xaxis.set_label_coords(ref_x, -0.10)
        self.fig.canvas.draw()

        # Measure where the left of the label ended up in axes coords
        bbox = self.ax.xaxis.label.get_window_extent(renderer=renderer)
        bbox_axes = bbox.transformed(self.ax.transAxes.inverted())

        # Shift so the label's left (x0) aligns with axis start (0.0)
        shift = 0.0 - bbox_axes.x0
        self.ax.xaxis.set_label_coords(ref_x + shift, -0.10)

    def _get_ylabel_bbox(self):
        """
        Get the bounding box (figure coordinates) of the leftmost y-axis content.

        When a y-label is present, this is the y-label itself. When it is
        omitted (empty), there is no y-axis title to align to, so fall back to
        the y tick labels (e.g. category names on a horizontal bar chart). This
        lets titles/subtitles left-align to the leftmost visible axis content
        regardless of whether a y-label was provided.
        """
        renderer = self.fig.canvas.get_renderer()

        if self.y_label and str(self.y_label).strip():
            bbox = self.ax.yaxis.label.get_window_extent(renderer=renderer)
        else:
            # No y-label: align to the y tick labels (their text) instead of
            # the empty, zero-width label that would otherwise sit at figure
            # x=0. Using the label text — rather than the full axis tight bbox —
            # anchors to the visible label edge, independent of tick-mark length.
            tick_extents = [
                t.get_window_extent(renderer=renderer)
                for t in self.ax.get_yticklabels()
                if t.get_text()
            ]
            if tick_extents:
                bbox = Bbox.union(tick_extents)
            else:
                bbox = self.ax.yaxis.get_tightbbox(renderer=renderer)
            if bbox is None:
                # Y-axis not visible at all: fall back to the axes left edge,
                # matching how _add_footnote anchors to the plot start.
                x_display, _ = self.ax.transAxes.transform((0, 0))
                x_fig, _ = self.fig.transFigure.inverted().transform((x_display, 0))
                return {
                    "x0": x_fig,
                    "x1": x_fig,
                    "y0": 0.0,
                    "y1": 0.0,
                    "width": 0.0,
                    "height": 0.0,
                }

        bbox_fig = bbox.transformed(self.fig.transFigure.inverted())

        return {
            "x0": bbox_fig.x0,
            "x1": bbox_fig.x1,
            "y0": bbox_fig.y0,
            "y1": bbox_fig.y1,
            "width": bbox_fig.width,
            "height": bbox_fig.height,
        }

    def _add_title(self):
        """
        Add main title.

        The title should communicate the key message or insight,
        not just describe the data.
        """
        ylabel_bbox = self._get_ylabel_bbox()

        # Position based on whether subtitle exists
        y_pos = 0.91 if self.subtitle else 0.94

        self.title_bbox = self.fig.text(
            ylabel_bbox["x0"],
            y_pos,
            self.title,
            fontsize=self.FONT_SIZES["title"],
            ha="left",
        )

    def _add_subtitle(self):
        """
        Add subtitle below title.

        Provides context without overloading the main message.
        """
        if not self.subtitle:
            return

        ylabel_bbox = self._get_ylabel_bbox()

        # Fixed offset below title
        self.fig.text(
            ylabel_bbox["x0"],
            0.86,
            self.subtitle,
            fontsize=self.FONT_SIZES["subtitle"],
            ha="left",
            color=self.background_color,
        )

    def _add_footnote(self):
        """
        Add footnote below chart.

        Aligns with the start of the x-axis for visual consistency.
        Should include data source and assumptions.
        """
        if not self.footnote:
            return

        # Get the x-axis start (x=0 in axes coords) in figure coordinates
        x_display, _ = self.ax.transAxes.transform((0, 0))
        x_fig, _ = self.fig.transFigure.inverted().transform((x_display, 0))

        self.fig.text(
            x_fig,
            0.00,
            self.footnote,
            fontsize=self.FONT_SIZES["footnote"],
            ha="left",
            color=self.background_color,
        )

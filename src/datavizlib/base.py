"""
BaseChart - Base class for building consistent chart types.

A minimal, opinionated layer on top of matplotlib that helps create
charts that are easy to read and quick to understand.

It enforces a consistent layout and visual structure, focusing on
alignment, hierarchy, and clarity.
"""

import matplotlib.pyplot as plt


class BaseChart:
    """
    Base chart class enforcing a clear and consistent layout for data visualizations.

    Key principles:
    - Reduce clutter:
      Removes unnecessary visual elements introduced by matplotlib defaults
      to keep the focus on the data.

    - Enforce essential context:
      Every chart requires a title, axis labels, and a footnote to ensure
      clarity, interpretability, and credibility.

    - Create visual hierarchy:
      Uses alignment and intentional white space to guide the viewer’s eye
      and improve readability.

    - Use color strategically:
      Non-essential elements are de-emphasized using neutral tones (grey),
      reserving color for meaningful highlights.
    """

    # ALDI color palette
    DEFAULT_PALETTE = [
        "#00005F",  # Navy
        "#FF7800",  # Orange
        "#FFC800",  # Yellow
        "#55C3F0",  # Light blue
        "#D70000",  # Red
        "#439538",  # Green
    ]

    # Typography hierarchy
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

        self.color_palette = self.DEFAULT_PALETTE.copy()
        self.background_color = "#808080"

    def _validate_inputs(self, title, x_label, y_label, footnote):
        """Ensure required elements are provided."""
        if not title:
            raise ValueError("title is required")
        if not x_label or not y_label:
            raise ValueError("x_label and y_label are required")
        if not footnote:
            raise ValueError("footnote is required")

    def _configure_layout(self):
        """
        Configure layout with intentional white space.

        Ensures that titles and subtitles have sufficient space and do not
        overlap with the chart area.
        """
        if hasattr(self, "subtitle") and self.subtitle:
            top_margin = 0.82
        else:
            top_margin = 0.88

        self.fig.subplots_adjust(
            left=0.0,
            right=1.0,
            top=top_margin,
            bottom=0.12,
        )

        self.title_offset = 0.04

    def _get_color_palette(self):
        """Return the chart color palette."""
        return self.color_palette

    def _get_next_color(self, index=0):
        """Return a color from the palette."""
        return self.color_palette[index % len(self.color_palette)]

    def build(self):
        """
        Assemble chart following best practices.

        Steps:
        1. Remove visual clutter
        2. Add and style labels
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

        # Align labels for readability
        self._align_y_label_to_tick()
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
        self.ax.set_xlabel(
            self.x_label.upper(),
            rotation=0,
            ha="left",
            va="top",
            fontsize=self.FONT_SIZES["axis_label"],
            color=self.background_color,
        )
        self.ax.xaxis.label.set_color(self.background_color)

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
        Align y-label with the top tick.

        Improves scanability and reduces unnecessary eye movement.
        """
        renderer = self.fig.canvas.get_renderer()
        top_tick = max(self.ax.get_yticks())

        # Convert data coordinates to axes coordinates
        _, y_display = self.ax.transData.transform((0, top_tick))
        _, y_axes = self.ax.transAxes.inverted().transform((0, y_display))

        # Get label bounding box
        bbox = self.ax.yaxis.label.get_window_extent(renderer=renderer)
        bbox_axes = bbox.transformed(self.ax.transAxes.inverted())

        # Position label so its top aligns with top tick
        self.ax.yaxis.set_label_coords(-0.08, y_axes - bbox_axes.height)

    def _align_x_label_to_tick(self):
        """
        Align x-label with the first tick.

        Supports natural left-to-right reading flow.
        """
        renderer = self.fig.canvas.get_renderer()

        # Get first tick position
        xticks = self.ax.get_xticks()
        first_tick = min(xticks)

        # Convert to axes coordinates
        x_display, _ = self.ax.transData.transform((first_tick, 0))
        x_axes, _ = self.ax.transAxes.inverted().transform((x_display, 0))

        # Get label bounding box
        bbox = self.ax.xaxis.label.get_window_extent(renderer=renderer)
        bbox_axes = bbox.transformed(self.ax.transAxes.inverted())

        # Position at left edge of first tick
        self.ax.xaxis.set_label_coords(x_axes, -0.08)

    def _get_ylabel_bbox(self):
        """Get y-label bounding box in figure coordinates."""
        renderer = self.fig.canvas.get_renderer()
        bbox = self.ax.yaxis.label.get_window_extent(renderer=renderer)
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
        pos = self.ax.get_position()
        ylabel_bbox = self._get_ylabel_bbox()

        self.title_bbox = self.fig.text(
            ylabel_bbox["x0"],
            pos.y1 + self.title_offset,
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

        pos = self.ax.get_position()
        ylabel_bbox = self._get_ylabel_bbox()

        # Get title bounding box to calculate proper spacing
        renderer = self.fig.canvas.get_renderer()
        title_bbox = self.title_bbox.get_window_extent(renderer=renderer)
        title_bbox_fig = title_bbox.transformed(self.fig.transFigure.inverted())

        subtitle_spacing = 0.03 if self.subtitle else 0

        # Position subtitle below title
        self.fig.text(
            ylabel_bbox["x0"],
            title_bbox_fig.y0 - subtitle_spacing,
            self.subtitle,
            fontsize=self.FONT_SIZES["subtitle"],
            ha="left",
            color=self.background_color,
        )

    def _add_footnote(self):
        """
        Add footnote below chart.

        Should include data source and assumptions.
        """
        if not self.footnote:
            return

        # Align footnote with first x-axis tick (same as x-label)
        renderer = self.fig.canvas.get_renderer()
        xticks = self.ax.get_xticks()
        first_tick = min(xticks)

        # Convert to figure coordinates
        x_display, _ = self.ax.transData.transform((first_tick, 0))
        x_fig, _ = self.fig.transFigure.inverted().transform((x_display, 0))

        self.fig.text(
            x_fig,
            0.00,
            self.footnote,
            fontsize=self.FONT_SIZES["footnote"],
            ha="left",
            color=self.background_color,
        )

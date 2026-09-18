"""
BaseChart - Base class for building consistent charts.

A minimal, opinionated layer on top of matplotlib that helps create
charts that are easy to read and quick to understand.

It enforces a consistent layout and visual structure, focusing on alignment, hierarchy,
and clarity.
"""

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, StrMethodFormatter
from matplotlib.transforms import Bbox

from datavizlib.theme import THEMES_BY_LOOK


class BaseChart:
    """
    Base chart class enforcing a clear and consistent layout for data visualizations.
    """

    def __init__(
        self,
        title=None,
        x_label=None,
        y_label=None,
        footnote=None,
        subtitle=None,
        *,
        look="explain",
    ):
        """
        Initialize chart with required elements.

        Args:
            title (str)
            subtitle (str, optional in exploration Look)
            x_label (str, optional)
            y_label (str, optional)
            footnote (str)
            look: "explain" (default) or "explore"

        Raises:
            ValueError: If required parameters for the Look are missing.
        """

        self._validate_inputs(title, x_label, y_label, footnote, subtitle, look)

        self.fig, self.ax = plt.subplots()

        self.title = title
        self.subtitle = subtitle
        self.x_label = x_label
        self.y_label = y_label
        self.footnote = footnote
        self._look = look

        self.theme = THEMES_BY_LOOK[look]
        self.color_palette = list(self.theme.palette)
        self.background_color = self.theme.axis_grey
        self.black_color = self.theme.title_color

        self._configure_layout()
        self.series = []
        self._mark_artists = []
        self._title_artist = None
        self._subtitle_artist = None
        self._footnote_artist = None
        self._x_lim = None
        self._y_lim = None
        self._x_format = None
        self._y_format = None
        self._clip_on = False
        self._end_label_fmt = None
        self._mark_at = None
        self._category_order = None
        self._value_label_fmt = None

    @property
    def look(self):
        return self._look

    def _validate_inputs(self, title, x_label, y_label, footnote, subtitle, look):
        """Ensure required elements for the Look are provided."""
        if look not in ("explain", "explore"):
            raise ValueError("look must be 'explain' or 'explore'")
        if look == "explore":
            return
        if not title:
            raise ValueError("title is required")
        if not subtitle:
            raise ValueError("subtitle is required")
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

    def show(self):
        """Draw the Chart, display it, and return (Figure, Axes)."""
        self._render()
        plt.show()
        return self.fig, self.ax

    def save(self, path, **kwargs):
        """Draw the Chart, write it to path, and return (Figure, Axes)."""
        self._render()
        self.fig.savefig(path, **kwargs)
        return self.fig, self.ax

    def limit(self, x=None, y=None):
        """Set axis limits as (min, max) pairs. Applied when the Chart is drawn."""
        if x is not None:
            self._x_lim = tuple(x)
        if y is not None:
            self._y_lim = tuple(y)
        return self

    def format_numbers(self, x=None, y=None):
        """Format tick labels, e.g. '{:,.0f}'. Applied when the Chart is drawn."""
        if x is not None:
            self._x_format = x
        if y is not None:
            self._y_format = y
        return self

    def order_categories(self, categories):
        """Draw categories in this order. Applied when the Chart is drawn."""
        self._category_order = list(categories)
        return self

    def _render(self):
        """Draw Series (if any), then the Frame. Called by show and save."""
        self._clear_marks()
        self._draw_marks()
        self._apply_finish()
        return self.build()

    def _draw_marks(self):
        """Draw Series onto the Axes. Frame-only Charts have nothing to draw."""

    def _apply_finish(self):
        if self._x_lim is not None:
            self.ax.set_xlim(*self._x_lim)
        if self._y_lim is not None:
            self.ax.set_ylim(*self._y_lim)
        if self._x_format is not None:
            self.ax.xaxis.set_major_formatter(self._tick_formatter(self._x_format))
        if self._y_format is not None:
            self.ax.yaxis.set_major_formatter(self._tick_formatter(self._y_format))

    @staticmethod
    def _tick_formatter(fmt):
        if "{x" in fmt:
            return StrMethodFormatter(fmt)

        def _format(value, _pos):
            if fmt.startswith("{"):
                return fmt.format(value)
            return format(value, fmt)

        return FuncFormatter(_format)

    def _clear_marks(self):
        legend = self.ax.get_legend()
        if legend is not None:
            legend.remove()
        for artist in self._mark_artists:
            artist.remove()
        self._mark_artists = []

    def _remove_chrome(self):
        for attr in ("_title_artist", "_subtitle_artist", "_footnote_artist"):
            artist = getattr(self, attr)
            if artist is not None:
                artist.remove()
                setattr(self, attr, None)

    def build(self):
        """
        Assemble the Frame with no data.

        Safe to call more than once: title, subtitle, and footnote are replaced
        rather than appended.

        Returns:
            tuple: (Figure, Axes)
        """
        self._remove_chrome()

        # Remove unnecessary spines for better readability
        self._clean_spines()

        # Add axis labels with proper styling
        self._add_axis_labels()

        # Style tick labels
        self.ax.tick_params(
            axis="both",
            colors=self.background_color,
            labelsize=self.theme.font_sizes["tick_label"],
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
        self.ax.spines["top"].set_visible(self.theme.spine_top)
        self.ax.spines["right"].set_visible(self.theme.spine_right)
        self.ax.spines["left"].set_visible(self.theme.spine_left)
        self.ax.spines["bottom"].set_visible(self.theme.spine_bottom)
        self.ax.spines["left"].set_color(self.theme.axis_grey)
        self.ax.spines["bottom"].set_color(self.theme.axis_grey)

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
                fontsize=self.theme.font_sizes["axis_label"],
                color=self.theme.axis_grey,
            )
            self.ax.xaxis.label.set_color(self.theme.axis_grey)

        if self.y_label and str(self.y_label).strip():
            self.ax.set_ylabel(
                self.y_label.upper(),
                rotation=90,
                ha="left",
                va="top",
                fontsize=self.theme.font_sizes["axis_label"],
                color=self.theme.axis_grey,
            )
            self.ax.yaxis.label.set_color(self.theme.axis_grey)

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
        if not self.title:
            return

        ylabel_bbox = self._get_ylabel_bbox()

        # Position based on whether subtitle exists
        y_pos = 0.91 if self.subtitle else 0.94

        self._title_artist = self.fig.text(
            ylabel_bbox["x0"],
            y_pos,
            self.title,
            fontsize=self.theme.font_sizes["title"],
            color=self.theme.title_color,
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
        self._subtitle_artist = self.fig.text(
            ylabel_bbox["x0"],
            0.86,
            self.subtitle,
            fontsize=self.theme.font_sizes["subtitle"],
            ha="left",
            color=self.theme.subtitle_color,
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

        self._footnote_artist = self.fig.text(
            x_fig,
            0.00,
            self.footnote,
            fontsize=self.theme.font_sizes["footnote"],
            ha="left",
            color=self.theme.footnote_color,
        )

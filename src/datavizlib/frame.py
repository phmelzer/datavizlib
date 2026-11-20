"""
Frame - chrome for a chart: title, subtitle, footnote, axis labels, and spines.

A minimal, opinionated layer on top of matplotlib that helps create
charts that are easy to read and quick to understand.

It enforces a consistent layout and visual structure, focusing on alignment, hierarchy,
and clarity. Usable standalone, with no data or series lifecycle attached.
"""

import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.transforms import Bbox

from datavizlib.stylist import Stylist
from datavizlib.theme import THEMES_BY_LOOK


class Frame:
    """Assembles the chrome-only Frame of a chart: title, subtitle, footnote, axis labels, spines."""

    def __init__(
        self,
        title: str | None = None,
        x_label: str | None = None,
        y_label: str | None = None,
        footnote: str | None = None,
        subtitle: str | None = None,
        *,
        look: str = "explain",
        stylist: Stylist | None = None,
    ) -> None:
        """
        Initialize the Frame with its chrome elements.

        Args:
            title (str, optional): Chart title. Required for the "explain" Look.
            subtitle (str, optional): Chart subtitle. Required for the "explain"
                Look; optional in the "explore" Look.
            x_label (str, optional): Label for the x axis. Optional.
            y_label (str, optional): Label for the y axis. Optional.
            footnote (str, optional): Footnote, e.g. data source. Required for
                the "explain" Look.
            look (str): The Look to build the chart with: "explain" (default) or
                "explore".
            stylist (Stylist, optional): Shared Stylist to apply. Defaults to
                a new Stylist built from the Theme for `look`.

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
        self.stylist = stylist if stylist is not None else Stylist(THEMES_BY_LOOK[look])

        self._configure_layout()
        self._title_artist = None
        self._subtitle_artist = None
        self._footnote_artist = None

    @property
    def look(self) -> str:
        """Return the Look ("explain" or "explore") the Frame was built with."""
        return self._look

    def _validate_inputs(
        self,
        title: str | None,
        x_label: str | None,
        y_label: str | None,
        footnote: str | None,
        subtitle: str | None,
        look: str,
    ) -> None:
        """
        Ensure required elements for the Look are provided.

        Args:
            title (str, optional): Chart title.
            x_label (str, optional): Label for the x axis.
            y_label (str, optional): Label for the y axis.
            footnote (str, optional): Footnote, e.g. data source.
            subtitle (str, optional): Chart subtitle.
            look (str): The Look to build the chart with: "explain" (default) or
                "explore".

        Raises:
            ValueError: If required parameters for the Look are missing.
        """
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

    def _configure_layout(self) -> None:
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

    def build(self) -> tuple[Figure, Axes]:
        """
        Assemble the Frame with no data.

        Safe to call more than once: title, subtitle, and footnote are replaced
        rather than appended.

        Returns:
            tuple: (Figure, Axes)
        """
        self._remove_chrome()
        self.stylist.style_backgrounds(self.fig, self.ax)

        # Remove unnecessary spines for better readability
        self.stylist.style_spines(self.ax)

        # Add axis labels with proper styling
        self._add_axis_labels()

        # Style tick labels
        self.stylist.style_ticks(self.ax)
        self.stylist.style_legend(self.ax)

        # Force layout calculation
        self.fig.draw_without_rendering()

        # Align labels to axis boundaries only for labels that were drawn
        if self.y_label and str(self.y_label).strip():
            self._align_y_label_to_tick()
        if self.x_label and str(self.x_label).strip():
            self._align_x_label_to_tick()

        # Re-draw after label movement
        self.fig.draw_without_rendering()

        # Add title elements
        self._add_title()
        self._add_subtitle()
        self._add_footnote()

        return self.fig, self.ax

    def _remove_chrome(self) -> None:
        """Remove the title, subtitle, and footnote artists before rebuilding."""
        for attr in ("_title_artist", "_subtitle_artist", "_footnote_artist"):
            artist = getattr(self, attr)
            if artist is not None:
                artist.remove()
                setattr(self, attr, None)

    def _add_axis_labels(self) -> None:
        """
        Add axis labels.

        Labels are styled and positioned to be easy to locate and read quickly.
        """
        style = self.stylist.axis_label_style()

        # Only draw axis labels when non-empty to avoid reserving layout space
        if self.x_label and str(self.x_label).strip():
            self.ax.set_xlabel(
                self.x_label.upper(),
                rotation=0,
                ha="left",
                va="top",
                **style,
            )
            self.ax.xaxis.label.set_color(style["color"])

        if self.y_label and str(self.y_label).strip():
            self.ax.set_ylabel(
                self.y_label.upper(),
                rotation=90,
                ha="left",
                va="top",
                **style,
            )
            self.ax.yaxis.label.set_color(style["color"])

    def _align_y_label_to_tick(self) -> None:
        """
        Align y-label top with the top of the y-axis.

        The label's top edge aligns with where the axis line ends,
        improving scanability and reducing unnecessary eye movement.
        """
        renderer = self.fig._get_renderer()
        x = self._y_label_x(renderer)

        # Place at a known reference point to measure offset
        ref_y = 0.5
        self.ax.yaxis.set_label_coords(x, ref_y)
        self.fig.draw_without_rendering()

        # Measure where the top of the label ended up in axes coords
        bbox = self.ax.yaxis.label.get_window_extent(renderer=renderer)
        bbox_axes = bbox.transformed(self.ax.transAxes.inverted())

        # Shift so the label's top (y1) aligns with axis top (1.0)
        shift = 1.0 - bbox_axes.y1
        self.ax.yaxis.set_label_coords(x, ref_y + shift)

    def _y_label_x(self, renderer) -> float:
        """
        Return the y-label's x position in axes coordinates.

        Defaults to -0.10, and moves further left when the widest y tick
        label would otherwise overlap the y-label, keeping the axis labelpad
        between them.
        """
        tick_extents = [
            t.get_window_extent(renderer=renderer)
            for t in self.ax.get_yticklabels()
            if t.get_text()
        ]
        if not tick_extents:
            return -0.10
        label_width = self.ax.yaxis.label.get_window_extent(renderer=renderer).width
        pad = self.ax.yaxis.labelpad * self.fig.dpi / 72
        left = min(b.x0 for b in tick_extents) - pad - label_width
        x, _ = self.ax.transAxes.inverted().transform((left, 0))
        return min(-0.10, x)

    def _align_x_label_to_tick(self) -> None:
        """
        Align x-label left with the start of the x-axis.

        The label's left edge aligns with where the axis line begins,
        supporting natural left-to-right reading flow.
        """
        renderer = self.fig._get_renderer()

        # Place at a known reference point to measure offset
        ref_x = 0.5
        self.ax.xaxis.set_label_coords(ref_x, -0.10)
        self.fig.draw_without_rendering()

        # Measure where the left of the label ended up in axes coords
        bbox = self.ax.xaxis.label.get_window_extent(renderer=renderer)
        bbox_axes = bbox.transformed(self.ax.transAxes.inverted())

        # Shift so the label's left (x0) aligns with axis start (0.0)
        shift = 0.0 - bbox_axes.x0
        self.ax.xaxis.set_label_coords(ref_x + shift, -0.10)

    def _get_ylabel_bbox(self) -> dict[str, float]:
        """
        Get the bounding box (figure coordinates) of the leftmost y-axis content.

        When a y-label is present, this is the y-label itself. When it is
        omitted (empty), there is no y-axis title to align to, so fall back to
        the y tick labels (e.g. category names on a horizontal bar chart). This
        lets titles/subtitles left-align to the leftmost visible axis content
        regardless of whether a y-label was provided.

        Returns:
            dict: Bounding box with keys "x0", "x1", "y0", "y1", "width", and
                "height" in figure coordinates.
        """
        renderer = self.fig._get_renderer()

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

    def _add_title(self) -> None:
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
            ha="left",
            **self.stylist.title_style(),
        )

    def _add_subtitle(self) -> None:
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
            ha="left",
            **self.stylist.subtitle_style(),
        )

    def _add_footnote(self) -> None:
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
            ha="left",
            **self.stylist.footnote_style(),
        )

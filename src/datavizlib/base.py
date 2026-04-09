import matplotlib.pyplot as plt


class BaseChart:
    def __init__(self, title, x_label, y_label, subtitle=None, footnote=None):
        if not title:
            raise ValueError("title is required")
        if not x_label or not y_label:
            raise ValueError("x_label and y_label are required")

        self.fig, self.ax = plt.subplots()

        # -------------------------
        # Layout system
        # -------------------------
        self.layout = {
            "left": 0.0,
            "right": 1.0,
            "top": 0.88,
            "bottom": 0.12,
            "title_offset": 0.04,
        }

        self.ALDI_COLOUR_PALETTE = [
            "#00005F",
            "#FF7800",
            "#FFC800",
            "#55C3F0",
            "#D70000",
            "#439538",
        ]

        self.background_color = "#808080"

        self.fig.subplots_adjust(
            left=self.layout["left"],
            right=self.layout["right"],
            top=self.layout["top"],
            bottom=self.layout["bottom"],
        )

        # Meta
        self.title = title
        self.subtitle = subtitle
        self.x_label = x_label
        self.y_label = y_label
        self.footnote = footnote

    def build(self):
        """
        Builds the base chart with labels and title.
        """

        self.adjust_spines()

        # 1. Base elements
        self._add_x_axis()
        self._add_y_axis()

        self.ax.tick_params(
            axis="both", colors=self.background_color, labelsize=9  # or "#666666"
        )

        # 2. Force layout calculation
        self.fig.canvas.draw()

        # 3. Align y-label FIRST
        self._align_ylabel_to_top_tick()
        self._align_xlabel_to_first_tick()

        # 4. Re-draw after movement (CRITICAL)
        self.fig.canvas.draw()

        # 5. Measure AFTER final position
        self.ylabel_bbox = self._get_ylabel_bbox()

        # 6. Add title
        self._add_title()

        return self.fig, self.ax

    def _add_x_axis(self):
        self.ax.set_xlabel(
            self.x_label.upper(),
            rotation=0,
            ha="left",
            va="top",
            fontsize=10,
            color=self.background_color,
        )

        self.ax.xaxis.label.set_color(self.background_color)

    def _add_y_axis(self):
        self.ax.set_ylabel(
            self.y_label.upper(),
            rotation=90,
            ha="left",
            va="top",
            fontsize=10,
            color=self.background_color,
        )

        self.ax.yaxis.label.set_color(self.background_color)

    def _get_ylabel_bbox(self):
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

    def _align_ylabel_to_top_tick(self):
        renderer = self.fig.canvas.get_renderer()

        top_tick = max(self.ax.get_yticks())

        _, y_display = self.ax.transData.transform((0, top_tick))
        _, y_axes = self.ax.transAxes.inverted().transform((0, y_display))

        bbox = self.ax.yaxis.label.get_window_extent(renderer=renderer)
        bbox_axes = bbox.transformed(self.ax.transAxes.inverted())

        self.ax.yaxis.set_label_coords(-0.08, y_axes - bbox_axes.height)

    def _align_xlabel_to_first_tick(self):
        """
        Aligns the left edge of the x-axis label with the first x-axis tick.
        """

        renderer = self.fig.canvas.get_renderer()

        # 1. ersten Tick holen
        xticks = self.ax.get_xticks()
        first_tick = min(xticks)

        # 2. Tick → Axes Koordinaten
        x_display, _ = self.ax.transData.transform((first_tick, 0))
        x_axes, _ = self.ax.transAxes.inverted().transform((x_display, 0))

        # 3. Label-BBox holen
        bbox = self.ax.xaxis.label.get_window_extent(renderer=renderer)
        bbox_axes = bbox.transformed(self.ax.transAxes.inverted())

        # 4. Position setzen (LEFT edge aligned)
        self.ax.xaxis.set_label_coords(x_axes, -0.08)  # später in layout packen

    def _add_title(self):
        pos = self.ax.get_position()

        self.fig.text(
            self.ylabel_bbox["x0"],
            pos.y1 + self.layout["title_offset"],
            self.title,
            fontsize=14,
            ha="left",
        )

    def adjust_spines(self):
        self.ax.spines["top"].set_visible(False)
        self.ax.spines["right"].set_visible(False)

        self.ax.spines["left"].set_color(self.background_color)
        self.ax.spines["bottom"].set_color(self.background_color)

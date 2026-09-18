"""Stylist - applies a Theme's colors, fonts, and formats to matplotlib artists."""

from matplotlib.ticker import FuncFormatter, StrMethodFormatter


class Stylist:
    """Turns a Theme's raw settings into ready-to-use styling for a Frame or Chart."""

    def __init__(self, theme):
        self.theme = theme
        self.color_palette = list(theme.palette)

    def next_color(self, index=0):
        """Return a color from the palette."""
        return self.color_palette[index % len(self.color_palette)]

    def style_spines(self, ax):
        """Set spine visibility and color per the Theme."""
        theme = self.theme
        ax.spines["top"].set_visible(theme.spine_top)
        ax.spines["right"].set_visible(theme.spine_right)
        ax.spines["left"].set_visible(theme.spine_left)
        ax.spines["bottom"].set_visible(theme.spine_bottom)
        ax.spines["left"].set_color(theme.axis_grey)
        ax.spines["bottom"].set_color(theme.axis_grey)

    def style_ticks(self, ax):
        """Set tick label color and size per the Theme."""
        ax.tick_params(
            axis="both",
            colors=self.theme.axis_grey,
            labelsize=self.theme.font_sizes["tick_label"],
        )

    def axis_label_style(self):
        return {"fontsize": self.theme.font_sizes["axis_label"], "color": self.theme.axis_grey}

    def title_style(self):
        return {"fontsize": self.theme.font_sizes["title"], "color": self.theme.title_color}

    def subtitle_style(self):
        return {"fontsize": self.theme.font_sizes["subtitle"], "color": self.theme.subtitle_color}

    def footnote_style(self):
        return {"fontsize": self.theme.font_sizes["footnote"], "color": self.theme.footnote_color}

    @staticmethod
    def tick_formatter(fmt):
        if "{x" in fmt:
            return StrMethodFormatter(fmt)

        def _format(value, _pos):
            if fmt.startswith("{"):
                return fmt.format(value)
            return format(value, fmt)

        return FuncFormatter(_format)

    def apply_number_format(self, ax, x=None, y=None):
        """Apply tick label formats, e.g. '{:,.0f}', to an Axes."""
        if x is not None:
            ax.xaxis.set_major_formatter(self.tick_formatter(x))
        if y is not None:
            ax.yaxis.set_major_formatter(self.tick_formatter(y))

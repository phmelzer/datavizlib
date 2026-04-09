import matplotlib.pyplot as plt


class BaseChart:
    def __init__(self, title, x_label, y_label, footnote=None):
        # Validation direkt hier
        if not title:
            raise ValueError("title is required")
        if not x_label or not y_label:
            raise ValueError("x_label and y_label are required")

        self.fig, self.ax = plt.subplots()

        # Meta
        self.title = title
        self.x_label = x_label
        self.y_label = y_label
        self.footnote = footnote

    def _add_title(self):
        pos = self.ax.get_position()

        self.fig.text(
            pos.x0,
            pos.y1 + 0.02,
            self.title,
            fontsize=14,
            ha="left",
        )

    def _add_x_axis_label(self):
        self.ax.set_xlabel(self.x_label)

    def _add_y_axis_label(self):
        self.ax.set_ylabel(self.y_label)

    # -------------------------
    # Render
    # -------------------------
    def render(self):
        self.fig.canvas.draw()
        self._add_title()
        return self.fig, self.ax

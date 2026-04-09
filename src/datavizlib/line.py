from datavizlib.base import BaseChart


class LineChart(BaseChart):

    def __init__(self, title, x_label, y_label, footnote=None):
        super().__init__(title, x_label, y_label, footnote)

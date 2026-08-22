import marimo

__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    from pathlib import Path

    import pandas as pd
    from matplotlib.ticker import FuncFormatter

    DATA = Path("/Users/tejaskale/Code/agent-review/cursor/data")
    FOOT = (
        "Source: Knaflic, Storytelling With Data: Let’s Practice! "
        "(Wiley, 2019). Learning use only."
    )
    GREEN = "#439538"
    return DATA, FOOT, FuncFormatter, GREEN, mo, pd


@app.cell
def _(DATA, pd):
    df = pd.read_csv(DATA / "exercise-2.2.csv")
    df
    return (df,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        # Exercise 2.2 — `BarChart` / `LineChart`

        Library first, then matplotlib on the same `(fig, ax)`. One chart per
        sub-question. Hatches are commented in the plotting cell.
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        ## 2.2c — bars

        `BarChart.add_data` + `render(width=…, show_legend=False)`.

        **Scale.** No `y_limits` or tick format. `set_ylim(0, …)` and
        `FuncFormatter` are the hatch. Proposal:
        `render(..., y_limits=(0, None), value_format=",")`.

        **Layout.** `_align_y_label_to_tick` uses `x=-0.10`, so “MEALS SERVED”
        hits `300,000` ticks. `subplots_adjust(left=0, right=1)` puts ticks and
        the title off the figure. Footnote at `y=0.00`, `va="baseline"`, clips
        descenders. Proposal: offset from the tick bbox; non-zero left/right;
        footnote `va="bottom"` above `y=0`.
        """
    )
    return


@app.cell
def _(FOOT, FuncFormatter, GREEN, df):
    def _fig_22c():
        from datavizlib import BarChart, LineChart  # noqa: F401

        chart = BarChart(
            title="Meals served over time",
            subtitle="# of meals served",
            x_label="Campaign year",
            y_label="Meals served",
            footnote=FOOT,
        )
        chart.add_data(df, x="Campaign Year", y="Meals Served", color=GREEN)
        fig, ax = chart.render(width=0.7, show_legend=False)
        # scale: no y_limits
        ax.set_ylim(0, 300_000)
        # scale: no value_format
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _p: f"{int(x):,}"))
        # layout: y-label x=-0.10 vs wide ticks; left=0/right=1; footnote y=0
        return fig

    _fig_22c()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        ## 2.2d — line

        **End labels.** No `label_position="end"`. Hatch: `annotate`. Proposal:
        `LineChart.add_data(..., label_position="end")` (colour-matched).

        **Endpoint markers.** `marker="o"` marks every year. Hatch: `scatter` on
        start/end. Proposal: `marker="end"` or `mark_index=[0, -1]`.

        **Hide y-axis.** Labels replace the scale; no `show_yaxis=False`. Hatch:
        `yaxis.set_visible(False)`.
        """
    )
    return


@app.cell
def _(FOOT, GREEN, df):
    def _fig_22d():
        from datavizlib import BarChart, LineChart  # noqa: F401

        chart = LineChart(
            title="Meals served over time",
            subtitle="# of meals served",
            x_label="Campaign year",
            y_label="",
            footnote=FOOT,
        )
        chart.add_data(
            df,
            x="Campaign Year",
            y="Meals Served",
            color=GREEN,
            linewidth=2.5,
            marker=None,
        )
        fig, ax = chart.render()
        start, end = df.iloc[0], df.iloc[-1]
        # endpoint markers: marker= would mark every vertex
        ax.scatter(
            [start["Campaign Year"], end["Campaign Year"]],
            [start["Meals Served"], end["Meals Served"]],
            color=GREEN,
            s=40,
            zorder=3,
        )
        # end labels: no label_position="end"
        ax.annotate(
            f"{int(start['Meals Served']):,}",
            (start["Campaign Year"], start["Meals Served"]),
            textcoords="offset points",
            xytext=(8, 8),
            color=GREEN,
            fontsize=9,
            fontweight="bold",
        )
        ax.annotate(
            f"{int(end['Meals Served']):,}",
            (end["Campaign Year"], end["Meals Served"]),
            textcoords="offset points",
            xytext=(8, -12),
            color=GREEN,
            fontsize=9,
            fontweight="bold",
        )
        ax.set_ylim(0, 320_000)
        ax.set_xticks(df["Campaign Year"])
        # hide y-axis: no show_yaxis=False
        ax.yaxis.set_visible(False)
        ax.spines["left"].set_visible(False)
        return fig

    _fig_22d()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        ---

        Knaflic, *Storytelling With Data: Let’s Practice!*, Wiley, 2019.
        """
    )
    return


if __name__ == "__main__":
    app.run()

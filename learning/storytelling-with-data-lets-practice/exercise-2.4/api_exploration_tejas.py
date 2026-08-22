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
    NAVY = "#00005F"
    LIGHT_BLUE = "#55C3F0"
    GREY = "#808080"
    return DATA, FOOT, FuncFormatter, GREY, LIGHT_BLUE, NAVY, mo, pd


@app.cell
def _(DATA, pd):
    _raw = pd.read_csv(DATA / "exercise-2.4.csv")
    df = _raw[_raw["DATE"].str.startswith("2019-")].copy()
    df["unmet"] = df["DEMAND"] - df["CAPACITY"]
    _months = pd.to_datetime(df["DATE"] + "-01")
    df["month"] = [
        d.strftime("%b %Y") if i == 0 else d.strftime("%b")
        for i, d in enumerate(_months)
    ]
    df["t"] = range(len(df))
    df
    return (df,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        # Exercise 2.4 — `BarChart` / `LineChart`

        Apr–Dec 2019. Skip overlapping bars (2.4c). Library first; matplotlib on
        the same `(fig, ax)`. One chart per sub-question.
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        ## 2.4a — grouped bars (outline demand, filled capacity)

        **Fill / edge.** `add_data` has `color`/`alpha` only. `color="none"` is
        invisible. Hatch: mutate `ax.containers`. Proposal:
        `BarChart.add_data(..., fill=, edgecolor=, linewidth=)`.

        **Layout.** `_align_y_label_to_tick` uses `x=-0.10` vs `60,000` ticks.
        `left=0, right=1` clips left chrome. Footnote `y=0.00` clips descenders.
        Proposal: tick-bbox offset; non-zero margins; footnote `va="bottom"`
        above `y=0`.
        """
    )
    return


@app.cell
def _(FOOT, FuncFormatter, NAVY, df):
    def _fig_24a():
        from datavizlib import BarChart, LineChart  # noqa: F401

        chart = BarChart(
            title="Demand vs capacity over time",
            subtitle="Demand (outline) | Capacity (fill)",
            x_label="",
            y_label="Number of project hours",
            footnote=FOOT,
        )
        chart.add_data(df, x="month", y="DEMAND", label="Demand", color=NAVY)
        chart.add_data(df, x="month", y="CAPACITY", label="Capacity", color=NAVY)
        fig, ax = chart.render(show_legend=False, width=0.8, inner_gap=0.08)
        # fill/edge: no fill= / edgecolor=; color="none" is invisible
        for patch in ax.containers[0]:
            patch.set_facecolor("white")
            patch.set_edgecolor(NAVY)
            patch.set_linewidth(1.4)
        ax.set_ylim(0, 60_000)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _p: f"{int(x):,}"))
        # layout: y-label x=-0.10; left=0/right=1; footnote y=0
        return fig

    _fig_24a()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        ## 2.4b — lines

        `linewidth=` is in the API (demand thin, capacity thick).

        **Legend.** `LineChart.render()` has no `show_legend=`. Any `label=`
        draws a legend. Hatch: omit `label=`. Proposal:
        `LineChart.render(show_legend=False)`. End labels are not legend entries.

        **End labels.** No `label_position="end"`. Hatch: `annotate` + `set_xlim`
        for room. Proposal: `LineChart.add_data(..., label_position="end")`
        (colour-matched, reserved right margin).
        """
    )
    return


@app.cell
def _(FOOT, FuncFormatter, LIGHT_BLUE, NAVY, df):
    def _fig_24b():
        from datavizlib import BarChart, LineChart  # noqa: F401

        chart = LineChart(
            title="Demand vs capacity over time",
            x_label="",
            y_label="Number of project hours",
            footnote=FOOT,
        )
        # legend: omit label= so render() does not auto-legend
        chart.add_data(df, x="t", y="DEMAND", color=LIGHT_BLUE, linewidth=1.6)
        chart.add_data(df, x="t", y="CAPACITY", color=NAVY, linewidth=2.6)
        fig, ax = chart.render()
        ax.set_xticks(df["t"])
        ax.set_xticklabels(df["month"])
        last = df.iloc[-1]
        # end labels: no label_position="end"
        ax.annotate(
            f"{int(round(last['DEMAND'] / 1000))}K Demand",
            (last["t"], last["DEMAND"]),
            textcoords="offset points",
            xytext=(8, 0),
            color=LIGHT_BLUE,
            fontsize=9,
            va="center",
        )
        ax.annotate(
            f"{int(round(last['CAPACITY'] / 1000))}K Capacity",
            (last["t"], last["CAPACITY"]),
            textcoords="offset points",
            xytext=(8, 0),
            color=NAVY,
            fontsize=9,
            va="center",
        )
        ax.set_ylim(0, 60_000)
        # end labels: no reserved right margin
        ax.set_xlim(-0.2, len(df) - 0.4)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _p: f"{int(x):,}"))
        return fig

    _fig_24b()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        ## 2.4d — stacked bars

        `render(stacked=True)`, capacity then unmet (`DEMAND - CAPACITY`),
        `show_legend=False`.

        **Scale.** No `y_limits` or tick format. Hatch: `set_ylim` +
        `FuncFormatter`. Proposal:
        `render(..., y_limits=(0, None), value_format=",")`.
        """
    )
    return


@app.cell
def _(FOOT, FuncFormatter, GREY, NAVY, df):
    def _fig_24d():
        from datavizlib import BarChart, LineChart  # noqa: F401

        chart = BarChart(
            title="Demand vs capacity over time",
            subtitle="Capacity (baseline) | Unmet demand (stack)",
            x_label="",
            y_label="Number of project hours",
            footnote=FOOT,
        )
        chart.add_data(df, x="month", y="CAPACITY", label="Capacity", color=GREY)
        chart.add_data(df, x="month", y="unmet", label="Unmet demand", color=NAVY)
        fig, ax = chart.render(stacked=True, show_legend=False, width=0.7)
        # scale: no y_limits
        ax.set_ylim(0, 60_000)
        # scale: no value_format
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _p: f"{int(x):,}"))
        return fig

    _fig_24d()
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

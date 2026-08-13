#!/usr/bin/env python3
"""Figures for the corpus strand.

fig_corpus_series.pdf  monthly feminine share of position nouns, 2019-04 to 2026-07, with the
                       invasion and the Order marked, a 3-month rolling mean, and the fitted
                       pre-Order trend extrapolated past the Order.  The point of the figure is
                       that the series does not depart from its own trajectory at April 2024.

fig_pair_change.pdf    per-pair feminine rate before and after the Order, which shows where the
                       movement actually is (established civilian-facing roles) and where it is
                       not (command vocabulary).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "source"
ORDER = pd.Period("2024-04", freq="M")
INVASION = pd.Period("2022-02", freq="M")

plt.rcParams.update({
    "font.size": 9, "font.family": "serif", "axes.spines.top": False,
    "axes.spines.right": False, "figure.dpi": 200,
})


def load():
    d = pd.read_csv(HERE / "data" / "counts_by_month.csv")
    d["period"] = pd.PeriodIndex(d["month"].astype(str), freq="M")
    w = (d.pivot_table(index=["period", "pair", "category"], columns="form",
                       values="n", aggfunc="sum").fillna(0).reset_index())
    for c in ("fem", "masc"):
        if c not in w:
            w[c] = 0.0
    w["total"] = w["fem"] + w["masc"]
    return w[(w["total"] > 0) & (w["period"] < pd.Period("2026-08", freq="M"))]


def standardised(p):
    """Direct standardisation: monthly rate under a fixed occupational mix.

    The crude monthly share moves when the corpus changes subject matter -- a month heavy on
    medical coverage looks more feminised than one heavy on artillery, whatever anyone's word
    choice.  Weighting each pair by its share of tokens over the whole corpus, rather than by
    its share within the month, removes that.
    """
    wt = p.groupby("pair")["total"].sum()
    wt = wt / wt.sum()
    r = p.copy()
    r["rate"] = r["fem"] / r["total"]
    piv = r.pivot_table(index="period", columns="pair", values="rate")
    cov = r.pivot_table(index="period", columns="pair", values="total").notna()
    piv = piv.where(cov)
    wm = pd.Series(wt, index=piv.columns).fillna(0.0)
    num = (piv * wm).sum(axis=1, skipna=True)
    den = piv.notna().mul(wm, axis=1).sum(axis=1)
    return 100 * num / den.replace(0, np.nan)


def fig_series(w):
    pos = w[w["category"] == "position"].copy()
    keep = pos.groupby("pair")["total"].sum()
    pos = pos[pos["pair"].isin(keep[keep >= 200].index)]

    m = pos.groupby("period")[["fem", "masc"]].sum().reset_index()
    m["total"] = m["fem"] + m["masc"]
    m = m[m["total"] >= 50].copy()
    m["share"] = 100 * m["fem"] / m["total"]
    m["std"] = m["period"].map(standardised(pos)).values
    m["x"] = m["period"].map(lambda p: p.year + (p.month - 1) / 12)
    m["roll"] = m["share"].rolling(3, center=True, min_periods=1).mean()
    m["roll_std"] = m["std"].rolling(3, center=True, min_periods=1).mean()

    fig, ax = plt.subplots(figsize=(6.6, 3.1))
    xi = INVASION.year + (INVASION.month - 1) / 12
    xo = ORDER.year + (ORDER.month - 1) / 12
    ax.axvspan(xi, xo, color="0.94", zorder=0)
    for x, lab in ((xi, "full-scale invasion\nFeb 2022"),
                   (xo, "Order №236\nApr 2024")):
        ax.axvline(x, color="0.35", lw=0.9, ls="--", zorder=1)
        ax.text(x + 0.05, 8.4, lab, fontsize=7.4, color="0.25", va="top")

    ax.plot(m["x"], m["share"], color="0.72", lw=0.6, marker="o", ms=1.8,
            zorder=2, label="monthly, crude")
    ax.plot(m["x"], m["roll"], color="0.45", lw=1.2, zorder=3,
            label="3-month mean, crude")
    ax.plot(m["x"], m["roll_std"], color="#1f4e79", lw=1.9, zorder=4,
            label="3-month mean, fixed occupational mix")

    # trend fitted on the standardised war-period months, extrapolated past the Order
    tr = m[(m["period"] >= INVASION) & (m["period"] < ORDER)].dropna(subset=["std"])
    b = np.polyfit(tr["x"], np.log(tr["std"]), 1, w=np.sqrt(tr["total"]))
    xs = np.linspace(tr["x"].min(), m["x"].max(), 100)
    ax.plot(xs, np.exp(np.polyval(b, xs)), color="#b03030", lw=1.3, ls=(0, (5, 2)),
            zorder=5, label="pre-Order trend, extrapolated")

    ax.set_ylabel("feminine share of position nouns (\\%)")
    ax.set_ylim(0, 9)
    ax.set_xlim(m["x"].min() - 0.1, m["x"].max() + 0.1)
    ax.set_xticks(range(2019, 2027))
    ax.legend(frameon=False, fontsize=7.4, loc="upper left", ncol=1)
    fig.tight_layout()
    fig.savefig(OUT / "fig_corpus_series.pdf")
    print("wrote fig_corpus_series.pdf")


def fig_pairs():
    j = pd.read_csv(HERE / "data" / "pair_change.csv", index_col=0)
    j = j.sort_values("pre_%")
    fig, ax = plt.subplots(figsize=(6.6, 4.6))
    y = np.arange(len(j))
    for i, (nm, r) in enumerate(j.iterrows()):
        up = r["delta"] >= 0
        ax.plot([r["pre_%"], r["post_%"]], [i, i],
                color="#1f4e79" if up else "#b03030", lw=1.1, zorder=2)
        ax.plot(r["pre_%"], i, "o", ms=3.0, color="0.55", zorder=3)
        ax.plot(r["post_%"], i, "o", ms=3.6,
                color="#1f4e79" if up else "#b03030", zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(j.index, fontsize=7.2)
    ax.set_xlabel("feminine share (\\%): war period before the Order $\\to$ after the Order")
    ax.set_xlim(-0.6, 26)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="0.9", lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(OUT / "fig_pair_change.pdf")
    print("wrote fig_pair_change.pdf")


if __name__ == "__main__":
    w = load()
    fig_series(w)
    fig_pairs()

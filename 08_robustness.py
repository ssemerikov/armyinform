#!/usr/bin/env python3
"""Robustness checks behind Sections 7.3 and 7.4 of the manuscript.

Model 2 in `05_model.py` returns a null at the Order.  A null is only worth reporting if it
survives the obvious ways of manufacturing one, so this script runs the three checks the paper
cites and the command-vocabulary subset it singles out:

  A  Leave-out.     The feminine tokens are concentrated in a few pairs.  Refit Model 2 without
                    the two, and then the five, largest contributors of feminine tokens.

  B  Placebo dates. Refit Model 2 with the break moved to dates at which nothing happened.  If
                    arbitrary dates return estimates like the real one, April 2024 is not
                    distinguishable from a date drawn at random -- which is the claim made in
                    Section 7.3.

  C  Command vocabulary.  The five pairs that name a serving member by function rather than by
                    profession are where the mandate was most needed.  Era shares plus the
                    within-pair Order coefficient for that subset alone.

Every number printed here appears in the manuscript; run it after `05_model.py`.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

HERE = Path(__file__).resolve().parent
ORDER = pd.Period("2024-04", freq="M")
INVASION = pd.Period("2022-02", freq="M")

# named by function rather than by profession: the core military vocabulary
COMMAND = ["командир", "офіцер", "військовослужбовець", "воїн", "боєць"]


def load_positions():
    """Position pairs with >=200 tokens -- the estimation sample of Model 2."""
    d = pd.read_csv(HERE / "data" / "counts_by_month.csv")
    d["period"] = pd.PeriodIndex(d["month"].astype(str), freq="M")
    w = (d.pivot_table(index=["period", "pair", "category"], columns="form",
                       values="n", aggfunc="sum")
           .fillna(0).reset_index())
    for c in ("fem", "masc"):
        if c not in w:
            w[c] = 0.0
    w["total"] = w["fem"] + w["masc"]
    w = w[(w["total"] > 0) & (w["category"] == "position")].copy()
    keep = w.groupby("pair")["total"].sum()
    w = w[w["pair"].isin(keep[keep >= 200].index)].copy()
    w["t"] = (w["period"] - w["period"].min()).map(lambda x: x.n)
    w["post_invasion"] = (w["period"] >= INVASION).astype(int)
    return w


def fit_order(p, brk=ORDER, label=""):
    """Model 2 with the post-Order break placed at `brk`."""
    p = p.copy()
    p["post_order"] = (p["period"] >= brk).astype(int)
    p["t_ord"] = np.maximum(0, p["t"] - (brk - p["period"].min()).n)
    if p["post_order"].nunique() < 2 or p["pair"].nunique() < 2:
        return None
    glm = smf.glm("fem + masc ~ C(pair) + t + post_invasion + post_order + t_ord",
                  data=p, family=sm.families.Binomial()).fit(
                      cov_type="cluster", cov_kwds={"groups": p["pair"]})
    b, pv = glm.params["post_order"], glm.pvalues["post_order"]
    print(f"  {label:38s} post_order {b:+.4f}  OR {np.exp(b):4.2f}  p={pv:.4f}"
          f"   (pairs {p['pair'].nunique()}, tokens {int(p['total'].sum()):,})")
    return b, pv


def banner(s):
    print(f"\n\n{'=' * 78}\n{s}\n{'=' * 78}")


def main():
    p = load_positions()

    banner("A. Leave-out: is the null driven by the pairs supplying most feminine tokens?")
    top = p.groupby("pair")["fem"].sum().sort_values(ascending=False)
    print("  largest contributors of feminine tokens:")
    for name, n in top.head(5).items():
        print(f"    {name:22s} {int(n):5d}  ({n / p['fem'].sum():.0%} of feminine tokens)")
    print()
    fit_order(p, label="all pairs (Model 2 baseline)")
    fit_order(p[~p["pair"].isin(top.index[:2])], label=f"drop {', '.join(top.index[:2])}")
    fit_order(p[~p["pair"].isin(top.index[:5])], label="drop 5 largest contributors")

    banner("B. Placebo break dates")
    print("  a break at a date where nothing happened should look like the real one if the\n"
          "  real one is noise:\n")
    fit_order(p, ORDER, label="April 2024 (the Order)")
    for d in ("2023-04", "2023-10", "2024-10", "2025-04"):
        fit_order(p, pd.Period(d, freq="M"), label=f"placebo {d}")

    banner("C. Command vocabulary: the five pairs naming a serving member by function")
    c = p[p["pair"].isin(COMMAND)].copy()
    missing = set(COMMAND) - set(c["pair"])
    if missing:
        raise SystemExit(f"command pairs absent from the estimation sample: {missing}")
    rows = []
    for lo, hi, lab in [(None, INVASION, "pre-invasion"),
                        (INVASION, ORDER, "war, pre-Order"),
                        (ORDER, None, "post-Order")]:
        x = c
        if lo is not None:
            x = x[x["period"] >= lo]
        if hi is not None:
            x = x[x["period"] < hi]
        f, m = x["fem"].sum(), x["masc"].sum()
        rows.append({"era": lab, "fem": int(f), "masc": int(m),
                     "share_%": round(100 * f / (f + m), 3)})
    print(pd.DataFrame(rows).to_string(index=False))
    print()
    fit_order(c, label="command subset, within pairs")

    banner("D. Pairs with no feminine token after the Order")
    post = p[p["period"] >= ORDER].groupby("pair")[["fem", "masc"]].sum()
    post = post[post["masc"] + post["fem"] >= 100]
    zero = post[post["fem"] == 0]
    whole = p.groupby("pair")[["fem", "masc"]].sum()
    never = sorted(set(zero.index) & set(whole[whole["fem"] == 0].index))
    print(f"  {len(zero)} pairs record no feminine token after the Order "
          f"({int(zero['masc'].sum()):,} masculine tokens between them):")
    for name, r in zero.iterrows():
        tag = "  <- none anywhere in the corpus" if name in never else ""
        print(f"    {name:22s} {int(r['masc']):6,d} masculine, 0 feminine{tag}")
    print(f"\n  of these, {len(never)} record none at any point in seven years: "
          f"{', '.join(never)}")


if __name__ == "__main__":
    main()

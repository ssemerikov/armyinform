#!/usr/bin/env python3
"""Did MoD Order No. 236 (13 April 2024) change feminine-form selection in UAF communication?

The design registered in the plan was a difference-in-differences with military RANKS as a
within-corpus control, since the Order mandates feminine forms for POSITIONS and withholds
them from ranks.  That design does not survive contact with the data, and Model 0 below
documents why: the rank series carries 225 feminine tokens in total, 83% of them one lemma
(kursantka), whose frequency is governed by whether military academies are in the news rather
than by language policy.  A control series that thin cannot identify anything.

What the corpus does support is reported instead:

  Model 1  Interrupted time series on the position series alone: monthly log-odds of the
           feminine form, linear trend, breaks at the February 2022 invasion and at the Order.
           WLS (not OLS -- statsmodels silently drops `weights` from OLS), Newey-West SEs.

  Model 2  Binomial GLM at the pair x month level with lemma-pair fixed effects, so that the
           estimate is a within-pair change and cannot be produced by shifts in which
           occupations are being written about.  SEs clustered by pair.

  Model 3  The floor test.  Order No. 236 should move forms that were not yet in use and can
           do little where usage is already established.  Regress each pair's change at the
           Order on its pre-Order feminine rate.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

HERE = Path(__file__).resolve().parent
ORDER = pd.Period("2024-04", freq="M")      # Order No. 236, 13 April 2024
INVASION = pd.Period("2022-02", freq="M")   # full-scale invasion


def load():
    d = pd.read_csv(HERE / "data" / "counts_by_month.csv")
    d["period"] = pd.PeriodIndex(d["month"].astype(str), freq="M")
    w = (d.pivot_table(index=["period", "pair", "category"], columns="form",
                       values="n", aggfunc="sum")
           .fillna(0).reset_index())
    for c in ("fem", "masc"):
        if c not in w:
            w[c] = 0.0
    w["total"] = w["fem"] + w["masc"]
    w["post_order"] = (w["period"] >= ORDER).astype(int)
    w["post_invasion"] = (w["period"] >= INVASION).astype(int)
    w["t"] = (w["period"] - w["period"].min()).map(lambda x: x.n)
    return w[w["total"] > 0].copy()


def banner(s):
    print(f"\n\n{'=' * 78}\n{s}\n{'=' * 78}")


def eras(w, cat):
    s = w[w["category"] == cat]
    out = []
    for lo, hi, lab in [(None, INVASION, "pre-invasion"),
                        (INVASION, ORDER, "war, pre-Order"),
                        (ORDER, None, "post-Order")]:
        x = s
        if lo is not None:
            x = x[x["period"] >= lo]
        if hi is not None:
            x = x[x["period"] < hi]
        f, m = x["fem"].sum(), x["masc"].sum()
        out.append({"era": lab, "fem": int(f), "masc": int(m),
                    "share_%": round(100 * f / (f + m), 3)})
    return pd.DataFrame(out)


def main():
    w = load()

    banner("Model 0: why the pre-registered rank control fails")
    r = w[w["category"] == "rank"]
    tot = r["fem"].sum()
    top = r.groupby("pair")["fem"].sum().sort_values(ascending=False)
    print(f"rank feminine tokens, whole corpus: {int(tot)}")
    print(f"  of which {top.index[0]}: {int(top.iloc[0])} ({top.iloc[0] / tot:.0%})")
    print(f"rank feminine tokens inside the war window (2022-02..2024-03): "
          f"{int(r[(r.period >= INVASION) & (r.period < ORDER)]['fem'].sum())}")
    print("\nkursantka by era -- a peacetime news topic, not a policy series:")
    k = w[w["pair"] == "курсант"]
    print(eras(k.assign(category="rank"), "rank").to_string(index=False))
    print("\n=> the rank series is not a usable counterfactual; DiD against it is abandoned.")

    for cat in ("position", "rank"):
        banner(f"Feminine share by era: {cat}s")
        print(eras(w, cat).to_string(index=False))

    # ---------- Model 1: interrupted time series, positions only ----------
    m = (w[w["category"] == "position"]
         .groupby("period")[["fem", "masc"]].sum().reset_index())
    m["total"] = m["fem"] + m["masc"]
    m = m[m["total"] >= 50].copy()
    m["share"] = m["fem"] / m["total"]
    eps = 0.5 / m["total"]
    m["logit"] = np.log((m["share"] + eps) / (1 - m["share"] + eps))
    m["post_order"] = (m["period"] >= ORDER).astype(int)
    m["post_invasion"] = (m["period"] >= INVASION).astype(int)
    m["t"] = (m["period"] - m["period"].min()).map(lambda x: x.n)
    # months since each break, so a break can shift level and slope
    m["t_inv"] = np.maximum(0, m["t"] - (INVASION - m["period"].min()).n)
    m["t_ord"] = np.maximum(0, m["t"] - (ORDER - m["period"].min()).n)

    fit = smf.wls("logit ~ t + post_invasion + t_inv + post_order + t_ord",
                  data=m, weights=m["total"]).fit(cov_type="HAC",
                                                  cov_kwds={"maxlags": 6})
    banner("Model 1: interrupted time series, POSITIONS (WLS, Newey-West 6 lags)")
    print(fit.summary().tables[1])
    for k_ in ("post_order", "t_ord"):
        print(f"  {k_:14s} {fit.params[k_]:+.4f}  p={fit.pvalues[k_]:.4g}")

    # ---------- Model 2: within-pair binomial GLM ----------
    p = w[w["category"] == "position"].copy()
    keep = p.groupby("pair")["total"].sum()
    p = p[p["pair"].isin(keep[keep >= 200].index)].copy()
    p["t_ord"] = np.maximum(0, p["t"] - (ORDER - w["period"].min()).n)
    glm = smf.glm("fem + masc ~ C(pair) + t + post_invasion + post_order + t_ord",
                  data=p, family=sm.families.Binomial()).fit(
                      cov_type="cluster", cov_kwds={"groups": p["pair"]})
    banner("Model 2: binomial GLM, position pairs, pair fixed effects (clustered by pair)")
    for k_ in ("t", "post_invasion", "post_order", "t_ord"):
        b, se, pv = glm.params[k_], glm.bse[k_], glm.pvalues[k_]
        print(f"  {k_:14s} {b:+.4f}  se {se:.4f}  OR {np.exp(b):5.2f}  p={pv:.4g}")
    print(f"\n  n pairs = {p['pair'].nunique()}, n pair-months = {len(p)}, "
          f"tokens = {int(p['total'].sum())}")

    # ---------- Model 3: the floor test ----------
    banner("Model 3: change at the Order vs pre-Order feminine rate (position pairs)")
    pre = (p[(p.period >= INVASION) & (p.period < ORDER)]
           .groupby("pair")[["fem", "masc"]].sum())
    post = p[p.period >= ORDER].groupby("pair")[["fem", "masc"]].sum()
    j = pre.join(post, lsuffix="_pre", rsuffix="_post").dropna()
    j = j[(j.fem_pre + j.masc_pre >= 100) & (j.fem_post + j.masc_post >= 100)]
    j["pre_%"] = 100 * j.fem_pre / (j.fem_pre + j.masc_pre)
    j["post_%"] = 100 * j.fem_post / (j.fem_post + j.masc_post)
    j["delta"] = j["post_%"] - j["pre_%"]
    lo = j[j["pre_%"] < 2.0]
    hi = j[j["pre_%"] >= 2.0]
    print(f"  pairs with pre-Order rate <2%:  n={len(lo):2d}  "
          f"mean delta {lo.delta.mean():+.2f} pp,  median {lo.delta.median():+.2f}")
    print(f"  pairs with pre-Order rate >=2%: n={len(hi):2d}  "
          f"mean delta {hi.delta.mean():+.2f} pp,  median {hi.delta.median():+.2f}")
    print(f"  rose: {(j.delta > 0).sum()}/{len(j)}   fell: {(j.delta < 0).sum()}/{len(j)}")
    stat = sm.stats.Table2x2([[int((lo.delta > 0).sum()), int((lo.delta <= 0).sum())],
                              [int((hi.delta > 0).sum()), int((hi.delta <= 0).sum())]])
    print(f"  odds ratio of rising, low-base vs high-base: {stat.oddsratio:.2f}")
    print("\n  per-pair detail (sorted by pre-Order rate):")
    print(j.sort_values("pre_%")[["pre_%", "post_%", "delta"]].round(2).to_string())

    j.to_csv(HERE / "data" / "pair_change.csv")
    m.to_csv(HERE / "data" / "model_input.csv", index=False)
    agg = w.groupby(["period", "category"])[["fem", "masc"]].sum().reset_index()
    agg["share"] = agg["fem"] / (agg["fem"] + agg["masc"])
    agg.to_csv(HERE / "data" / "monthly_share.csv", index=False)
    print("\nwritten data/{monthly_share,model_input,pair_change}.csv")


if __name__ == "__main__":
    main()

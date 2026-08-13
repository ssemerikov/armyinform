# Numbers audit

Every quantity reported in Sections 6 and 7 of the manuscript was re-derived from the scripts in
this directory and compared against the text. This is the companion to `CITATION_AUDIT.md`:
that file checks whether sources support their claims, this one checks whether the data support
their numbers.

**Result: six errors found and corrected, one silent data-coverage bug fixed.**

---

## 1. Four reported statistics did not reproduce

Sections 7.3 and 7.4 reported placebo tests, leave-out refits and a command-vocabulary
coefficient that **no script in this directory produced**. They had been computed ad hoc and the
code discarded, so the deposited pipeline could not regenerate them — which the data availability
statement promises it can. `08_robustness.py` now implements all of them, and the manuscript
reports what it prints.

Reconstructing the specification showed the placebo tests had been run *without* the `t_ord`
slope term, while the headline estimate in Model 2 includes it. A placebo must mirror the
specification it is a placebo for, so all of these now use the Model 2 form exactly.

| Claim | Was | Is |
|---|---|---|
| Drop `заступник`+`захисник` | −0.20 (*p* = 0.30) | −0.20 (*p* = 0.33) |
| Drop 5 largest contributors | −0.20 (*p* = 0.27) | **+0.19 (*p* = 0.16)** — sign flips |
| Placebo 2023-04 | −0.08 (*p* = 0.43) | −0.08 (*p* = 0.30) |
| Placebo 2023-10 | +0.04 (*p* = 0.83) | +0.05 (*p* = 0.80) |
| Placebo 2024-10 | −0.20 (*p* = 0.19) | −0.24 (*p* = 0.12) |
| Placebo 2025-04 | +0.12 (*p* = 0.42) | +0.10 (*p* = 0.55) |
| Command subset, Order coef. | −0.13 (*p* = 0.050) | **−0.16 (*p* = 0.22)** |

The two bolded rows mattered. The leave-out estimate does not keep its sign, so "the null is
robust" has been rewritten to say what is actually true: the point estimate is not stably
signed, and no specification distinguishes it from zero — which is what an absent effect looks
like. The command-subset *p* of 0.050 appears to have been transcribed from the trend
coefficient in Model 1; at 0.22 the substantive reading is unchanged (still negative, still
indistinguishable from zero) but the claim that the rise "decelerates" was dropped.

Two of the four placebo dates now return a **smaller** *p*-value than the real Order. That
strengthens the argument rather than weakening it.

## 2. `старшина` was scoring zero across the whole corpus

`lemmas.csv` carries 12 rank pairs; only 11 ever appeared in the counts. Cause: `03_count.py`
tested each parse for a hardcoded `masc` tag, and pymorphy2 tags `старшина` — an a-declension
masculine — as `femn`. Every token of it was discarded, silently.

Fixed by deriving the expected tag from each lemma's own citation form. Re-running changed
exactly one pair (`старшина`, +1,465 masculine rank tokens) and **left every position figure
byte-identical**, so no model, figure or result changed. What changed in the text:

- 50 → **51** pairs; ranks 11 → **12**
- 258,825 → **260,290** total target tokens
- rank tokens 96,278 → **97,743**
- position tokens (162,547) and feminine total (5,203) unchanged

A first attempt at this fix introduced a regression — probing the *first* noun parse labelled
`операторка` masculine (pymorphy2 offers a genitive under the spurious lemma `операторк` first)
and dropped 113 feminine position tokens. Caught by diffing against the previous counts. The
probe now requires `p.normal_form == word`.

## 3. "Every feminine rank noun denotes a wife, a garment, or a joke" — overstated

§4.3 states the SUM-11 finding carefully, with the full table. Five *other* places compressed it
into the formula above: the abstract, the Figure 2 timeline, the highlights, §7.5, the
conclusions, and the cover letter. The formula is wrong three ways:

1. It omits the largest group — **5 of 12** feminine rank forms have no entry at all.
2. **`курсантка`** is entered plainly as `Жін. до курсант`, with no restrictive label. It names
   a woman by her own military standing.
3. The "joke" is **`командирка`**, which this paper classes as a *position* — Order №236 does —
   so it is not evidence about rank nouns at all.

Corrected everywhere to: absent, or a wife, or an item of uniform, with `курсантка` 'cadet' the
sole exception, a trainee status rather than a rank. §4.3's own prose was also tightened, since
it asserted "every ... does one of three things" and then immediately gave a fourth case; it now
counts them (5 absent, 4 wife, 2 uniform, 1 `курсантка`).

This turned out to strengthen §7.5: `курсантка` is the only feminine rank form with
lexicographic standing, which is *why* it supplies 83% of feminine rank tokens and why the
control series collapsed. §4 and §7.1 now explain each other.

## 4. §4's heading and opening contradicted §4.3

The section was titled "suppression, revival, and recovery" and opened by asserting that the
morphological resources "were deliberately suppressed" — the erasure narrative that §4.3, §7.5
and the conclusions exist to correct. Retitled "suppression, reassignment, and recovery", and
the opening now separates what the record supports (the Krymskyi–Yefremov dictionary was halted
and withdrawn) from what it does not (a suppressed military feminine lexicon — there was none).

## 5. Smaller fixes

- `льотчиця` was said to be "absent entirely" / to "not occur at all". It occurs **once**,
  pre-invasion, and not at all after the Order. Corrected in §7.4 and the conclusions.
- §7.4 named four pairs with no feminine token after the Order. There are **six**
  (`кухар` and `стрілець` also fall to zero); three of them — `доброволець`, `капелан`,
  `механік` — have none anywhere in seven years, across 4,139 masculine tokens.
- Figure 2's timeline nodes were 143.8pt wider than the text column. Fixed with `text width`.

## Checked and correct

Verified against the scripts, unchanged: 149,470 URLs / 146,924 articles / 98.3% retrieval /
29.2M words / 89 months; the era table (784/52,076; 2,186/48,645; 2,008/56,848); Model 1
(+0.018, *p* = 0.050; +0.72, *p* < 0.001; −0.58, *p* = 0.002; slope *p* = 0.75); Model 2
(+0.0137, *p* = 0.017; +0.68, OR 1.98, *p* = 0.006; −0.097, *p* = 0.47; 34 pairs, 2,872
pair-months, 162,141 tokens); Model 3 (18 rose / 11 fell of 33; <2% group +0.44pp mean, 0.00
median, *n* = 18; ≥2% group +1.89pp, 1.04, *n* = 15; OR 0.40); all per-pair rates quoted in §7.4
(медик 5.26→13.73, лікар 2.99→10.23, працівник 10.15→15.78, захисник 22.76→24.80, командир
0.11→0.71); the rank-control diagnostics (225 feminine, 186 `курсантка` = 83%, 22 in the war
window, 143 before Feb 2022 vs 43 since, shares 15.1/11.2/12.6); command-subset era shares
(0.327/0.612/1.091); Yakubskyi 1928 (17 masculine, 0 feminine); SUM-11 positions (15 of 39
recorded, 14 unlabelled).

`старшина` aside, no other target lemma is mis-tagged: all 51 masculine and 51 feminine citation
forms were checked against pymorphy2's tagging.

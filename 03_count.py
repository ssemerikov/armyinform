#!/usr/bin/env python3
"""Lemmatise the ArmyInform census and count masculine/feminine personal-noun tokens.

Every token is lemmatised with pymorphy2 (Ukrainian dictionary).  A token counts towards a
target pair when its lemma matches the masculine or feminine member of that pair AND
pymorphy2 assigns it a noun reading of the expected grammatical gender — this filters the
homographs that plague surface matching (e.g. adjectival readings of військова).

"Expected gender" is taken from how pymorphy2 tags each target lemma's own citation form, not
assumed to be masc for the masculine member.  Ukrainian has masculine personal nouns with
a-declension morphology, and pymorphy2 tags them femn: старшина 'warrant officer' parses as
femn, so a hardcoded masc test silently scored zero tokens for it across the whole corpus.
Deriving the expectation per lemma catches that class rather than special-casing one word.

Output: data/counts_by_month.csv — one row per (month, pair, form) with token counts, plus
data/corpus_stats.csv with per-month article and token totals for the denominators.
"""
import csv
import gzip
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd
import pymorphy2

HERE = Path(__file__).resolve().parent
RAW = HERE / "data" / "raw"
TOKEN = re.compile(r"[А-Яа-яЇїІіЄєҐґ’'\-]{3,}")

morph = pymorphy2.MorphAnalyzer(lang="uk")


def tag_gender(word):
    """Gender of the noun parse whose lemma IS this word, or None if there is none.

    The normal_form test is load-bearing.  pymorphy2 offers операторка a masculine genitive
    reading under a spurious lemma операторк before it offers the nominative under операторка;
    taking the first noun parse would therefore label a feminine lemma masculine and discard
    every token of it.
    """
    for p in morph.parse(word):
        if "NOUN" in p.tag and p.normal_form == word:
            if "femn" in p.tag:
                return "femn"
            if "masc" in p.tag:
                return "masc"
    return None


def build_targets():
    df = pd.read_csv(HERE / "lemmas.csv").fillna("")
    df = df[df["category"] != "EXCLUDE"]
    masc, fem = {}, {}
    for _, r in df.iterrows():
        # expected tag derived from the lemma itself; see the module docstring on старшина
        masc[r["masc"]] = (r["masc"], r["category"], tag_gender(r["masc"]) or "masc")
        fem[r["fem"]] = (r["masc"], r["category"], tag_gender(r["fem"]) or "femn")
    odd = [k for k, v in masc.items() if v[2] != "masc"]
    if odd:
        print(f"note: masculine lemmas tagged femn by pymorphy2, matched on that tag: {odd}",
              flush=True)
    return masc, fem, df


def lemmas_of(word, cache):
    if word in cache:
        return cache[word]
    out = []
    for p in morph.parse(word):
        if "NOUN" in p.tag:
            g = "femn" if "femn" in p.tag else ("masc" if "masc" in p.tag else None)
            if g:
                out.append((p.normal_form, g))
    if len(cache) < 400000:
        cache[word] = out
    return out


def main():
    masc, fem, df = build_targets()
    cache = {}
    rows = []
    stats = []

    for path in sorted(RAW.glob("*.jsonl.gz")):
        month = path.stem.split(".")[0]
        counts = Counter()
        n_art = 0
        n_tok = 0
        with gzip.open(path, "rt", encoding="utf-8") as fh:
            for line in fh:
                rec = json.loads(line)
                n_art += 1
                text = rec["title"] + " " + rec["text"]
                for w in TOKEN.findall(text.lower()):
                    n_tok += 1
                    for lemma, gender in lemmas_of(w, cache):
                        hit = fem.get(lemma)
                        if hit is not None and gender == hit[2]:
                            counts[(hit[0], hit[1], "fem")] += 1
                            break
                        hit = masc.get(lemma)
                        if hit is not None and gender == hit[2]:
                            counts[(hit[0], hit[1], "masc")] += 1
                            break
        for (pair, cat, form), n in counts.items():
            rows.append({"month": month, "pair": pair, "category": cat, "form": form, "n": n})
        stats.append({"month": month, "articles": n_art, "tokens": n_tok})
        print(f"{month}: {n_art} articles, {n_tok} tokens, {sum(counts.values())} target hits",
              flush=True)

    pd.DataFrame(rows).to_csv(HERE / "data" / "counts_by_month.csv", index=False)
    pd.DataFrame(stats).to_csv(HERE / "data" / "corpus_stats.csv", index=False)
    print("written", flush=True)


if __name__ == "__main__":
    main()

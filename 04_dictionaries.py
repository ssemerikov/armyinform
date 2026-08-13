#!/usr/bin/env python3
"""Diachronic lexicographic check for the feminine personal nouns under study.

Reviewer #2 asked for "a historical comparison of military feminine terms in pre-Soviet,
Soviet, and post-Soviet dictionaries."  r2u.org.ua indexes exactly that span, including
Hrinchenko (1907-09) and the Krymskyi-Yefremov Russian-Ukrainian Academic Dictionary
(1924-33) whose publication was halted and which was withdrawn from circulation.

For each feminine lemma we record which dictionaries carry it as a headword.  Matching is
on the headword of each result row, with stress marks stripped, so mentions inside another
entry's definition do not count.

Output: data/dictionary_attestations.csv
"""
import csv
import re
import sys
import time
import unicodedata
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
STRESS = "́̀"

session = requests.Session()
session.headers["User-Agent"] = "Mozilla/5.0 (compatible; academic-lexicographic-research/1.0)"


def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if c not in STRESS)
    s = unicodedata.normalize("NFC", s)
    return re.sub(r"[^\w’'-]", "", s.lower().replace("ʼ", "’"))


def lookup(word, tries=3):
    """Return the set of dictionary titles carrying `word` as a headword."""
    for attempt in range(tries):
        try:
            r = session.get(
                "https://r2u.org.ua/s",
                params={"w": word, "scope": "all", "dicts": "all"},
                timeout=45,
            )
            if r.status_code != 200:
                time.sleep(2 * (attempt + 1))
                continue
            soup = BeautifulSoup(r.text, "html.parser")
            head_hits, equiv_hits = set(), set()
            target = norm(word)
            for row in soup.select(".result_row"):
                title_el = row.find_previous(class_="dict_title")
                title = title_el.get_text(" ", strip=True) if title_el else "?"
                txt = row.get_text(" ", strip=True)
                head = re.split(r"[,–—\-]|\s\(", txt)[0]
                if any(norm(h) == target for h in head.split(" ")):
                    head_hits.add(title)
                # Russian-Ukrainian dictionaries record the form as an equivalent on the
                # right-hand side rather than as a headword; that is still attestation.
                elif any(norm(tok) == target for tok in re.split(r"[\s,;:()\[\]]+", txt)):
                    equiv_hits.add(title)
            return head_hits, equiv_hits
        except requests.RequestException:
            time.sleep(2 * (attempt + 1))
    return None


def main():
    df = pd.read_csv(HERE / "lemmas.csv").fillna("")
    df = df[df["category"] != "EXCLUDE"]

    rows = []
    for _, r in df.iterrows():
        for form, which in ((r["fem"], "fem"), (r["masc"], "masc")):
            res = lookup(form)
            if res is None:
                sys.stderr.write(f"FAILED {form}\n")
                continue
            head_hits, equiv_hits = res
            rows.append({
                "form": form,
                "which": which,
                "pair": r["masc"],
                "category": r["category"],
                "n_headword": len(head_hits),
                "n_equivalent": len(equiv_hits),
                "headword_in": " | ".join(sorted(head_hits)),
                "equivalent_in": " | ".join(sorted(equiv_hits)),
            })
            print(f"{form:22s} {which:4s} head={len(head_hits):2d} equiv={len(equiv_hits):2d}",
                  flush=True)
            time.sleep(0.8)

    pd.DataFrame(rows).to_csv(HERE / "data" / "dictionary_attestations.csv", index=False)
    print("\nwritten data/dictionary_attestations.csv", flush=True)


if __name__ == "__main__":
    main()

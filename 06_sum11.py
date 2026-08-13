#!/usr/bin/env python3
"""Soviet-era stratum: look up every target form in SUM-11 via ukrlit.org.

Slovnyk ukrainskoi movy v 11 tomakh (Academy of Sciences of the Ukrainian SSR, Institute of
Linguistics, ed. I. K. Bilodid, Kyiv: Naukova dumka, 1970-80) is the authoritative Soviet-era
general dictionary of Ukrainian.  ukrlit.org serves it with per-entry citations giving volume
and page, which is what makes it usable as evidence.

For each form we record: whether SUM-11 has it, the gloss, the volume and page, and -- the
point of the exercise -- any stylistic labels attached to it.  A feminine noun recorded but
marked "rozm." (colloquial) or "zhart." (jocular) has not been preserved on equal terms with
its masculine counterpart; that is stylistic demotion rather than deletion, and it is a
different mechanism from the one the manuscript currently describes.

Output: data/sum11.csv
"""
import re
import sys
import time
import unicodedata
from pathlib import Path
from urllib.parse import quote

import pandas as pd
import requests
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
BASE = "http://ukrlit.org/slovnyk/"
SUM11 = re.compile(r"Словник української мови:\s*в\s*11")

# Stylistic and usage labels used in SUM-11, italicised in the entry.
LABELS = {
    "розм.": "colloquial", "жарт.": "jocular", "заст.": "obsolete",
    "рідко": "rare", "діал.": "dialectal", "зневажл.": "pejorative",
    "ірон.": "ironic", "фам.": "familiar", "вульг.": "vulgar",
    "поет.": "poetic", "уроч.": "solemn", "спец.": "specialist",
    "військ.": "military", "істор.": "historical", "книжн.": "bookish",
}

session = requests.Session()
session.headers["User-Agent"] = "Mozilla/5.0 (compatible; academic-lexicographic-research/1.0)"


def strip_stress(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if c not in "́̀")
    return unicodedata.normalize("NFC", s)


def lookup(word, tries=3):
    for attempt in range(tries):
        try:
            r = session.get(BASE + quote(word), timeout=40, allow_redirects=True)
            if r.status_code == 404:
                return {"found": False}
            if r.status_code != 200:
                time.sleep(2 * (attempt + 1))
                continue
            soup = BeautifulSoup(r.text, "html.parser")
            for art in soup.select("article.word__description"):
                src_el = art.find("a", href=re.compile("slovnyk_ukrainskoi_movy_v_11"))
                if not src_el:
                    continue
                src = src_el.get_text(" ", strip=True)
                if not SUM11.search(src):
                    continue
                whole = art.get_text(" ", strip=True)
                gloss = whole.split("Словник української мови")[0].strip()
                # headword must match the queried form
                head = strip_stress(gloss.split(",")[0]).strip().lower()
                if head != strip_stress(word).lower():
                    continue
                tail = art.get_text(" ", strip=True)
                vol = re.search(r"Т\.\s*(\d+)", tail)
                page = re.search(r"С\.\s*(\d+)", tail)
                found_labels = [en for uk, en in LABELS.items() if uk in gloss]
                return {
                    "found": True,
                    "gloss": re.sub(r"\s+", " ", gloss)[:400],
                    "volume": vol.group(1) if vol else "",
                    "page": page.group(1) if page else "",
                    "labels": "; ".join(found_labels),
                }
            return {"found": False}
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
            rows.append({
                "form": form, "which": which, "pair": r["masc"],
                "category": r["category"],
                "in_sum11": res["found"],
                "labels": res.get("labels", ""),
                "volume": res.get("volume", ""),
                "page": res.get("page", ""),
                "gloss": res.get("gloss", ""),
            })
            flag = "yes" if res["found"] else "no "
            print(f"{form:22s} {which:4s} {flag}  {res.get('labels',''):24s} "
                  f"{res.get('gloss','')[:70]}", flush=True)
            time.sleep(0.7)

    pd.DataFrame(rows).to_csv(HERE / "data" / "sum11.csv", index=False)
    print("\nwritten data/sum11.csv", flush=True)


if __name__ == "__main__":
    main()

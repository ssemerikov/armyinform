#!/usr/bin/env python3
"""Fetch the ArmyInform article census and store one gzipped JSONL file per month.

Full census rather than a sample: 149,470 articles over 89 months (2019-04..2026-08).
Article body is in div.single-content; headline in <h1>.

Resumable: a month whose .jsonl.gz already exists is skipped, so the crawl can be
stopped and restarted.  Per-record fields: url, date, month, title, text.
"""
import gzip
import json
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
RAW = HERE / "data" / "raw"
UA = "Mozilla/5.0 (compatible; academic-corpus-research/1.0; linguistic study of Ukrainian feminine personal nouns)"
WORKERS = 8

session = requests.Session()
session.headers["User-Agent"] = UA
adapter = requests.adapters.HTTPAdapter(pool_maxsize=WORKERS * 2)
session.mount("https://", adapter)


def fetch(row):
    url, date, month = row
    for attempt in range(3):
        try:
            r = session.get(url, timeout=40)
            if r.status_code == 404:
                return None
            if r.status_code == 200:
                s = BeautifulSoup(r.text, "html.parser")
                body = s.select_one("div.single-content")
                h1 = s.find("h1")
                return {
                    "url": url,
                    "date": date,
                    "month": month,
                    "title": h1.get_text(" ", strip=True) if h1 else "",
                    "text": body.get_text(" ", strip=True) if body else "",
                }
        except requests.RequestException:
            pass
        time.sleep(1.5 * (attempt + 1) + random.random())
    return None


def main():
    urls = pd.read_csv(HERE / "data" / "urls.csv")
    RAW.mkdir(parents=True, exist_ok=True)
    months = sorted(urls["month"].unique())

    for month in months:
        out = RAW / f"{month}.jsonl.gz"
        if out.exists():
            continue
        sub = urls[urls["month"] == month][["url", "date", "month"]].values.tolist()
        t0 = time.time()
        got = 0
        tmp = out.with_suffix(".part")
        with gzip.open(tmp, "wt", encoding="utf-8") as fh:
            with ThreadPoolExecutor(max_workers=WORKERS) as pool:
                for rec in pool.map(fetch, sub):
                    if rec and rec["text"]:
                        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                        got += 1
        tmp.rename(out)
        print(f"{month}: {got}/{len(sub)} in {time.time()-t0:.0f}s", flush=True)

    print("crawl complete", flush=True)


if __name__ == "__main__":
    main()

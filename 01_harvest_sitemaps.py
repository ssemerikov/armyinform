#!/usr/bin/env python3
"""Harvest the full ArmyInform article URL inventory from month-partitioned sitemaps.

ArmyInform (armyinform.com.ua) is the official news agency of the Armed Forces of
Ukraine.  Its WordPress sitemap index exposes one sitemap per month back to 2019-04,
which gives a clean sampling frame stratified by publication month.

robots.txt permits article pages; only /wp-admin/, /wp-json/, /wp-login.php and the
search endpoint (*?s=) are disallowed.  Output: data/urls.csv with url, date, month.
"""
import csv
import re
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
OUT = HERE / "data" / "urls.csv"
INDEX = "https://armyinform.com.ua/sitemap.xml"
UA = "Mozilla/5.0 (compatible; academic-corpus-research/1.0; linguistic study of Ukrainian feminine personal nouns)"

session = requests.Session()
session.headers["User-Agent"] = UA


def get(url, tries=4):
    for i in range(tries):
        try:
            r = session.get(url, timeout=45)
            if r.status_code == 200:
                return r.text
            sys.stderr.write(f"  HTTP {r.status_code} {url}\n")
        except requests.RequestException as e:
            sys.stderr.write(f"  {type(e).__name__} {url}\n")
        time.sleep(2 * (i + 1))
    return None


def main():
    idx = get(INDEX)
    if idx is None:
        sys.exit("could not fetch sitemap index")

    months = sorted(set(re.findall(r"sitemap-posttype-post\.(\d{6})\.xml", idx)))
    print(f"{len(months)} monthly sitemaps: {months[0]} .. {months[-1]}", flush=True)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    seen = set()
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["url", "date", "month"])
        for m in months:
            xml = get(f"https://armyinform.com.ua/sitemap-posttype-post.{m}.xml")
            if xml is None:
                continue
            n = 0
            for loc in re.findall(r"<loc>([^<]+)</loc>", xml):
                # publication date lives in the URL path: /YYYY/MM/DD/slug/
                d = re.search(r"armyinform\.com\.ua/(\d{4})/(\d{2})/(\d{2})/", loc)
                if not d or loc in seen:
                    continue
                seen.add(loc)
                w.writerow([loc, f"{d.group(1)}-{d.group(2)}-{d.group(3)}", m])
                n += 1
            print(f"  {m}: {n}", flush=True)
            time.sleep(0.5)

    print(f"\ntotal unique article URLs: {len(seen)} -> {OUT}", flush=True)


if __name__ == "__main__":
    main()

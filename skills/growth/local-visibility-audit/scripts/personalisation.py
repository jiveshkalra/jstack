#!/usr/bin/env python3
"""How much of each official store page is about that store, not the shared template.

  python3 -I personalisation.py <audit> [--pages raw/store-pages]

Reads one saved HTML file per store page (deduplicated by store id first: sitemaps repeat URLs) and writes
<audit>/data/store-page-personal.json: per page the share of words on lines no other page carries, whether it has a
photo no other page uses, a reviews block and opening hours; plus medians. Lead the deck with the share of words
about the store ("not personalised", never "copies"), then chart, per page section, how many pages carry that
store's own content (photos, products, about text, hours, services).
"""
import argparse
import collections as C
import glob
import html
import json
import os
import re

ap = argparse.ArgumentParser()
ap.add_argument("root")
ap.add_argument("--pages", default="raw/store-pages")
a = ap.parse_args()
pages = {os.path.basename(f)[:-5]: open(f, errors="ignore").read()
         for f in sorted(glob.glob(os.path.join(a.root, a.pages, "*.html")))}


def lines(s):
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    return {l.strip() for l in html.unescape(re.sub(r"<[^>]+>", "\n", s)).split("\n") if l.strip()}


def imgs(s):
    return set(re.findall(r'<img[^>]+src="([^"]+)"', s))


L = {k: lines(v) for k, v in pages.items()}
I = {k: imgs(v) for k, v in pages.items()}
line_pages = C.Counter(l for s in L.values() for l in s)
img_pages = C.Counter(x for s in I.values() for x in s)
per = {}
for k, s in L.items():
    w_all = sum(len(l.split()) for l in s)
    w_own = sum(len(l.split()) for l in s if line_pages[l] == 1)
    per[k] = dict(own_word_share=round(w_own / w_all, 3) if w_all else 0,
                  own_photo=any(img_pages[x] == 1 for x in I[k]),
                  reviews_block=bool(re.search(r"reviews?\s*\(\d|aggregateRating", pages[k], re.I)),
                  opening_hours=bool(re.search(r"openingHours|Opening Hours|Mon(day)?\s*[-–]", pages[k])))
shares = sorted(v["own_word_share"] for v in per.values())
out = dict(pages=len(per), median_own_word_share=shares[len(shares) // 2] if shares else None,
           own_photo_pages=sum(v["own_photo"] for v in per.values()),
           reviews_pages=sum(v["reviews_block"] for v in per.values()),
           hours_pages=sum(v["opening_hours"] for v in per.values()), per_page=per)
json.dump(out, open(os.path.join(a.root, "data/store-page-personal.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "per_page"}, indent=1))

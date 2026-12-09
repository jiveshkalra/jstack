#!/usr/bin/env python3
"""Grade how surely each Google listing is the brand's store it was matched to; the deck reads only "verified".

  python3 -I gbp_match.py <audit> --brand "<Brand>" [--roster roster.csv]

Reads <audit>/data/gbp-dfs-raw/info-<id>.json (DataForSEO my_business_info, from gbp_dfs.py) and the roster
(id, name, city, postcode or pin, phone), writes <audit>/data/gbp-match.json {id: {grade, why, title}}.
verified = the listing's phone matches the roster (last 10 digits), or its PIN matches and its name shares a word
with the roster name, or it carries the brand's name in the roster's city. Anything else stays out of the deck:
a name match alone once "verified" a pump company and a non-store.
"""
import argparse
import csv
import glob
import json
import os
import re

ap = argparse.ArgumentParser()
ap.add_argument("root")
ap.add_argument("--brand", required=True)
ap.add_argument("--roster", default="roster.csv")
a = ap.parse_args()
brand = a.brand.lower()
S = {r["id"]: r for r in csv.DictReader(open(os.path.join(a.root, a.roster)))}
STOP = {brand, *brand.split(), "private", "limited", "pvt", "ltd", "and", "the", "store", "showroom"}


def dg(x):
    return "".join(c for c in str(x or "") if c.isdigit())[-10:]


def squash(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


out = {}
for f in sorted(glob.glob(os.path.join(a.root, "data/gbp-dfs-raw/info-*.json"))):
    i = os.path.basename(f)[5:-5]
    r = S.get(i)
    if r is None:
        continue
    try:
        it = json.load(open(f))["tasks"][0]["result"][0]["items"][0]
    except (KeyError, IndexError, TypeError):
        out[i] = {"grade": "not_found", "why": "no listing data"}
        continue
    title = (it.get("title") or "").lower()
    addr = (it.get("address") or "").lower()
    zipc = (it.get("address_info") or {}).get("zip") or ""
    pin = r.get("postcode") or r.get("pin") or ""
    words = {w for w in re.findall(r"[a-z]{3,}", r["name"].lower())} - STOP
    name_ok = bool(words & set(re.findall(r"[a-z]{3,}", title)))
    if dg(it.get("phone")) and dg(it.get("phone")) == dg(r["phone"]):
        grade, why = "verified", "phone matches the locator"
    elif zipc and zipc == pin and name_ok:
        grade, why = "verified", "name and PIN match the locator"
    elif squash(brand) in squash(title) and r["city"].lower() in addr:
        grade, why = "verified", "brand-named listing in the same city"
    else:
        grade, why = "unverified", f"listing '{it.get('title')}' PIN {zipc or '?'}"
    out[i] = {"grade": grade, "why": why, "title": it.get("title")}
json.dump(out, open(os.path.join(a.root, "data/gbp-match.json"), "w"), indent=1)
for k, v in out.items():
    if v["grade"] != "verified":
        print(k, v)
print(sum(v["grade"] == "verified" for v in out.values()), "verified of", len(out))

"""Grade how surely each sampled Google listing is the Somany store it was matched to.
Reads data/gbp-dfs-raw/info-L*.json and sample_all.csv, writes data/gbp-match.json.
verified = phone matches the roster, or the listing's PIN matches and its name shares a word with the
roster name, or the listing is named Somany in the roster's city. Anything else is left out of the deck."""
import csv, glob, json, os, re, sys
ROOT = sys.argv[1]
S = {r["id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "sample_all.csv")))}
STOP = {"somany", "private", "limited", "pvt", "ltd", "and", "the"}
def dg(x): return "".join(c for c in str(x or "") if c.isdigit())[-10:]
out = {}
for f in sorted(glob.glob(os.path.join(ROOT, "data/gbp-dfs-raw/info-L*.json"))):
    i = os.path.basename(f)[5:-5]
    r = S[i]
    try:
        it = json.load(open(f))["tasks"][0]["result"][0]["items"][0]
    except (KeyError, IndexError, TypeError):
        out[i] = {"level": "none", "why": "no listing data"}; continue
    title = (it.get("title") or "").lower()
    addr = (it.get("address") or "").lower()
    zipc = (it.get("address_info") or {}).get("zip") or ""
    words = {w for w in re.findall(r"[a-z]{3,}", r["name"].lower())} - STOP
    name_ok = bool(words & set(re.findall(r"[a-z]{3,}", title)))
    if dg(it.get("phone")) and dg(it.get("phone")) == dg(r["phone"]):
        lvl, why = "verified", "phone matches the locator"
    elif zipc == r["postcode"] and name_ok:
        lvl, why = "verified", "name and PIN match the locator"
    elif "somany" in title and r["city"].lower() in addr:
        lvl, why = "verified", "Somany-named listing in the same city"
    else:
        lvl, why = "unverified", f"listing '{it.get('title')}' PIN {zipc or '?'}"
    out[i] = {"level": lvl, "why": why, "title": it.get("title")}
json.dump(out, open(os.path.join(ROOT, "data/gbp-match.json"), "w"), indent=1)
for k, v in out.items():
    if v["level"] != "verified": print(k, v)
print(sum(v["level"] == "verified" for v in out.values()), "verified of", len(out))

"""Measure how much of each official store page is about that store (raw/ms/*.html -> data/store-page-personal.json)."""
import collections as C, glob, html, json, os, re, sys
ROOT = sys.argv[1]
urls = [l.strip() for l in open(os.path.join(ROOT, "data/official_microsites.txt")) if l.strip()]
pages = {}
for i, u in enumerate(urls, 1):
    sid = u.split("--")[-1].split("/")[0]
    f = os.path.join(ROOT, f"raw/ms/{i}.html")
    if sid not in pages and os.path.exists(f):
        pages[sid] = open(f, errors="ignore").read()

def text(s):
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    return [l.strip() for l in html.unescape(re.sub(r"<[^>]+>", "\n", s)).split("\n") if l.strip()]

def section(lines, start, stops):
    try:
        a = lines.index(start)
    except ValueError:
        return None
    out = []
    for l in lines[a + 1:]:
        if l in stops:
            break
        out.append(l)
    return out

STOPS = {"Videos", "Reviews", "Gallery", "Apps", "Services", "Tags", "Payment Methods", "Popular States & Cities", "About Somany Ceramics"}
feat = C.Counter(); serv = C.Counter(); pay = C.Counter(); tags = C.Counter()
words_total = words_own = 0; own_share = []
gallery_imgs = []; reviews = 0; hours = 0
for sid, raw in pages.items():
    L = text(raw)
    prods = tuple(l for l in (section(L, "Tiles & Bathware", STOPS) or []) if re.search(r"Tile|WC|Mixer|Basin|Seat|Shower|Faucet|Sink", l) and len(l) < 60)
    feat[prods] += 1
    serv[tuple(section(L, "Services", {"Tags"}) or [])] += 1
    pay[tuple(section(L, "Payment Methods", {"Services"}) or [])] += 1
    tags[tuple(section(L, "Tags", {"Popular States & Cities"}) or [])] += 1
    if any(re.match(r"\d\.\d$", l) for l in L) and any("Reviews (" in l for l in L):
        reviews += 1
    if re.search(r"openingHours|Opening Hours|Mon(day)?\s*[-–]", raw):
        hours += 1
    g = re.search(r">Gallery<(.*?)>Apps<", raw, flags=re.S)
    gallery_imgs.append(len(re.findall(r"<img", g.group(1))) if g else 0)
# words: a word line counts as "own" if it appears on only this page
line_pages = C.Counter()
page_lines = {}
for sid, raw in pages.items():
    s = set(text(raw)); page_lines[sid] = s; line_pages.update(s)
for sid, s in page_lines.items():
    w_all = sum(len(l.split()) for l in s)
    w_own = sum(len(l.split()) for l in s if line_pages[l] == 1)
    own_share.append(w_own / w_all if w_all else 0)
own_share.sort()
top = lambda c: c.most_common(1)[0][1]
# photos: a page has its own photo if any gallery image appears on no other page
gal = {}
for sid, raw in pages.items():
    m = re.search(r">Gallery<(.*?)>Apps<", raw, flags=re.S)
    gal[sid] = set(re.findall(r'<img[^>]+src="([^"]+)"', m.group(1))) if m else set()
src_pages = C.Counter(x for v in gal.values() for x in v)
own_photo_pages = sum(1 for v in gal.values() if any(src_pages[x] == 1 for x in v))
out = dict(own_photo_pages=own_photo_pages, pages=len(pages), same_featured_products=top(feat), featured_variants=len(feat),
           same_services=top(serv), same_payment=top(pay), same_tags=top(tags),
           reviews_shown=reviews, opening_hours=hours,
           gallery_median=sorted(gallery_imgs)[len(gallery_imgs)//2], gallery_zero=sum(1 for g in gallery_imgs if g == 0),
           median_own_word_share=round(own_share[len(own_share)//2], 3),
           featured_example=list(feat.most_common(1)[0][0]))
json.dump(out, open(os.path.join(ROOT, "data/store-page-personal.json"), "w"), indent=1)
print(json.dumps(out, indent=1))

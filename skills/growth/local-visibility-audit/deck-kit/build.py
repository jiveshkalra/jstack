#!/usr/bin/env python3
"""Deck engine for a local-visibility audit deck: helpers, checks and the build. Generic; never edit per client.

A deck is three things next to this file:
  audit.py   the data section: brand, date, CONTENTS, check settings, and every data file the parts read
  parts/*.py one file per section, run in name order; each calls section("NN") and then slide(...)
  assets/    the Locus lockup and platform logos (shared) plus the client's official logo (per deck)

Folder layout of a real audit (deck-kit copied to <audit>/deck):
  <audit>/data/  <audit>/evidence/  <audit>/raw/  <audit>/roster.csv  <audit>/deck/{build.py,audit.py,parts/,...}

Run:  python3 -I build.py          builds <audit>/deck/index.html from <audit>/data
      python3 -I build.py --demo   builds the fake-data demo (demo/data, demo/evidence) into index.html

Checks (each stops the build with the fix in its message):
  1. Slide labels: every numbered kicker is "NN · <section name from CONTENTS>" (optionally " · <store, city>"),
     so the contents page, dividers and labels cannot drift apart.
  2. Sections: every CONTENTS entry gets its divider, in CONTENTS order, and no divider is missing from CONTENTS.
  3. Proof: a finding slide (a section in FINDING_SECTIONS) must pass links=[(label, url)] or use evidence_cols().
  4. Praise: finding and plan slide titles may not praise the brand ("solid", "already", "good", ...).
  5. FACTS: the recap reads only FACTS; reading a key no slide wrote stops the build.
  6. Leftovers: no LEFTOVER_NAMES pattern (a previous client's names, brands, products) in the built HTML.
"""
import collections as C  # noqa: F401  (parts use C.Counter, C.defaultdict)
import csv  # noqa: F401
import glob
import html
import json
import os
import re
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
DEMO = "--demo" in sys.argv[1:]
ROOT = os.path.join(HERE, "demo") if DEMO else os.path.dirname(HERE)  # the audit folder
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(HERE, "index.html")


def p(*parts):
    """Path under the audit folder."""
    return os.path.join(ROOT, *parts)


def jsonl(name):
    """Rows of data/<name>; a missing file is an empty list, a broken line is skipped."""
    path = os.path.join(DATA, name)
    if not os.path.exists(path):
        return []
    out = []
    for line in open(path):
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return out


def esc(s):
    return html.escape(str(s))


def fmt(n):
    return f"{n:,}"


def digits(s):
    """Last 10 digits of a phone number (compare phones only this way)."""
    return re.sub(r"\D", "", str(s or ""))[-10:]


def share(a, b):
    """Plain words for a count out of a total. "X of Y" stays only where a chart shows the count."""
    r = a / b if b else 0
    if a == b: return "every"
    if a == 0: return "no"
    if r >= .85: return "nearly every"
    if r >= .6: return "most"
    if r >= .45: return "about half"
    if r >= .4: return "nearly half"
    if r >= .28: return "about a third"
    if r >= .2: return "about a quarter"
    return "a few"


def pct(a, b):
    return int(100 * a / b + 0.5) if b else 0


def takeaways(lines):
    return "<div class='tk'>" + "".join(f"<p>{l}</p>" for l in lines) + "</div>"


def maps_search_url(q, lat, lng):
    return f"https://www.google.com/maps/search/{q.replace(' ', '+')}/@{lat},{lng},14z"


def web_search_url(q, gl="in"):
    return "https://www.google.com/search?q=" + q.replace(" ", "+") + f"&gl={gl}&hl=en"


def chatgpt_url(q):
    return "https://chatgpt.com/?q=" + urllib.parse.quote(q)


# ---------------------------------------------------------------- slides and checks
SLIDES = []
CUR_SECTION = None  # (num, title) of the section being built; set by section()
SECTIONS_BUILT = []
PRAISE = r"well kept|solid|already|\bstrong\b|\bgood\b|\bgreat\b|working well|in good shape"


class Facts(dict):
    """Headline figures. A finding slide writes FACTS[key] = the number it shows; the plan recap reads only these."""

    def __getitem__(self, k):
        if k not in self:
            raise SystemExit(f"FACTS[{k!r}] was never written. The recap may only repeat a number a finding slide "
                             "shows: set FACTS[{k!r}] in that slide's function (built before the recap), or drop the item.")
        return dict.__getitem__(self, k)


FACTS = Facts()


def proof(links):
    """links: [(label, url)] -> the 'Check it yourself' row of live links."""
    return " · ".join(f"<a href='{esc(u)}' target='_blank'>{esc(l)} ↗</a>" for l, u in links)


def slide(cls="paper", kicker=None, title=None, body="", source=None, notes=None, links=None):
    """Add one slide. cls: paper | dark | cover | section. kicker: "NN · Section" label. title: the finding in one
    sentence (about 8 words). source: one short line with the date; start it with "*" for a starred footnote.
    links: [(label, url)] live pages a reader opens to check the claim (required on finding slides)."""
    if kicker and kicker[:2].isdigit():
        want = f"{CUR_SECTION[0]} · {CUR_SECTION[1]}" if CUR_SECTION else None
        if not want or not (kicker == want or kicker.startswith(want + " · ")):
            raise SystemExit(f"Slide label {kicker!r} must be {want!r} (or {want!r} + ' · <store, city>'). "
                             "Fix the kicker, or the section name in CONTENTS in audit.py.")
    if (cls == "paper" and kicker and kicker[:2] in FINDING_SECTIONS and "ev-grid" not in body
            and not links and "Locus" not in (title or "")):
        raise SystemExit(f"Slide {title!r} makes a claim but links no proof. Pass links=[(label, url), ...] to "
                         "slide() (the live pages a reader can open to check it), or use evidence_cols().")
    if kicker and kicker[:2] in FINDING_SECTIONS + (PLAN_SECTION,) and re.search(PRAISE, title or "", re.I):
        raise SystemExit(f"Slide {title!r} praises the brand. Finding slides state a problem to fix: "
                         "drop the slide or retitle it as the gap.")
    SLIDES.append(dict(cls=cls, kicker=kicker, title=title, body=body, source=source,
                       links=proof(links) if links else ""))


def section(num):
    """Divider for section `num`; title and line come from CONTENTS so the contents page and dividers match."""
    global CUR_SECTION
    hit = next((c for c in CONTENTS if c[0] == num), None)
    if not hit:
        raise SystemExit(f"section({num!r}) is not in CONTENTS. Add ({num!r}, title, line) to CONTENTS in audit.py.")
    _, title, line = hit
    CUR_SECTION = (num, title)
    SECTIONS_BUILT.append(num)
    slide("section", body=f"""
<div class="sec-num">{num}</div>
<h2 class="sec-title">{title}</h2>
<p class="sec-line">{line}</p>
<div class="sec-mark">{locus_lockup(34)}</div>
""")


# ---------------------------------------------------------------- logos (official files only, never retyped)
LOCUS_MARK = open(os.path.join(HERE, "assets", "locus_logomark.svg")).read()
LOCUS_MARK = re.sub(r"<\?xml.*?\?>|<!--.*?-->", "", LOCUS_MARK, flags=re.S)
LOCUS_MARK = LOCUS_MARK.replace('viewBox="0 0 1920 1080"', 'viewBox="600 140 720 800"')
LOCUS_MARK = re.sub(r"<defs>.*?</defs>", "", LOCUS_MARK, flags=re.S)
LOCUS_MARK = LOCUS_MARK.replace('class="st0"', 'fill="currentColor"').replace('id="Layer_1" ', "")

# Official Locus lockup (mark, "locus", "Intelligence"). Brand shapes take currentColor, "Intelligence" takes --lk-sub.
LOCUS_LOCKUP_SVG = open(os.path.join(HERE, "assets", "locus-lockup-official.svg")).read()
LOCUS_LOCKUP_SVG = re.sub(r"<defs>.*?</defs>", "", LOCUS_LOCKUP_SVG, flags=re.S)
# Brand-coloured shapes are the ones with class st8 or an inline fill style; the plain one is "Intelligence".
LOCUS_LOCKUP_SVG = re.sub(r"<(path|circle)\b[^>]*>", lambda m: re.sub(r' (class="st8"|style="fill:[^"]*")', "", m.group(0)).replace(
    f"<{m.group(1)}", f'<{m.group(1)} fill="currentColor"' if re.search(r'class="st8"|style="fill:', m.group(0))
    else f'<{m.group(1)} fill="var(--lk-sub, currentColor)"', 1), LOCUS_LOCKUP_SVG)
assert "st8" not in LOCUS_LOCKUP_SVG and "style=" not in LOCUS_LOCKUP_SVG, "Locus lockup SVG changed shape; recheck its colours"
LOCUS_LOCKUP_SVG = re.sub(r'\s(id|data-name)="[^"]*"', "", LOCUS_LOCKUP_SVG)


def locus_lockup(size=56):
    return f'<span class="lockup" style="--h:{size}px" role="img" aria-label="Locus Intelligence">{LOCUS_LOCKUP_SVG}</span>'


def brand_white(height=44):
    """The client's official logo, turned white by CSS on dark slides. Text wordmark only until the file exists."""
    if not BRAND_LOGO:
        return f'<span class="brand-word brand-w" style="font-size:{height}px">{esc(BRAND)}</span>'
    return f'<img class="brand-logo brand-w" src="{esc(BRAND_LOGO)}" alt="{esc(BRAND)}" style="height:{height}px;width:auto">'


def brand_color(height=30):
    if not BRAND_LOGO:
        return f'<span class="brand-word" style="font-size:{height}px">{esc(BRAND)}</span>'
    return f'<img class="brand-logo" src="{esc(BRAND_LOGO)}" alt="{esc(BRAND)}" style="height:{height}px;width:auto">'


# Platform logos: real files from SVGL (svgl.app); Quora from Wikimedia Commons. Shown as-is, never redrawn.
_LOGO_FILE = {"google": "google.svg", "googlemaps": "googleMaps.svg", "googlegemini": "gemini.svg",
              "openai": "openai.svg", "perplexity": "perplexity.svg", "claude": "claude-ai-icon.svg",
              "reddit": "reddit.svg", "quora": "quora.svg", "youtube": "youtube.svg",
              "copilot": "microsoft-copilot.svg", "applemaps": "apple-maps.svg", "bing": "bing.svg"}


def ad_logo(slug, h=44):
    return f'<img class="ad-lg" src="assets/logos/svgl/{_LOGO_FILE[slug]}" alt="{esc(slug)}" style="height:{h}px;width:auto">'


# ---------------------------------------------------------------- evidence images
def _src(rel):
    """src for an evidence file under the audit folder, relative to index.html; missing files stop the build."""
    if not os.path.exists(p(rel)):
        raise SystemExit(f"missing evidence image: {rel}")
    return esc(os.path.relpath(p(rel), HERE).replace(os.sep, "/"))


def img(rel, cls="shot", alt=""):
    """Embed an evidence screenshot by path relative to the audit folder."""
    return f'<img class="{cls}" src="{_src(rel)}" alt="{esc(alt)}">'


def crop(rel, w, h, frac=0.29, cls="crop"):
    """Show the left `frac` of a 1426 px wide Google Maps screenshot (the listing card) at width w, height h."""
    return (f'<div class="{cls}" style="width:{w}px;height:{h}px"><img src="{_src(rel)}" alt="" '
            f'style="width:{w / frac:.0f}px"></div>')


def zoom(rel, x, y, w, h, out_w, src_w=1426, cls="crop"):
    """Show the w x h region at (x, y) of a screenshot, scaled to out_w pixels wide."""
    s = out_w / w
    return (f'<div class="{cls}" style="width:{out_w}px;height:{h * s:.0f}px"><img src="{_src(rel)}" alt="" '
            f'style="width:{src_w * s:.0f}px;margin:{-y * s:.0f}px 0 0 {-x * s:.0f}px"></div>')


def evidence_cols(cols):
    """cols: [(source label, screenshot path, [(field, value, differs)], url, hint)] -> side-by-side proof.
    A differing value gets the burgundy wash, never a new colour."""
    out = ""
    for i, (label, shot, rows, url, hint) in enumerate(cols):
        vals = "".join(f"<div class='ev-f{' bad' if bad else ''}'><span>{esc(k)}</span><b>{esc(v)}</b></div>" for k, v, bad in rows)
        link = (f"<div class='ev-l'><a href='{esc(url)}' target='_blank'>Open {esc(label)} ↗</a>"
                f"{f'<em>{esc(hint)}</em>' if hint else ''}</div>")
        # Numbered serif headings: the heading must read before the screenshot.
        h = f"<h4><i>{i + 1}</i><span>{esc(label)}</span></h4>"
        out += (f"<div class='ev'>{h}<a class='ev-img' href='{esc(url)}' target='_blank'>{img(shot, 'ev-shot')}</a>"
                f"{link}{vals}</div>")
    return f"<div class='ev-grid ev-{len(cols)} ev-sA'>{out}</div>"


def proof_chain(card_shot, card_url, card_caption, land_shot, land_url, land_caption):
    """Proof chain: (1) the card with its button outlined -> (2) where the link it carries lands. Both open live."""
    return (f"<div class='ch'><figure><a href='{esc(card_url)}' target='_blank'>{img(card_shot, 'ch-card')}</a>"
            f"<figcaption><i>1</i>{card_caption}</figcaption></figure>"
            f"<div class='ch-arrow'>→</div>"
            f"<figure><a href='{esc(land_url)}' target='_blank'>{img(land_shot, 'ch-land')}</a>"
            f"<figcaption><i>2</i>{land_caption} <a class='lk' href='{esc(land_url)}' target='_blank'>open the link ↗</a></figcaption></figure></div>")


# ---------------------------------------------------------------- build
REQUIRED = ("BRAND", "BRAND_LOGO", "DATE", "CONTENTS", "FINDING_SECTIONS", "PLAN_SECTION", "LEFTOVER_NAMES")


def open_deck():
    """Cover and contents, from audit.py's BRAND and CONTENTS."""
    slide("cover", body=f"""
<div class="cover-logos">{locus_lockup(64)}<span class="x">×</span>{brand_white(58)}</div>
<div class="cover-title">
  <h1>{COVER_TITLE}</h1>
</div>
""")
    rows = "".join(f'<li><span class="n">{n}</span><span class="t">{t}</span><span class="d">{d}</span></li>'
                   for n, t, d in CONTENTS)
    slide("paper", kicker="Contents", title="What this audit covers", body=f'<ol class="toc">{rows}</ol>')


def check_sections():
    want = [c[0] for c in CONTENTS]
    if SECTIONS_BUILT != [n for n in want if n in SECTIONS_BUILT] or len(set(SECTIONS_BUILT)) != len(SECTIONS_BUILT):
        raise SystemExit(f"Sections built in order {SECTIONS_BUILT}, CONTENTS says {want}. Rename the parts files "
                         "so they run in CONTENTS order, and call section() once per section.")
    missing = [n for n in want if n not in SECTIONS_BUILT]
    if missing:
        raise SystemExit(f"CONTENTS lists sections {missing} but no part built them. Build them, or remove them from "
                         "CONTENTS (a part that skips a section when its data is missing must also drop it from CONTENTS).")


def check_leftovers(path):
    """Search the built page (without its CSS) for a previous client's names. Hits name the slide."""
    doc = open(path).read()
    doc = re.sub(r"<style>.*?</style>", "", doc, flags=re.S)
    slides = doc.split('<section class="slide')
    hits = []
    for pat in LEFTOVER_NAMES:
        for i, s in enumerate(slides[1:], 1):
            for m in re.finditer(pat, s, re.I):
                ctx = re.sub(r"\s+", " ", s[max(0, m.start() - 50):m.end() + 50])
                hits.append(f"  slide {i:02d}: {m.group(0)!r} in …{ctx}…")
    if hits:
        raise SystemExit(f"{path} carries names from LEFTOVER_NAMES (a previous client's deck):\n" + "\n".join(hits[:30])
                         + "\nRewrite those parts for this client, or fix LEFTOVER_NAMES in audit.py if a pattern is wrong.")


def main():
    g = globals()
    src = os.path.join(HERE, "audit.py")
    if not DEMO and not os.path.isdir(DATA):
        raise SystemExit(f"No audit data at {DATA}. Copy deck-kit to <audit>/deck (data in <audit>/data), "
                         "or run with --demo to build the fake-data demo.")
    exec(compile(open(src).read(), src, "exec"), g)
    missing = [k for k in REQUIRED if k not in g]
    if missing:
        raise SystemExit(f"audit.py must set {missing}. See the demo audit.py in deck-kit for each one.")
    g.setdefault("COVER_TITLE", "Hyperlocal Visibility Audit")
    g.setdefault("DECK_TITLE", f"{BRAND} × Locus · Hyperlocal visibility audit")
    open_deck()
    for part in sorted(glob.glob(os.path.join(HERE, "parts", "*.py"))):
        exec(compile(open(part).read(), part, "exec"), g)
    check_sections()
    sys.path.insert(0, HERE)
    from render import render
    count = render(SLIDES, OUT, esc(DECK_TITLE), lambda: locus_lockup(22))
    check_leftovers(OUT)
    print(count, "slides ->", OUT)


if __name__ == "__main__":
    main()

# ================================================================ 09 Plan
# Recap (six headline FACTS, big serif numbers) -> six fixes (fix / how Locus does it / measured by) -> how Locus
# handles every store (Collect, Understand, Act, Show) -> close. Every number here comes from FACTS, written by the
# finding slides that show it; never retype a number. No strengths row, no 90-day timeline, no pricing.
section("09")


def recap_slide():
    items = [
        (f"{FACTS['wrong_share']}", "Share buttons on the finder that open the wrong place"),
        (f"{FACTS['page_link_missing']}", "store pages that miss their Google listing"),
        (f"{FACTS['reviews_shown_pct']}%", "of Google's reviews are shown on the store pages"),
        (f"{FACTS['phone_diff_pct']}%", "of stores show a different phone on Google"),
        (f"{pct(FACTS['mapbox'][1] - FACTS['mapbox'][0], FACTS['mapbox'][1])}%", f"of city searches where {BRAND} misses the Maps top 3"),
        (f"{FACTS['community'][1] - FACTS['community'][0]} of {FACTS['community'][1]}", "local buying threads that never name the brand"),
    ]
    cells = "".join(f"<div class='rc'><b>{n}</b><span>{esc(t)}</span></div>" for n, t in items)
    slide("paper", kicker="09 · Plan", title=f"Where {BRAND} loses customers",
          body=f"<div class='rc-grid'>{cells}</div>", source=f"Audit findings, {DATE}")


def fixes_slide():
    rows = [
        ("Make the finder find every store", "Checks the finder's city search against the store list every week", "City searches that return a store"),
        ("Point every Google link at the right listing", "Matches each store to its verified listing, then corrects the finder's links once the brand approves", "Finder links that open the store's own listing"),
        ("Let each store page say who it is", "Corrects the page's markup and Google link, and pulls the live review count", "Pages whose link and reviews match Google"),
        ("One phone number everywhere", "Holds one approved record per store and checks every source against it", "Stores with the same phone everywhere"),
        ("Win the searches customers use", "Tracks Maps rank in every city each week and recommends listing and page changes", "Stores in Google's map box for city searches"),
        ("Be named on Reddit, Quora and in AI answers", "Finds local buying threads each week, drafts replies for the brand to approve, checks AI answers", "Threads and AI answers that name a store"),
    ]
    body = "".join(f"<tr><td class='fx-n'>{i}</td><td class='fx-f'>{esc(a)}</td><td>{esc(b)}</td><td class='fx-m'>{esc(c)}</td></tr>"
                   for i, (a, b, c) in enumerate(rows, 1))
    slide("paper", kicker="09 · Plan", title="Six fixes, each one measured",
          body=f"<table class='fx-t'><thead><tr><th></th><th>Fix</th><th>How Locus does it</th><th>Measured by</th></tr></thead><tbody>{body}</tbody></table>"
               f"<div class='m-note'>Every change to a Google listing is approved by {esc(BRAND)} first.</div>",
          source=f"Audit findings, {DATE}")


def loop_slide():
    phase = lambda n, t, items: (f"<div class='ph'><div class='ph-w'>{n}</div><div class='ph-t'>{t}</div><ul>"
                                  + "".join(f"<li>{x}</li>" for x in items) + "</ul></div>")
    cols = (phase("01", "Collect", ["Reads the finder card, the store page and the Google listing for every store, every week"])
            + phase("02", "Understand", ["Finds where they disagree", "Ranks each fix by how many customers it reaches"])
            + phase("03", "Act", ["One change per store to approve", "Nothing is written until the brand approves"])
            + phase("04", "Show", ["Before and after for every change", "In the monthly report and the live dashboard"]))
    slide("paper", kicker="09 · Plan", title="How Locus fixes every store",
          body=f"<div class='ph-grid four'>{cols}</div>", source="Locus Intelligence")


def close_slide():
    slide("cover", body=f"""
<div class="close">
  <div class="cover-logos static">{locus_lockup(64)}<span class="x">×</span>{brand_white(58)}</div>
  <h1>Make every {esc(BRAND)} store<br>easy to find</h1>
  <div class="close-url">locus-intelligence.com</div>
</div>""")


recap_slide()
fixes_slide()
loop_slide()
close_slide()

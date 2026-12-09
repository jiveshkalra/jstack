"""The data section of one deck: who the client is, what the deck covers, and every data file the parts read.

This copy drives the fake-data demo ("Northwind Home", 12 stores in 4 made-up cities). For a real audit, rewrite
this file top to bottom: keep the names build.py requires (BRAND ... LEFTOVER_NAMES), then load the audit's own
files. Every number on a slide is computed from these files by the parts, never typed by hand.
"""
# ---------------------------------------------------------------- who and when
BRAND = "Northwind Home"  # the client's name exactly as it writes it
BRAND_LOGO = None  # "assets/<brand>-logo.png": the official file (transparent PNG or SVG). None = text wordmark
DATE = "1 Dec 2026"  # the day every measurement was taken; every source line repeats it
# COVER_TITLE = "Hyperlocal Visibility Audit"            (default)
# DECK_TITLE = f"{BRAND} × Locus · Hyperlocal visibility audit"  (default; the browser tab)

# ---------------------------------------------------------------- what the deck covers
# The contents page, the section dividers and every slide label read this one list (build.py checks they agree).
CONTENTS = [
    ("01", "The audit", "What we checked, and how"),
    ("02", "Store finder", "Does it send customers to the right store"),
    ("03", "Store pages", "What each page tells customers and Google"),
    ("04", "Google listings", "How the stores are listed and kept"),
    ("05", "Store data", "Does every source agree"),
    ("06", "Local search", "Who wins the nearby search"),
    ("07", "Reddit and Quora", "What people recommend to each other"),
    ("08", "AI answers", "What ChatGPT and Gemini recommend"),
    ("09", "Plan", "Six fixes, one engine"),
]
FINDING_SECTIONS = ("02", "03", "04", "05", "06", "07", "08")  # slides here make claims: each links its proof
PLAN_SECTION = "09"  # also checked for praise words
# Regexes (case-insensitive) that must not appear in this deck: the previous client's brand, product words,
# domains and store names, from the deck you copied. Example for a deck copied from a tiles-brand deck:
# [r"<previous brand>", r"\btiles?\b", r"\bdealers?\b", r"<previous domain>"]
LEFTOVER_NAMES = [r"acme", r"\bmattress(es)?\b"]

# ---------------------------------------------------------------- the audit's data
# Store roster from the brand's own store finder (its data feed), one row per location.
ROSTER = {r["id"]: r for r in csv.DictReader(open(p("roster.csv")))}
N_STORES = len(ROSTER)
# Every listing a slide uses is proven to be the brand's store (phone matches, or name plus PIN/street).
MATCH = json.load(open(p("data", "gbp-match.json")))
assert set(MATCH) == set(ROSTER) and all(v["grade"] == "verified" for v in MATCH.values()), \
    "every store needs a verified listing; drop or re-match the rest before a slide uses them"
TESTS = jsonl("locator-tests.jsonl")  # browser checks of the finder: city searches and every store card
CARDS = {x["id"]: x for x in TESTS if x["type"] == "card"}
PAGES = {x["id"]: x for x in jsonl("store-pages.jsonl")}
MAPS = jsonl("maps.jsonl")  # non-branded searches only: a search for the brand's own name proves nothing
AI = jsonl("ai.jsonl")  # questions that do not name the brand
COMMUNITY = jsonl("community.jsonl")
SEARCH_CITIES = ["Riverton", "Eastport", "Hillcrest", "Lakemont"]

# ---------------------------------------------------------------- live links (every finding slide links its proof)
FINDER_URL = "https://www.example.com/stores"


def page_url(k):
    return f"https://www.example.com/stores/{k}"


def listing_url(k):
    """The store's own verified Google listing."""
    return f"https://maps.google.com/?cid={MATCH[k]['listing_cid']}"


def store_name(k):
    """Short store name as the finder shows it, e.g. "Old Market"."""
    return ROSTER[k]["name"].split(", ", 1)[-1]

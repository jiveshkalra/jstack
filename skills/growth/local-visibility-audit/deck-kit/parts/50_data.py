# ================================================================ 05 Store data
# Templates: (1) a dot row per group, one dot per store (.dg-row); (2) a store case: the same fields read from each
# source side by side (evidence_cols), the differing values washed in burgundy. Compare phones on the last 10 digits.
section("05")

DATA_SRC = f"{BRAND} store finder, store pages and Google Maps, {DATE}"


def phones_slide():
    groups = [("same", "The same number in both", "good"), ("diff", "A different number on Google", "bad")]
    kinds = C.defaultdict(list)
    for k in sorted(ROSTER):
        same = digits(CARDS[k]["page_phone"]) == digits(MATCH[k]["google_phone"])
        kinds["same" if same else "diff"].append(k)
    FACTS["phone_diff_pct"] = pct(len(kinds["diff"]), N_STORES)
    rows = ""
    for g, label, tone in groups:
        dots = "".join(f"<i class='{tone}' title='{esc(store_name(k))}'></i>" for k in kinds[g])
        rows += f"<div class='dg-row'><div class='dg-l'><b>{len(kinds[g])}</b><span>{label}</span></div><div class='dg-d'>{dots}</div></div>"
    ex = kinds["diff"][0]
    slide("paper", kicker="05 · Store data", title=f"{len(kinds['diff'])} stores show another phone on Google",
          body=f"<div class='dg-h'>Each dot is one store: its phone on the store page and on Google</div>{rows}",
          source=f"{N_STORES} stores; {DATA_SRC}",
          links=[(f"{store_name(ex)} page", page_url(ex)), (f"{store_name(ex)} on Google", listing_url(ex))])


def case_slide(k):
    card, g = CARDS[k], MATCH[k]
    differs = digits(card["page_phone"]) != digits(g["google_phone"])
    cols = [
        (f"{store_name(k)} store page", "evidence/page.svg",
         [("Reviews shown", str(card["reviews_on_page"]), True), ("Phone", card["page_phone"], differs)], page_url(k), ""),
        (f"{store_name(k)}'s Google listing", "evidence/listing.svg",
         [("Reviews", fmt(g["google_reviews"]), True), ("Phone", g["google_phone"], differs)], listing_url(k), ""),
    ]
    slide("paper", kicker=f"05 · Store data · {store_name(k)}, {ROSTER[k]['city']}",
          title=f"{store_name(k)}'s page shows {card['reviews_on_page']} reviews; Google has {fmt(g['google_reviews'])}",
          body=evidence_cols(cols), source=DATA_SRC)


phones_slide()
case_slide("station-square")

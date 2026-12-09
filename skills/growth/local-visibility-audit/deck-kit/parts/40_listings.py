# ================================================================ 04 Google listings
# Template: a few big numbers, each with what it means and the stores it names (.wb rows).
# No praise slides ("listings are well kept"): build.py refuses praise words in these titles.
section("04")


def website_slide():
    groups = {"own": [], "home": [], "elsewhere": []}
    for k, m in MATCH.items():
        groups[m["website_class"]].append(k)
    names = lambda ks: ", ".join(esc(store_name(k)) for k in sorted(ks))
    n_off = len(groups["home"]) + len(groups["elsewhere"])
    FACTS["website_off"] = n_off
    rows = [(len(groups["own"]), "open the store's own page", "", "good"),
            (len(groups["home"]), f"open {BRAND}'s home page", names(groups["home"]), "warn"),
            (len(groups["elsewhere"]), "open a page on another site", names(groups["elsewhere"]), "warn")]
    body = "".join(f"<div class='wb {t}'><b>{n}</b><div><span>{esc(lab)}</span><em>{nm}</em></div></div>" for n, lab, nm, t in rows)
    ex = sorted(groups["home"])[0]
    slide("paper", kicker="04 · Google listings", title=f"{n_off} website buttons skip the store page",
          body=f"<div class='wb-list'><div class='wb-h'>The “Website” button on each store's Google listing</div>{body}</div>",
          source=f"Google listings of {len(MATCH)} stores, Google Maps, {DATE}",
          links=[(f"{store_name(ex)} listing (website: home page)", listing_url(ex))])


website_slide()

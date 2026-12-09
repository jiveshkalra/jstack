# ================================================================ 02 Store finder
# Templates: (1) a test table with ✓/✗ rows next to the screenshot, (2) a proof chain: the card with its button
# outlined -> where the link lands, (3) paired bars: what the store page shows vs what Google has.
# Claims rest on what a customer sees or clicks (rendered cards, real hrefs opened in a browser), never hidden data.
section("02")


def city_search_slide():
    rows_ = [x for x in TESTS if x["type"] == "city-search"]
    fails = [x["query"] for x in rows_ if not x["store_appears"]]
    rows = ""
    for x in rows_:
        ok = x["store_appears"]
        rows += (f"<div class='cs-row{'' if ok else ' cs-bad'}'><b class='{'pv-y' if ok else 'pv-n'}'>{'✓' if ok else '✗'}</b>"
                 f"<span class='cs-q'>{esc(x['query'])}</span>"
                 f"<span class='cs-r'>{'A store is offered' if ok else '“Coming to your city soon”'}</span></div>")
    FACTS["city_search_fail"] = len(fails)
    city = fails[0]
    n_there = sum(1 for r in ROSTER.values() if r["city"] == city)
    slide("paper", kicker="02 · Store finder", title=f"Search “{city}” and the finder shows no store",
          body=f"""
<div class="cols c-7-5">
  <div>{img("evidence/finder-search.svg", "shot")}
    <div class="cap">{esc(BRAND)}'s store finder, typing “{esc(city)}”. The finder's own list has {n_there} stores there.</div></div>
  <div>
    <div class="sq-h">The same search for {len(rows_)} cities</div>
    {rows}
  </div>
</div>""", source=f"{BRAND} store finder, city search box, {DATE}",
          links=[(f"{BRAND} store finder (type {city})", FINDER_URL)])


def share_link_slide():
    wrong = [k for k, c in CARDS.items() if c["share_link"] == "wrong"]
    rows = "".join(f"<tr><td class='city'><a class='lk' href='{page_url(k)}' target='_blank'>{esc(store_name(k))} ↗</a></td>"
                   f"<td class='wash'>Another business's listing</td>"
                   f"<td><a class='lk' href='{listing_url(k)}' target='_blank'>{esc(MATCH[k]['google_title'])} ↗</a></td>"
                   f"<td>{fmt(MATCH[k]['google_reviews'])}</td></tr>" for k in wrong)
    FACTS["wrong_share"] = len(wrong)
    ex = wrong[0]
    slide("paper", kicker="02 · Store finder", title=f"{len(wrong)} Share buttons send customers to the wrong place*",
          body=f"""
<div class="cols c-6-6">
  <div><table class="mr-t sw-t"><thead><tr><th>Store card</th><th>Its Share link opens</th><th>The store's real listing</th><th>Reviews</th></tr></thead>
  <tbody>{rows}</tbody></table>
  <div class="m-note sw-note">Customers forward these links to each other.</div></div>
  <div>{proof_chain("evidence/card.svg", page_url(ex), f"The card on {esc(BRAND)}'s finder: Share",
                    "evidence/lands.svg", listing_url(ex), "Where it lands: another business.")}</div>
</div>""", source=f"* {len(CARDS)} Share links on the finder, each opened in a browser; {DATE}",
          links=[(f"{store_name(ex)} card", page_url(ex)), ("the store finder", FINDER_URL)])


def reviews_slide():
    rows = [(k, c["reviews_on_page"], MATCH[k]["google_reviews"]) for k, c in CARDS.items() if c["reviews_on_page"] is not None]
    shown, google = sum(r[1] for r in rows), sum(r[2] for r in rows)
    FACTS["reviews_shown_pct"] = pct(shown, google)
    worst = sorted(rows, key=lambda r: r[1] - r[2])[:8]
    mx = max(r[2] for r in worst)
    bars = "".join(f"<div class='rb'><span class='rb-l'>{esc(store_name(k))}</span><div class='rb-b'>"
                   f"<div><i class='g' style='width:{100 * g / mx:.1f}%'></i><b>{fmt(g)}</b></div>"
                   f"<div><i class='s' style='width:{max(100 * s / mx, 0.6):.1f}%'></i><b>{fmt(s)}</b></div></div></div>"
                   for k, s, g in worst)
    key_ = "<div class='rb-key'><span><i class='g'></i>Google</span><span><i class='s'></i>Store page</span></div>"
    ex = worst[0][0]
    slide("paper", kicker="02 · Store finder", title=f"Store pages show {pct(shown, google)}% of Google's reviews*",
          body=f"""
<div class="cols c-7-5">
  <div>{key_}{bars}
    <div class="rb-total"><span>All {len(rows)} pages that show a count</span><b>{fmt(shown)}</b><em>on the pages</em><b>{fmt(google)}</b><em>on Google</em></div></div>
  <div class="rb-pair">
    <figure>{img("evidence/page.svg", "shot")}<figcaption><b>{esc(store_name(ex))} store page</b>{CARDS[ex]['reviews_on_page']} reviews shown</figcaption></figure>
  </div>
</div>""", source=f"* {len(rows)} store pages that show a review count; the {len(worst)} with the biggest gap are charted. Google Maps, {DATE}",
          links=[(f"{store_name(ex)} store page", page_url(ex)), ("its Google listing", listing_url(ex))])


city_search_slide()
share_link_slide()
reviews_slide()

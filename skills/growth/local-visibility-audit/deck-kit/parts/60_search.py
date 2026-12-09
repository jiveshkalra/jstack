# ================================================================ 06 Local search
# Template: a rank heatmap, cities x non-branded searches, each cell green (#1-3, the map box), amber (#4-10) or
# red (lower, or not in the top 20), and each cell links the live search. Name rival brands, never directories.
section("06")

KEYWORDS = ["sofa store", "furniture showroom", "buy sofa"]


def mapbox_slide():
    head = "".join(f"<th>“{k} in &lt;city&gt;”</th>" for k in KEYWORDS)
    rows, top3, n = "", 0, 0
    for city in SEARCH_CITIES:
        row = f"<td class='city'>{esc(city)}</td>"
        for kw in KEYWORDS:
            r = next(m for m in MAPS if m["city"] == city and m["keyword"] == kw)["brand_rank"]
            n += 1
            top3 += r is not None and r <= 3
            url = "https://www.google.com/maps/search/" + f"{kw} in {city}".replace(" ", "+")
            tone = "bad" if r is None or r > 10 else ("warn" if r > 3 else "good")
            row += f"<td class='mr {tone}'><a class='lk' href='{url}' target='_blank'>{'#20+' if r is None else f'#{r}'}</a></td>"
        rows += f"<tr>{row}</tr>"
    FACTS["mapbox"] = (top3, n)
    slide("paper", kicker="06 · Local search", title=f"{BRAND} misses the Maps top 3 for {n - top3} of {n} searches*",
          body=f"""
<div class="cols c-8-4">
  <div><table class="mr-t"><thead><tr><th>City</th>{head}</tr></thead><tbody>{rows}</tbody></table>
  <div class='mr-key'><span class='good'>#1–3</span> the first results customers see <span class='warn'>#4–10</span> one scroll down <span class='bad'>#11 or lower</span> customers are unlikely to see it</div></div>
  <div class="tk-side">
    <p>Each search is for the whole city, the way a customer searches from home.</p>
  </div>
</div>""", source=f"* {n} Google Maps searches: {len(KEYWORDS)} non-branded terms in {len(SEARCH_CITIES)} cities, location set to the city, top 20, {DATE}",
          links=[(f"Maps: {KEYWORDS[0]} in {SEARCH_CITIES[0]}", "https://www.google.com/maps/search/" + f"{KEYWORDS[0]} in {SEARCH_CITIES[0]}".replace(" ", "+"))])


mapbox_slide()

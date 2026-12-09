# ================================================================ 01 The audit
# Template: the network at a glance (big numbers + one bar per city), then what was checked (one row per source).
# Not a finding section: no proof links required. Write FACTS for any number the recap repeats.
section("01")


def network_slide():
    by_city = C.Counter(r["city"] for r in ROSTER.values())
    order = sorted(by_city.items(), key=lambda kv: (-kv[1], kv[0]))
    mx = order[0][1]
    bars = "".join(
        f'<div class="hb"><span class="hb-l">{esc(c)}</span><span class="hb-t"><i style="width:{100 * v / mx:.1f}%"></i></span>'
        f'<span class="hb-v">{v}</span></div>' for c, v in order)
    FACTS["stores"] = N_STORES
    slide("paper", kicker="01 · The audit", title=f"{N_STORES} stores in {len(by_city)} cities",
          body=f"""
<div class="cols c-4-8">
  <div class="stat-stack">
    <div class="stat"><b>{N_STORES}</b><span>stores on {esc(BRAND)}'s own store finder</span></div>
    <div class="stat"><b>{len(by_city)}</b><span>cities, as the finder groups them</span></div>
  </div>
  <div class="panel sm">
    <div class="panel-h">Stores per city on the finder</div>
    <div class="hb-2">{bars}</div>
  </div>
</div>""", source=f"{BRAND} store finder, {DATE}")


def checked_slide():
    rows = [
        (N_STORES, "stores", "Every store on the finder: name, phone, address, Google link, directions button"),
        (len(PAGES), "store pages", "One page per store on the brand's own site"),
        (len(MATCH), "Google listings", "Every store's own listing, matched by phone, or by name and address"),
        (len(MAPS), "searches", f"Non-branded Google Maps searches in {len(SEARCH_CITIES)} cities"),
        (len(AI), "AI answers", f"{len(AI) // 2} questions asked to ChatGPT and to Gemini"),
    ]
    body = "".join(f"<div class='cr'><b>{n}</b><span class='cr-t'>{esc(t)}</span><span class='cr-d'>{esc(d)}</span></div>"
                   for n, t, d in rows)
    slide("paper", kicker="01 · The audit", title=f"Audited the way a customer sees {BRAND}",
          body=f"<div class='cr-list'>{body}</div>", source=f"{BRAND} website, Google Maps, ChatGPT, Gemini; {DATE}")


network_slide()
checked_slide()

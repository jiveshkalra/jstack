# ================================================================ 03 Store pages
# Template: named lists with a big count each (.pl-row), a dot grid (one dot per page), screenshots on the right.
# Judge the brand's own page system, not a single dealer's own site. Count pages by unique store id.
section("03")


def pages_slide():
    groups = {"right": [], "wrong": [], "none": []}
    for k, pg in sorted(PAGES.items()):
        groups[pg["google_link"]].append(k)
    wrong, none, right = groups["wrong"], groups["none"], groups["right"]
    FACTS["page_link_missing"] = len(wrong) + len(none)

    def names(ks):
        return " · ".join(f"<a class='lk' href='{page_url(k)}' target='_blank'>{esc(store_name(k))}</a>" for k in ks)

    def dots(ks, tone):
        return "".join(f"<i class='{tone}' title='{esc(store_name(k))}'></i>" for k in ks)
    grid = f"<div class='dotgrid'>{dots(wrong, 'bad')}{dots(none, 'warn')}{dots(right, 'good')}</div>"
    slide("paper", kicker="03 · Store pages", title=f"{len(wrong) + len(none)} of {len(PAGES)} store pages miss their Google listing",
          body=f"""
<div class="cols c-7-5">
  <div>
    <div class='pl-row'><div class='pl-n bad'>{len(wrong)}</div><div><b>link another store's listing</b><p>{names(wrong)}</p></div></div>
    <div class='pl-row'><div class='pl-n warn'>{len(none)}</div><div><b>have no link to Google at all</b><p>{names(none)}</p></div></div>
    <div class='pl-row'><div class='pl-n good'>{len(right)}</div><div><b>link the right listing</b></div></div>
    {grid}
  </div>
  <div class='pl-ev'>
    <figure>{img("evidence/page.svg", "shot")}<figcaption><b>{esc(store_name(none[0]))} page</b>No rating, no reviews, no Google link</figcaption></figure>
  </div>
</div>""", source=f"{len(PAGES)} store pages on the brand's site, {DATE}",
          links=[(f"{store_name(none[0])} page", page_url(none[0])), (f"{store_name(wrong[0])} page", page_url(wrong[0]))])


pages_slide()

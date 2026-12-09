# ================================================================ 07 Reddit and Quora
# Template: local "where do I buy" threads (the honest denominator) with who gets recommended, and a screenshot of
# one thread. Threads found by searching the brand's name are biased: use them only for complaint proof, never a share.
# A section built only when its data exists must also leave CONTENTS when it is skipped (build.py checks).
section("07")


def community_slide():
    rows = ""
    for x in COMMUNITY:
        named = x["brand_named"]
        rows += (f"<tr><td class='city'><a class='lk' href='{esc(x['url'])}' target='_blank'>{esc(x['title'])}</a>"
                 f"<small>{esc(x['where'])} · {esc(x['date'])}</small></td>"
                 f"<td class='cm-top'>{esc(x['top_recommendation'])}</td>"
                 f"<td class='cm-sc {'good' if named else 'bad'}'>{'Named' if named else 'Not named'}</td></tr>")
    named = sum(1 for x in COMMUNITY if x["brand_named"])
    FACTS["community"] = (named, len(COMMUNITY))
    lead = COMMUNITY[0]
    side = (f"<div class='pl-ev'><figure><a href='{esc(lead['url'])}' target='_blank'>{img(lead['screenshot'], 'cm-side')}</a>"
            f"<figcaption><b>{esc(lead['where'])}: “{esc(lead['title'])}”</b>"
            f"<a class='lk' href='{esc(lead['url'])}' target='_blank'>Open the thread ↗</a></figcaption></figure></div>")
    slide("paper", kicker="07 · Reddit and Quora", title=f"Locals asking where to buy rarely hear {BRAND}*",
          body=(f"<div class='cols c-8-4'><table class='mr-t cm-t'><thead><tr><th>Where to buy</th>"
                f"<th>Most recommended</th><th>{esc(BRAND)}</th></tr></thead><tbody>{rows}</tbody></table>{side}</div>"),
          source=f"* {len(COMMUNITY)} threads where someone asks where to buy, read {DATE}",
          links=[(f"{x['where']}: {x['title'][:34]}", x["url"]) for x in COMMUNITY[:2]])


community_slide()

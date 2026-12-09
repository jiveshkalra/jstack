# Appendix: every search, question and listing the audit's numbers come from. Kicker "Appendix" (not numbered).


def appendix_searches():
    maps = "".join(f"<li>“{k} in &lt;city&gt;”</li>" for k in KEYWORDS)
    ai = "".join(f"<li>{esc(q)}</li>" for q in sorted({x['prompt'] for x in AI}))
    slide("paper", kicker="Appendix", title="Searches and questions we ran",
          body=f"""<div class='apx'>
<div><h4>Google Maps · {len(MAPS)} searches</h4><ul>{maps}</ul><p>in {', '.join(SEARCH_CITIES)}; top 20 results</p></div>
<div><h4>AI answers · {len(AI)} answers</h4><ul>{ai}</ul><p>each asked to ChatGPT and Gemini</p></div>
</div>""", source=f"All run on {DATE}")


def appendix_listings():
    by_city = C.defaultdict(list)
    for k, r in ROSTER.items():
        by_city[r["city"]].append(store_name(k))
    lis = "".join(f"<li><b>{esc(c)}</b> {esc(', '.join(sorted(n)))}</li>"
                  for c, n in sorted(by_city.items(), key=lambda kv: (-len(kv[1]), kv[0])))
    slide("paper", kicker="Appendix", title="Google listings we checked",
          body=f"<ul class='apx-c'>{lis}</ul>",
          source=f"All {len(MATCH)} stores, each matched to its own Google listing by phone, or by name and address; {DATE}")


appendix_searches()
appendix_listings()

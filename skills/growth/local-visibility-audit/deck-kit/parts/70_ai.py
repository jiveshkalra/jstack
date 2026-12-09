# ================================================================ 08 AI answers
# Template: one row per local question; per engine, one dot per store in that city, filled when the answer names it.
# Leave out questions that name the brand: they always return it.
section("08")


def ai_stores_slide():
    rows = ""
    named = 0
    total = 0
    for city in SEARCH_CITIES:
        n_city = sum(1 for r in ROSTER.values() if r["city"] == city)
        q = next(x for x in AI if x["city"] == city)["prompt"]
        out = f"<div class='as-row'><span class='as-q'>{esc(q)}</span>"
        for e in ("chatgpt", "gemini"):
            got = next(x for x in AI if x["city"] == city and x["engine"] == e)["stores_named"]
            named += got
            total += n_city
            dots = "".join(f"<i class='{'on' if i < got else ''}'></i>" for i in range(n_city))
            out += f"<div class='as-d'><div class='as-dots'>{dots}</div><em>{got} of {n_city}</em></div>"
        rows += out + "</div>"
    FACTS["ai_named"] = (named, total)
    head = (f"<div class='as-row as-head'><span></span><span class='ai-lh'>{ad_logo('openai', 36)}ChatGPT</span>"
            f"<span class='ai-lh'>{ad_logo('googlegemini', 30)}Gemini</span></div>")
    q0 = AI[0]["prompt"]
    slide("paper", kicker="08 · AI answers", title=f"AI names few of {BRAND}'s stores*",
          body=f"<div class='as'>{head}{rows}</div><div class='as-key'><span><i class='on'></i>Store named</span><span><i></i>Store in that city, not named</span></div>",
          source=f"* {len(SEARCH_CITIES)} city questions to ChatGPT and Gemini; a dot is one {BRAND} store in that city, {DATE}",
          links=[(f"Ask ChatGPT: {q0}", chatgpt_url(q0)), ("Gemini", "https://gemini.google.com/app")])


ai_stores_slide()

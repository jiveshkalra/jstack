# Brief: Somany local rankings and AI-answer checks via DataForSEO

Role: read and follow ~/.claude/agents/scout.md (read-only research; you write only inside ~/Downloads/somany-audit/).

## Why
We are pitching Locus (local SEO, Google profiles, AI-search visibility) to Somany Ceramics, an
Indian tiles and bathware brand with about 2,600 stores. The deck shows where Somany stores appear
in local Google results and whether ChatGPT and Gemini recommend Somany. Every check below was
chosen to be shown in the deck; run exactly these, nothing more.

## Hard budget: US$0.80 total, approved by Jivesh
- Every DataForSEO response has a `cost` field. Keep a running total in
  `~/Downloads/somany-audit/data/dfs-spend.jsonl` (one line per call: endpoint, keyword, cost).
- First make ONE call of each endpoint type, read its real cost, and project the total. If the
  projection is over $0.80, drop rows from the bottom of each list until it fits, and say so.
- Stop immediately when the running total would pass $0.80. No retries of a call that returned a
  billed result. No other endpoints.

## Credentials (never print them)
Login and password are in Google Secret Manager, project `geoclarity`, secrets
`locus-keywords-workers-dataforseo-login` and `locus-keywords-workers-dataforseo-password`. Pass
them process-to-process only, for example:
`DFS_LOGIN="$(gcloud secrets versions access latest --secret=... --project geoclarity)" DFS_PASSWORD="$(...)" python3 -I script.py`
and read them from `os.environ` inside the script. Never echo, log, or write them; never put them in
a file. Keep your scripts in ~/Downloads/somany-audit/scripts/. API base:
https://api.dataforseo.com, Basic auth. Use live endpoints (results now). Endpoint names as used in
our code: /v3/serp/google/maps/live/advanced, /v3/serp/google/organic/live/advanced,
/v3/ai_optimization/chat_gpt/llm_scraper/live/advanced,
/v3/ai_optimization/gemini/llm_scraper/live/advanced. Check the live docs
(https://docs.dataforseo.com/v3/) for request fields; language_code "en", device "desktop" for SERP.

## Cities (name, coordinate for Maps)
Noida 28.5355,77.3910 · Mumbai (Andheri East) 19.1136,72.8697 · Bengaluru 12.9716,77.5946 ·
Hyderabad (Madhapur) 17.4483,78.3915 · Pune 18.5204,73.8567 · Chennai 13.0827,80.2707 ·
Lucknow 26.8467,80.9462 · Kochi 9.9312,76.2673

## A. Google Maps local results: 4 keywords x 8 cities = 32 calls
Keywords: "tiles showroom", "bathroom fittings showroom", "vitrified tiles dealer", "somany tiles".
Use `location_coordinate` "<lat>,<lng>,14z" (zoom 14), depth 20.
For each call save raw JSON to `~/Downloads/somany-audit/data/serp/maps-<city>-<kw-slug>.json` and
record in `data/maps.jsonl`: city, keyword, the top 20 business titles with rank, rating,
reviews_count, category, domain; and derived: `somany_positions` (titles or domains containing
"somany"), `somany_in_top3`, `brand_counts` (count of results whose title has Kajaria, Somany,
Orientbell, Johnson, AGL, Nitco, Simpolo, Varmora, Jaquar, Hindware, Cera).

## B. Google organic: 2 keywords x 8 cities = 16 calls
Keywords: "tiles showroom in <city>" and "somany tiles dealer in <city>", `location_name` for the
city (look up the exact DataForSEO location name, for example "Hyderabad,Telangana,India"), depth 10.
Save raw JSON to `data/serp/organic-<city>-<kw-slug>.json`; record in `data/organic.jsonl`: the
organic top 10 (rank, domain, title), whether a local pack appears and its members, whether an AI
Overview appears and which domains it cites, and positions of somanyceramics.com,
dealers.somanyceramics.com, *.grexa.site, justdial.com, indiamart.com, and kajariaceramics.com.

## C. AI answers: 8 prompts x 2 engines (ChatGPT, Gemini) = 16 calls
1. Which are the best tile brands in India?
2. Best place to buy floor tiles in Hyderabad
3. Best tiles showroom in Bengaluru
4. Where can I buy good vitrified tiles in Lucknow?
5. Best bathroom fittings brand in India for a new home
6. Somany vs Kajaria tiles: which should I choose?
7. Is there a Somany tiles showroom near Andheri East, Mumbai?
8. Recommend a tiles and sanitaryware showroom in Kochi
Location India, language English. Save raw JSON to `data/ai/<engine>-<n>.json`; record in
`data/ai.jsonl`: engine, prompt, full answer text (markdown), `somany_mentioned`, `somany_rank`
(order among brands named, 1 = first), `brands_named` in order, any specific Somany store named
(name and whether it is real per ~/Downloads/somany-audit/roster.csv), and cited source URLs.

## Finish
Write `~/Downloads/somany-audit/data/dfs-summary.md` with three small tables (A, B, C) and the
total spend. Reply with the total spend, the 6 most striking results (each with the file it came
from), and anything skipped and why.

# Brief: <Brand> Google listings, local rankings and AI answers via DataForSEO

Role: read-only scout that handles credentials and spend (Claude Sonnet). Write only inside <audit>/.

Goal: measured Google-listing data for every store (or the sample), plus Maps, organic and AI-answer results chosen
for the deck.
Done when: data/gbp-dfs.jsonl, data/gbp-match.json, data/maps.jsonl, data/organic.jsonl, data/ai.jsonl and
data/dfs-summary.md exist, and total spend in data/dfs-spend.jsonl is at or under the lane cap.

## Why
We are auditing <Brand>, <category>, <N> stores (<format: company-run / franchise / dealers>), for Locus
Intelligence. The network is in <audit>/roster.csv (id, name, city, state, pin, phone, address, place_id, cid...),
taken from <locator URL>. Every check below goes on a slide; run exactly these, nothing more.

## Hard budget: US$<lane cap> for this lane (audit cap usually US$1)
- Real costs from past audits: my_business_info about $0.0054 per call; reviews task_post about $0.02 per batch of
  10 listings; Maps SERP $0.002; organic SERP $0.004; ChatGPT/Gemini llm_scraper $0.004. A 57-store audit (every listing
  with reviews, plus Maps, organic and AI checks in 8 cities) cost $0.87 in total. A failed lookup (no listing found) is still billed.
- `scripts/dfs.py` (SERP and AI) and `scripts/gbp_dfs.py` (listings) in the skill log every call to
  data/dfs-spend.jsonl and refuse a call that would pass the cap (AUDIT_DIR and DFS_CAP env). Copy them into
  <audit>/scripts/ and adapt only inputs and output fields.
- Make ONE call of each endpoint first, read its real `cost`, project the total; over the cap: drop rows from the
  bottom of each list and say so. Never retry a billed result.

## Credentials (never print them)
Pass them process to process from your secret store, read them from `os.environ` inside the script, never echo, log
or write them. Locus team: Google Secret Manager secrets `locus-keywords-workers-dataforseo-login` and
`...-password` (ask the operator for the project):
`DFS_LOGIN="$(gcloud secrets versions access latest --secret=... --project ...)" DFS_PASSWORD="$(...)" python3 -I scripts/<x>.py`.
API base https://api.dataforseo.com, Basic auth, live endpoints: /v3/business_data/google/my_business_info/live,
/v3/business_data/google/reviews/task_post, /v3/serp/google/maps/live/advanced, /v3/serp/google/organic/live/advanced,
/v3/ai_optimization/chat_gpt/llm_scraper/live/advanced, /v3/ai_optimization/gemini/llm_scraper/live/advanced.
Check https://docs.dataforseo.com/v3/ for request fields; language_code "en", device "desktop" for SERP.

## A. Every store's Google listing
1. Stores with a `cid`: my_business_info with keyword `cid:<cid>`. Then reviews task_post (newest 10, batches),
   collect, build (`gbp_dfs.py` modes probe, info, post, collect, build). Keep place_id, address, title, phone,
   category, rating, votes_count, total_photos, is_claimed, work_time, url.
2. Stores without a cid: one Maps SERP call each (`"<Brand> <area> <city>"` at the roster lat,lng, 15z, depth 10) to
   find the listing; then info by its cid.
3. Place IDs the locator shares between stores, or that look odd: resolve each with `place_id:<id>` and record which
   business it really is (title, address, phone).
4. Match every listing to its store: **verified** when the phone matches the roster phone (last 10 digits), or the
   name contains the brand and the PIN or street matches. Write data/gbp-match.json:
   `{id: {"grade": "verified"|"unverified"|"not_found", "why": ...}}` (`gbp_match.py` in the skill). The deck reads
   only verified rows. Also per store: locator place_id equals the listing's (yes/no/blank), locator rating and
   reviews vs Google's, locator phone vs Google phone, website (store's own page, home page, elsewhere), hours present.

## B. Google Maps from the city: <k> non-branded keywords x 8 cities
Non-branded only: "<category> store", "<category> shop", "<category> showroom", "buy <category>" (a search for the
brand's own name ranks the brand first and proves nothing). `location_name` = the city (look up the exact DataForSEO
name), depth 20: is any store in Google's map box (top 3) and the Maps top 10? Raw JSON to
data/serp/mapscity-<city>-<kw>.json.

## C. Google Maps next to a store: <k> keywords x 8 cities
At one store per city: location_coordinate "<lat>,<lng>,14z", depth 20. Raw to data/serp/maps-<city>-<kw>.json;
data/maps.jsonl: city, keyword, top 20 (rank, title, rating, reviews_count, category, domain, phone, address, cid);
`brand_positions` (title or domain contains the brand), `brand_in_top3`, whether the nearby store appears and at
what rank, `brand_counts` for <rival brands>.

## D. Google organic: <k> keywords x 8 cities
"<category> store in <city>" (and product terms); `location_name` = city, depth 10. Raw to
data/serp/organic-<city>-<kw>.json; data/organic.jsonl: top 10 (rank, domain, url, title), local pack members, AI
Overview present and its cited domains, positions of the brand's domain (and whether the URL is a store page),
rival brands' domains, directories. On slides, rival brands are the competitors; directories are never named.

## E. AI answers: 8 prompts x ChatGPT and Gemini
None names the brand (a question that names it always returns it). Mix: best <category> brands in the country;
where to try/buy <category> in a store in <city> (4-5 audit cities); a store near <neighbourhood>, <city>; best
value <category> brand. Location <country>, language English. Raw to data/ai/<engine>-<n>.json; data/ai.jsonl:
engine, prompt, full answer, `brand_mentioned`, `brand_rank` among brands named (skip generic entries),
`brands_named` in order, specific stores named and whether each is the brand's store (check roster.csv), cited URLs.
Some answers come back empty ("No Search Results") but are billed: record them, do not retry.

## Finish
data/dfs-summary.md with small tables for A-E and the total spend. Reply with total spend, the 8 most striking
results (each with its file), and anything skipped and why. No essays.

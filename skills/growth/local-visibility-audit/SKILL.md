---
name: local-visibility-audit
description: 'Use when Jivesh asks for a local SEO, GBP, NAP or AI-visibility audit of a multi-location brand, or a pitch deck from one.'
---

# Local visibility audit of a multi-location brand

The output is a pitch or review deck that says: "We audited you end to end. This is exactly what is
wrong, this is what we recommend, and this is how Locus does it." Every number in it is measured,
every claim has a screenshot or a data file behind it, and the deck has almost no prose.

Worked example: the Somany Ceramics audit, November 2026, in `references/somany-2026-11/`
(the briefs that were sent to each scout). Copy those briefs and change the brand, URLs and cities.

## Rules (from Jivesh)

- **Sit on it first.** Understand the brand before measuring it: what they sell, their scale, how
  the dealer or store network is grouped (formats, franchise vs dealer vs company store), and how
  they describe it themselves. Confirm his first impressions with data; never repeat them as fact.
- **Cheapest source that is true.** Order: the brand's own website and its locator API (free) →
  Ego browser scouts on Google and Maps (free) → DataForSEO (paid, capped).
- **DataForSEO only for what the browser cannot do well:** local and organic rankings across cities,
  and AI-answer checks (ChatGPT, Gemini). Budget is set per audit (Somany: US$1 total, scouts
  capped at $0.80). Make one call per endpoint first, read the real `cost`, project, then run.
- **Only run checks you will show.** Pick the keywords, cities and prompts before spending, each one
  chosen because it will appear on a slide. Never run 20 keywords to show 5.
- **Consistent, not bulk.** A fixed sample with the same fields for every location, so it can be shown
  as numbers and charts. Stratify: every company-owned store, a few of every franchise format, a few
  plain dealers, spread across states.
- **Screenshot everything.** Every Google listing, every PageSpeed run, every mismatch, every SERP or
  AI answer we may quote. Store under `evidence/<area>/` with the location id in the file name.
- **Judge the brand's own system, not one-offs.** The store-page findings are about the brand's
  official store-page domain (coverage, speed, schema, NAP agreement). A single dealer's own site
  (Grexa, UENI and similar) is a one-off, not a finding (Jivesh, Somany 2026-11). Count store pages by
  unique store id: sitemaps repeat URLs (Somany listed 125 stores as 154 URLs).
- **Read only.** Scouts never sign in, claim, edit, review or suggest edits on a listing.
- **Use cheap models for scouting.** Codex `gpt-6-luna` (medium) for browser and research scouts;
  Claude Sonnet for the DataForSEO lane because it handles credentials and spend. Run them in
  parallel through `delegate_task`; each scout gets its own Ego task space and output file.

## Rules from Sleepycat (Jivesh, 2026-12-07)

- **Non-branded searches only.** A search for the brand's own name ("sleepycat", "sleepycat store in
  <city>") always ranks the brand first and proves nothing. Measure the searches a new customer makes:
  "<category> store / shop / showroom / near me / buy <category> in <city>", plus product terms.
- **Local SEO first, the website second.** The core question is: does a location appear in Google's
  map box and the Maps top 10 for those searches? Measure it both from the city (Google search with
  `location_name` = city: the map box) and next to each location (Maps at the store's coordinate).
  Whether the website ranks is a side note.
- **Claims rest on what a customer sees or clicks.** A finder's page source often carries hidden data
  (store lists, place IDs, phones) that no button uses. Read the rendered cards (button hrefs, printed
  phone) and open each link in a browser before claiming where it goes. Sleepycat: the hidden list
  gave "79% wrong phones"; the cards customers see gave 39%.
- **Every finding slide carries its proof.** A proof chain (the card with the button outlined → the
  link → where it lands, as screenshots) and clickable links: each named store or page links to the
  live page, and a "Check it yourself" row links the searches and tools. `deck/build.py` refuses to
  build a finding slide without links.
- **Problems, not praise.** Finding slides state what to fix. No "X is solid, but…" titles, and no
  numbers that do not lead to an action (e.g. share of unique words on a page). No praise slides at all ("listings are well kept", "AI
  already names you"), even when the data is real: `deck/build.py` refuses finding titles with praise words.

## Steps

1. **Map the network (you, 10 minutes, free).**
   - Fetch the brand's store locator. Find its data feed in the page's network requests (Ego:
     `performance.getEntriesByType("resource")`); Somany's was `/api/dealers/<category>`. Save the
     full roster as `roster.csv` (code, name, format, category, city, state, PIN, phone, address).
   - Fetch the store-page domain's `sitemap.xml` and count store pages (`.../home` URLs at Somany).
   - From the roster alone, note data hygiene: duplicate state spellings, non-mobile phones,
     personal email domains, locator page vs feed disagreements (Somany: 5 experience centres on
     the page, 16 in the feed).
2. **Build the sample.** `sample_all.csv`, split into two halves for two GBP scouts. Mark which
   sample stores have a store page.
3. **Launch the scouts in parallel** (briefs in `references/somany-2026-11/`):
   - `BRIEF-gbp.md` ×2: Google Maps listing per sampled store: found, name pattern, category,
     rating, reviews, newest review age, owner replies in the newest 5, photos, website link and its
     kind, phone and address vs roster, hours, status, posts, products, services, Q&A, attributes,
     "Claim this business" visible, duplicates. One screenshot each, plus a detail screenshot of
     anything striking.
   - `BRIEF-nap.md`: NAP consistency across three sources per store: locator feed, the brand's
     store page (and flagship pages), the Google listing. Name, phone, address, PIN, hours, where
     the Google website button goes, whether the store page links to the right listing. Side-by-side
     screenshots of every mismatch. Toll-free numbers count as "central number", not a mismatch.
   - `BRIEF-microsites.md`: crawl every official store page (title, meta, H1, canonical, noindex,
     JSON-LD LocalBusiness fields, NAP on page, map, reviews, word count, alt text), find
     third-party store sites (grexa.site, business.site, wixsite and similar), and run Google
     PageSpeed Insights in the Ego browser (pagespeed.web.dev; the API is rate-limited without a
     key) on the brand home, locator, flagship store pages, sample store pages, third-party sites
     and one competitor store page, with score screenshots.
   - `BRIEF-research.md`: the business: brands, revenue, capacity, distribution as they describe it,
     management quotes on digital and retail, competitors' size and how competitors run store pages.
     Every fact with source and date.
   - `BRIEF-dataforseo.md`: Maps results (6 non-branded keywords × 8 cities, at a store, zoom 14,
     depth 20), Google search with the city as location (4 non-branded keywords × 8 cities: map box,
     top 10, AI Overview), AI answers (8 prompts × ChatGPT and Gemini).
     Credentials pass process-to-process from Secret Manager; never printed. Spend log per call.
4. **Check lanes every 40 minutes** with a `schedule_task` interval timer; switch it off when done.
5. **Verify before using.** Open a sample of each scout's screenshots and re-check 2–3 records
   yourself before a number goes on a slide. Numbers come from the data files through the deck's
   build script, never typed by hand.
6. **Build the deck** (see below), render, look at every page, fix, export the PDF.

## The deck

- One `deck/build.py` reads the data files and writes `deck/index.html`: 1920×1080 slides, one
  finding per slide, the headline is the finding in one sentence, the rest is a visual (SVG chart,
  dot grid, heatmap, screenshot pair). A small source line on every data slide.
- Structure: cover (Locus Intelligence × brand logo on burgundy `#4a0e1a`) → contents → the brand
  today → method and sample → store pages → Google profiles → store data consistency → local search
  → how AI is changing local discovery (and that Locus tracks every AI platform) → AI answers →
  scorecard → recommendations → how Locus helps (collect, understand, act and track, show) → plan
  and pilot → close (brand only, no pricing unless asked).
- Measured data only. No revenue, investor-presentation or annual-report slides, quotes or callouts:
  the client knows its own business (Jivesh, Somany 2026-11). A number they report may appear as a
  plain bar label, without naming the document.
- Source lines are one short phrase ("Google Maps, 27 Nov 2026"); method detail stays in the data files.
- Name competitors when the data shows them winning (Jivesh's default, Somany 2026-11).
- As little text as possible: no paragraphs, no essays. If a slide needs explaining, the visual is
  wrong.
- Review rounds happen in the HTML (`deck/index.html`); never open the PDF for him during review.
  Export the PDF once, at the end. When he wants to compare looks, put both versions of the slide
  in the HTML one after the other, labelled Version A and B, and delete the loser after his pick.
- PDF: headless Chrome `--print-to-pdf` with `@page { size: 1920px 1080px; margin: 0 }`; one slide
  per page. Open the PDF yourself and check every page before handing it over.

## Lessons from Somany (2026-11)

- Google hides review details from signed-out browsers. Scouts collect the listing URL, name,
  phone, website and screenshot; review freshness, owner replies, photos and claim status come
  from DataForSEO `my_business_info/live` plus `reviews` (task_post), about $0.006 per listing.
  The listing id (cid) is the second hex in the Maps URL (`0x...:0x<cid>`).
- Store pages often embed the brand's dealer code (`store_code`); match pages to the locator by it.
- Check structured data as microdata too, not only JSON-LD.
- Every slide carries the deck's argument. A narrow check that passes (schema fields exist) is
  never a slide verdict like "built right"; it was wrong at Somany because the same pages were
  copied, unlinked and slow (Jivesh, 2026-11-27). On store pages, also measure: share of sentences
  copied across pages, identical titles and descriptions, links from the brand's locator, opening
  hours in the markup, and what the first screen shows.
- Frame template store pages as "not personalised", not "copies": chart, per page section, how many
  pages carry that store's own content (photos, products, about text, hours, services) and lead with
  the share of words about the store (Somany: 1 in 5; `scripts/personalisation.py`). Speed is "slow",
  phone and computer side by side, with one line on why it hurts local ranking (Jivesh, 2026-11-27).
- Every listing a slide uses must be proven to be the brand's store: phone matches the locator, or
  name plus PIN. Write the grades to `data/gbp-match.json` (`scripts/gbp_match.py`) and have the deck
  read only `verified` rows. Somany: 7 of 52 failed, including a non-store and a pump company.
- AI checks: leave out questions that name the brand; they always return it.
- Sample results as percentages, with the sample size only in the source line. Speed is the phone
  score only. Rival brands, not directories, are the competitors on a search slide.
- Back each data-consistency slide with cropped, outlined screenshots of the exact values in each
  source, and add an appendix listing every search, question and listing checked.
- Verify every scout number yourself before a slide uses it; two of ten failed the inspector here.
- "X of Y" only where a chart shows the count (dots, bars, a table you can count). A standalone big
  number like "5 of 51" or "6 of 8" reads as random text: say it in plain words instead ("most cities",
  "never first") (Jivesh, 2026-11-27).
- Before a slide claims a listing belongs to another brand, match it by phone and address, not by name;
  say what the customer sees ("Somany's store details lead to a Kajaria listing").
- Stay inside the deck palette (ink, burgundy, status green/amber/red). New accent colours (mustard,
  blue pills) read as off; mark a differing value with a burgundy wash and a "≠", not a new colour.
- Sample sizes go in a starred footnote, never in headers or body. Compare like with like (leave the
  brand's own Experience Centres out of dealer comparisons). Prefer a story the client can act on: a
  brand search where Somany ranks low beats a generic search where it never appears.
- Slides: titles of about 8 words, one point; a visual (dot chart, checklist, table) instead of
  stat grids; no gradients, no coloured-stripe cards.

## Cost record

Write the real DataForSEO spend (from the response `cost` fields) and the number of scout lanes in
the audit folder's `README.md`, so the next audit can be budgeted from real numbers.

- **Labels and recap stay in sync by construction (27 Nov, Somany).** Contents page and section dividers read one `CONTENTS` list; every slide label is `NN · Section name` (store-case slides may add ` · store, city`) and the build fails on drift. Each slide writes its headline figure into `FACTS`; the plan recap reads only `FACTS`, never retyped numbers.
- **Plan section pattern (27 Nov, Somany; built after the old plan slides were called kiddish):** recap of six headline figures, all big serif numbers (no icon rows, no page refs) → six fixes as a table (fix / how Locus does it / measured by) → one real store from the audit taken through Collect, Understand, Act, Show, where the "after" is what gets measured, never an invented result. No strengths row, no generic loop circle, no 90-day timeline.

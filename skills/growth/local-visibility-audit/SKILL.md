---
name: local-visibility-audit
description: 'Use when Jivesh asks for a local SEO, GBP, NAP or AI-visibility audit of a multi-location brand, or a pitch deck from one ("deck for <client>").'
---

# Local visibility audit of a multi-location brand

The output is a pitch or review deck that says: "We audited you end to end. This is exactly what is
wrong, this is what we recommend, and this is how Locus does it." Every number in it is measured,
every claim has a screenshot or a data file behind it, and the deck has almost no prose.

What is here:
- `deck-kit/`: the deck engine (build.py, render.py, share.py, pdf.sh, shoot.py), template parts and a
  fake-data demo. Start every deck from it (see "Deck kit").
- `references/briefs/`: one brief per scout lane, with `<placeholders>`. Copy, fill in, send.
- `scripts/`: `dfs_run.py` (the only way to run a DataForSEO step: loads the login from a private env
  file, enforces the US$1 per-audit cap), `dfs.py` and `gbp_dfs.py` (calls with a spend ledger), `gbp_match.py`
  (listing match grades), `personalisation.py` (how much of each store page is about that store).

Past audits (described generically here; the client folders stay private, outside this repo): a tiles
brand with about 2,600 dealers (Nov 2026, a stratified sample), a second tiles brand with 1,418 stores
(Dec 2026), and a mattress brand with 57 company-run studios (Dec 2026, the whole network).

## Rules (from Jivesh)

- **Sit on it first.** Understand the brand before measuring it: what they sell, their scale, how
  the dealer or store network is grouped (formats, franchise vs dealer vs company store), and how
  they describe it themselves. Confirm his first impressions with data; never repeat them as fact.
- **Cheapest source that is true.** Order: the brand's own website and its locator API (free) →
  Ego browser scouts on Google and Maps (free) → DataForSEO (paid, capped).
- **DataForSEO only for what the browser cannot do well:** local and organic rankings across cities,
  review details, and AI-answer checks (ChatGPT, Gemini). Budget is set per audit (usually US$1 total,
  the DataForSEO lane capped at $0.80-0.95). Make one call per endpoint first, read the real `cost`,
  project, then run.
- **Only run checks you will show.** Pick the keywords, cities and prompts before spending, each one
  chosen because it will appear on a slide. Never run 20 keywords to show 5.
- **Consistent, not bulk.** A fixed sample with the same fields for every location, so it can be shown
  as numbers and charts. Stratify: every company-owned store, a few of every franchise format, a few
  plain dealers, spread across states. A network under about 100 company stores: check every one.
- **Screenshot everything.** Every Google listing, every PageSpeed run, every mismatch, every SERP or
  AI answer we may quote. Store under `evidence/<area>/` with the location id in the file name.
- **Judge the brand's own system, not one-offs.** The store-page findings are about the brand's
  official store-page domain (coverage, speed, schema, NAP agreement). A single dealer's own site
  (Grexa, UENI and similar) is a one-off, not a finding. Count store pages by unique store id:
  sitemaps repeat URLs (the first tiles brand listed 125 stores as 154 URLs).
- **Read only.** Scouts never sign in, claim, edit, review or suggest edits on a listing.
- **Use cheap models for scouting.** Claude Sonnet (or Codex `gpt-6-luna`, medium, when its browser
  sandbox starts) for browser and research scouts; Claude Sonnet for the DataForSEO lane because it
  handles credentials and spend. Run them in parallel through `delegate_task`; each scout gets its own
  Ego task space and output file.

## Rules from the mattress-brand audit (Jivesh, 2026-12-07)

- **Non-branded searches only.** A search for the brand's own name ("<brand>", "<brand> store in
  <city>") always ranks the brand first and proves nothing. Measure the searches a new customer makes:
  "<category> store / shop / showroom / near me / buy <category> in <city>", plus product terms.
- **Local SEO first, the website second.** The core question is: does a location appear in Google's
  map box and the Maps top 10 for those searches? Measure it both from the city (location = city: the
  map box) and next to each location (Maps at the store's coordinate). Whether the website ranks is a
  side note.
- **Claims rest on what a customer sees or clicks.** A finder's page source often carries hidden data
  (store lists, place IDs, phones) that no button uses. Read the rendered cards (button hrefs, printed
  phone) and open each link in a browser before claiming where it goes. The hidden list gave "79% wrong
  phones"; the cards customers see gave 39%.
- **Every finding slide carries its proof.** A proof chain (the card with the button outlined → the
  link → where it lands, as screenshots) and clickable links: each named store or page links to the
  live page, and a "Check it yourself" row links the searches and tools. `deck-kit/build.py` refuses
  to build a finding slide without links.
- **Problems, not praise.** Finding slides state what to fix. No "X is solid, but…" titles, and no
  numbers that do not lead to an action (e.g. share of unique words on a page). No praise slides at
  all ("listings are well kept", "AI already names you"), even when the data is real:
  `deck-kit/build.py` refuses finding titles with praise words.
- **A company tied to the brand is never a "competitor".** When a finder link opens a listing of a
  company reported to be acquiring the brand, say only what the customer sees ("a <name> listing,
  permanently closed"), never "rival".

## Steps

1. **Map the network (you, 10 minutes, free).**
   - Fetch the brand's store locator. Find its data feed in the page's network requests (Ego:
     `performance.getEntriesByType("resource")`), e.g. `/api/dealers/<category>`, or a JSON blob in the
     page source. Save the full roster as `roster.csv` (id, name, format, category, city, state, PIN,
     phone, address, place_id, cid, lat, lng, store page).
   - Fetch the store-page domain's `sitemap.xml` and count store pages.
   - From the roster alone, note data hygiene: duplicate state spellings, non-mobile phones,
     personal email domains, locator page vs feed disagreements (one brand showed 5 experience centres
     on the page and 16 in the feed; another held a second, shorter store list that only its PIN search
     read).
2. **Build the sample** (large networks): `sample_all.csv`, split into two halves for two GBP scouts.
   Mark which sample stores have a store page.
3. **Launch the scouts in parallel** (briefs in `references/briefs/`, see its README for which to use):
   - `BRIEF-research.md`: the business as they describe it, rivals, how rivals run store pages.
     Context for the team, not slide text.
   - `BRIEF-browser.md`: the finder (city and PIN search, every card's buttons and phone), every
     store's Google listing, PageSpeed. Small networks.
   - `BRIEF-gbp.md` ×2: Google listing per sampled store (large networks).
   - `BRIEF-nap.md`: the same fields across finder, store page and Google. Side-by-side screenshots of
     every mismatch. Toll-free numbers count as "central number", not a mismatch.
   - `BRIEF-microsites.md`: crawl every official store page (title, meta, H1, canonical, noindex,
     JSON-LD and microdata, NAP, map, reviews, word count, alt text), third-party store sites,
     PageSpeed on home, locator, store pages, third-party sites and a rival's store page.
   - `BRIEF-dataforseo.md`: listing details and reviews, Maps from the city and at a store, organic,
     AI answers. Every billed step runs as `python3 scripts/dfs_run.py <audit-dir> <step.py> [args]`
     (`gbp_dfs.py`, or a step that does `import dfs`); it reads the login from
     `~/.config/dataforseo/audit.env` (DFS_LOGIN, DFS_PASSWORD, DFS_CAP; mode 600) into that process
     only. Never read, print or copy that file, and never call DataForSEO any other way: the runner
     refuses steps with their own URL or login, a cap above $1, and an audit already at its cap.
     `python3 scripts/dfs_run.py check <audit-dir>` proves the login (free) and shows balance and spend.
   - `BRIEF-proof.md`: proof chains for every wrong link the finder carries.
4. **Check lanes every 40 minutes** with a `schedule_task` interval timer; switch it off when done.
5. **Verify before using.** Open a sample of each scout's screenshots and re-check 2–3 records
   yourself before a number goes on a slide. Then an inspector (another model) recomputes the headline
   claims from the raw files with its own code; record pass/fail in the README. Numbers come from the
   data files through the deck's parts, never typed by hand.
6. **Build the deck** from `deck-kit/` (`BRIEF-deck.md`), render, look at every slide, fix, review in
   the HTML, export the PDF once at the end.

## Deck kit

`deck-kit/` is the engine every audit deck runs on. It rebuilt the mattress-brand deck with identical
slide HTML and all 37 screenshots pixel-identical (9 Dec 2026), so a new deck starts from proven code.

Start a new deck:
1. `cp -R deck-kit <audit>/deck` and delete `<audit>/deck/demo/`. Data lives beside it in
   `<audit>/data/`, `<audit>/evidence/`, `<audit>/raw/`, `<audit>/roster.csv`.
2. Rewrite `deck/audit.py`, the data section: BRAND, BRAND_LOGO (the official file in `deck/assets/`),
   DATE, CONTENTS, FINDING_SECTIONS, PLAN_SECTION, LEFTOVER_NAMES, then load every data file and define
   the live-link helpers (finder URL, store page URL, listing URL).
3. **Start from the last approved deck when you have one** (the team keeps client decks private; an
   agent gets one in its private pack). Copy its `parts/` over the kit's and keep its sections, slide
   order, story, plan and Locus pitch; replace every number, store, case, screenshot and logo with this
   brand's data, and drop a slide only when this brand has no honest equivalent. That is how the second
   and third tiles decks were made, and both landed. A deck designed fresh from the templates came out
   as a narrow research report (Dec 2026). Headline findings are network-scale shares of the sample
   ("30% of stores we checked show a different phone"); single-store cases illustrate a pattern.
   With no approved deck, rewrite `deck/parts/*.py`, one file per section, run in name order. The kit's parts are templates on
   fake data, one per slide type: network bars and check rows (10), city-search table, proof chain and
   paired bars (20), named lists with a dot grid (30), big-number rows (40), dot rows and a store case with
   evidence columns (50), rank heatmap (60), thread table (65), AI dots per city (70), recap from FACTS,
   fixes table, four-phase loop and close (80), appendix (99).
4. `python3 -I build.py`, then `python3 -I shoot.py` and look at every screenshot. Then put each slide
   next to its counterpart in the approved deck: a slide that is narrower, wordier, more technical or
   emptier than its counterpart gets redone. A reviewer judges the deck side by side against that
   deck for story, scale and visuals, not against a rule list; the person who asked for the deck signs off.
5. Review rounds in `deck/index.html`. At the end: `python3 -I share.py "<Brand>-Locus-Visibility-Audit"`
   (self-contained HTML and PDF in `<audit>/share/`) and open the PDF yourself.

`audit.py` and `parts/` are the only files a client deck edits (plus its logo in `assets/`). Never edit
`render.py` or `build.py` per client; improve them here in jstack so every later deck gets the change.
A deck-only style goes in a new `CSS += r"""..."""` block at the end of the deck's render.py with
prefixed class names. Try the kit any time: `cd deck-kit && python3 -I build.py --demo`.

What each check in build.py does (each stops the build and names the fix):
- **Label drift:** every numbered kicker is `NN · <section name from CONTENTS>` (store cases may add
  ` · store, city`); the contents page and dividers read the same list.
- **Sections:** every CONTENTS entry gets a divider, in order; a section skipped for lack of data must
  leave CONTENTS too.
- **Proof links:** a slide in FINDING_SECTIONS needs `links=[(label, url)]` or `evidence_cols()`.
  Slides whose title names Locus (the pitch) are exempt.
- **No praise:** finding and plan titles may not say solid, already, strong, good, great, well kept,
  working well, in good shape.
- **FACTS:** the recap reads only `FACTS`, written by the slide that shows the number; a key no slide
  wrote stops the build.
- **Leftovers:** LEFTOVER_NAMES (the previous client's brand, products, domains, store names, and
  directories the deck must not name) are searched in the built HTML outside the CSS; a hit names the
  slide.
- **Evidence files:** `img()`, `crop()`, `zoom()` stop on a missing screenshot.

## Running from another agent

Any orchestrating agent (a Hermes agent, Codex, a coordinator thread) can run an audit with this skill.
It maps the network, sends the scout briefs, runs the checks and verifies the numbers. It does not
write slide HTML itself: the deck (audit.py, parts, render tweaks, review fixes) is written by Claude
Opus or Sonnet, either as a Claude subagent or headless in the audit folder:

    cd <audit> && claude -p --model opus "Read and follow <audit>/BRIEF-deck.md (filled in from the skill's references/briefs/BRIEF-deck.md)"

If the bare `claude` CLI is not signed in but T3 Code is, launch the same task through the T3 Code MCP
(`t3_thread_launch` or `delegate_task`, provider `claudeAgent`, model Opus or Sonnet, project = the
audit folder). Review feedback goes back the same way, one run per round, with the slide numbers and
what to change. The orchestrator then rebuilds, screenshots and looks at every slide before reporting.

Agents with command approvals (Hermes and similar) flag `python3 -c`, `node -e` and heredoc scripts
for a human OK that nobody sees, and the step is dropped after a timeout. Write each step as a file in
`<audit>/scripts/` and run `python3 scripts/<step>.py`. If a site asks for browser permissions (location,
notifications), don't wait on it: reload the locator and search by city or PIN instead, then read its
data feed. The roster still comes from the locator feed; the sitemap only counts store pages, which can
be far fewer than the stores (one tiles brand: 256 store pages, 1,418 stores in its finder).

## The deck

- One build reads the data files and writes `deck/index.html`: 1920×1080 slides, one finding per
  slide, the headline is the finding in one sentence, the rest is a visual (SVG chart, dot grid,
  heatmap, screenshot pair). A small source line on every data slide.
- Structure: cover (Locus Intelligence × brand logo on burgundy `#4a0e1a`) → contents → the audit
  (network, what we checked) → store finder → store pages → Google listings → store data → local
  search → Reddit and Quora → AI answers → plan (recap, six fixes, how Locus works every store, the
  engine, close) → appendix. Close is brand only, no pricing unless asked.
- Measured data only. No revenue, investor-presentation or annual-report slides, quotes or callouts:
  the client knows its own business (Jivesh, 2026-11). A number they report may appear as a plain bar
  label, without naming the document.
- Source lines are one short phrase ("Google Maps, 27 Nov 2026"); method detail stays in the data files.
- Name rival brands when the data shows them winning (Jivesh's default, 2026-11). Never name
  directory sites (the big listing directories) anywhere in a deck.
- As little text as possible: no paragraphs, no essays. If a slide needs explaining, the visual is
  wrong.
- Review rounds happen in the HTML (`deck/index.html`); never open the PDF for him during review.
  Export the PDF once, at the end. When he wants to compare looks, put both versions of the slide
  in the HTML one after the other, labelled Version A and B, and delete the loser after his pick.
- PDF: headless Chrome `--print-to-pdf` with `@page { size: 1920px 1080px; margin: 0 }`; one slide
  per page (`share.py`, `pdf.sh`). Open the PDF yourself and check every page before handing it over.

## Lessons from the tiles-brand audits (2026-11 and 2026-12)

- Google hides review details from signed-out browsers. Scouts collect the listing URL, name,
  phone, website and screenshot; review freshness, owner replies, photos and claim status come
  from DataForSEO `my_business_info/live` plus `reviews` (task_post), about $0.006 per listing.
  The listing id (cid) is the second hex in the Maps URL (`0x...:0x<cid>`). Lookups by name and city
  that find nothing are still billed (30 of 78 verified in one widening pass).
- Store pages often embed the brand's dealer code (`store_code`); match pages to the locator by it.
- Check structured data as microdata too, not only JSON-LD; a phone in the markup may be a list.
- Every slide carries the deck's argument. A narrow check that passes (schema fields exist) is
  never a slide verdict like "built right"; it was wrong when the same pages were copied, unlinked and
  slow (Jivesh, 2026-11-27). On store pages, also measure: share of sentences copied across pages,
  identical titles and descriptions, links from the brand's locator, opening hours in the markup, and
  what the first screen shows.
- Frame template store pages as "not personalised", not "copies": chart, per page section, how many
  pages carry that store's own content (photos, products, about text, hours, services) and lead with
  the share of words about the store (1 in 5 at the first tiles brand; `scripts/personalisation.py`).
  Speed is "slow", phone and computer side by side, with one line on why it hurts local ranking.
- Every listing a slide uses must be proven to be the brand's store: phone matches the locator, or
  name plus PIN. Write the grades to `data/gbp-match.json` (`scripts/gbp_match.py`) and have the deck
  read only `verified` rows. 7 of 52 failed once, including a non-store and a pump company.
- AI checks: leave out questions that name the brand; they always return it. Some engine answers
  come back empty but billed; record them, never retry.
- Sample results as percentages, with the sample size only in the source line. Speed is the phone
  score only. Rival brands, not directories, are the competitors on a search slide.
- Back each data-consistency slide with cropped, outlined screenshots of the exact values in each
  source, and add an appendix listing every search, question and listing checked.
- Verify every scout number yourself before a slide uses it; two of ten failed the inspector once,
  and a later inspector found 20 of 88 claims overstated and 4 wrong.
- "X of Y" only where a chart shows the count (dots, bars, a table you can count). A standalone big
  number like "5 of 51" or "6 of 8" reads as random text: say it in plain words instead ("most cities",
  "never first") (Jivesh, 2026-11-27). `share()` in build.py gives the words.
- Before a slide claims a listing belongs to another brand, match it by phone and address, not by name;
  say what the customer sees ("the brand's store details lead to a <rival> listing").
- Stay inside the deck palette (ink, burgundy, status green/amber/red). New accent colours (mustard,
  blue pills) read as off; mark a differing value with a burgundy wash and a "≠", not a new colour.
- Sample sizes go in a starred footnote, never in headers or body. Compare like with like (leave the
  brand's own experience centres out of dealer comparisons). Prefer a story the client can act on: a
  brand search where the brand ranks low beats a generic search where it never appears.
- Slides: titles of about 8 words, one point; a visual (dot chart, checklist, table) instead of
  stat grids; no gradients, no coloured-stripe cards.
- Crawl politely: a city crawl at full speed got server errors (rerun at 4 s spacing, and the "error"
  was dropped as a finding); curl needs a timeout (30 s) or a download hangs.

## Lessons from the mattress-brand audit (2026-12)

- A finder can hold two store lists; the one a customer sees (cards) is the truth for claims.
- Store pages and Google may share call-tracking numbers while the finder's own number differs. Read
  the phone printed on the card, not the page's hidden data.
- A finder page's public source can carry third-party API keys. Do not use them; tell the client
  privately, never on a slide.
- Google's PageSpeed API daily quota runs out; use pagespeed.web.dev in the browser.
- Reddit and Quora: local "where do I buy" threads are the honest denominator. Threads found by
  searching the brand's name are biased; use them only as proof of a complaint.

## Plan section pattern

- **Labels and recap stay in sync by construction.** Contents page and section dividers read one
  `CONTENTS` list; every slide label is `NN · Section name` (store-case slides may add
  ` · store, city`) and the build fails on drift. Each slide writes its headline figure into `FACTS`;
  the plan recap reads only `FACTS`, never retyped numbers.
- **Recap → fixes → loop → close** (built after the old plan slides were called kiddish, 2026-11-27):
  recap of six headline figures, all big serif numbers (no icon rows, no page refs) → six fixes as a
  table (fix / how Locus does it / measured by) → how Locus handles every store through Collect,
  Understand, Act, Show, where the "after" is what gets measured, never an invented result → the
  engine slide (one AI that knows the brand and every store: sources in, workstreams out) → close.
  Since 2026-12-07 the loop slide is generic for every store, not one real store walked through. No
  strengths row, no generic loop circle, no 90-day timeline. Any illustrative view is labelled
  "Example view".

## Cost record

Write the real DataForSEO spend (from the response `cost` fields) and the number of scout lanes in
the audit folder's `README.md`, so the next audit can be budgeted from real numbers. So far:
$0.50 (sample of 52 listings, 8 cities) to $0.91 (widened to 130 lookups); $0.87 for a 57-store network
(every listing with reviews, plus Maps, organic and AI checks in 8 cities). Lanes: 7-10 scouts (Sonnet or Luna), deck build on Sonnet
or Opus, verification by Opus plus a Sonnet inspector.

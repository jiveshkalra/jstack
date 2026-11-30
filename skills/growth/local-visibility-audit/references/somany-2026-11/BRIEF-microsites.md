# Brief: Somany store microsites and page-speed audit

Role: read and follow ~/.claude/agents/scout.md (read-only research; you write only inside ~/Downloads/somany-audit/).

## Why
We are pitching Locus (local SEO and location management) to Somany Ceramics. Somany lists about
2,600 stores in its locator (https://www.somanyceramics.com/find-near-me, feed:
https://www.somanyceramics.com/api/dealers/tiles). Only 154 store pages exist on its official dealer
site (dealers.somanyceramics.com), some stores use cheap third-party sites (example:
https://somany-exclusive.grexa.site/), and many have none. The deck must prove, with numbers and
screenshots, how good or poor these store pages are and how inconsistent the setup is. Record only
what you measured.

## Part 1: crawl the 154 official store pages (plain HTTP, no browser)
Input: ~/Downloads/somany-audit/data/official_microsites.txt (one URL per line).
Use python3 (run with -I) or curl with a normal desktop Chrome user agent, at most 4 requests at a
time. For each URL record, into `~/Downloads/somany-audit/data/microsites.jsonl`:
status, final URL, response bytes, `<title>`, meta description, H1 text, canonical, robots meta
(noindex?), JSON-LD types present (LocalBusiness / Store / HomeAndConstructionBusiness?), whether the
JSON-LD has address, telephone, geo, openingHours, aggregateRating; store name, phone and address as
shown on the page; whether a Google Maps embed or "get directions" link exists; whether a reviews
block exists; visible word count of the main content; number of images and how many lack alt text.
Then compute and write `~/Downloads/somany-audit/data/microsites-summary.json`: counts and shares for
each check, the most common title pattern, duplicate/near-duplicate titles and descriptions, pages
whose phone differs from the locator feed (match by store name and city against
~/Downloads/somany-audit/roster.csv; record how you matched), and the 5 worst pages with why.
Also fetch https://dealers.somanyceramics.com/ and note what platform runs it (generator meta,
script hosts, footer credit) and whether the locator page on www.somanyceramics.com links to any
store page at all.

## Part 2: third-party store sites
Find Somany store sites outside the official domain: search the web for `site:grexa.site somany`,
`"somany" "grexa.site"`, and similar for other site builders (for example `site:business.site`,
`site:wixsite.com somany`, `site:ueniweb.com somany`). Record each URL with its store, city, and
builder in `~/Downloads/somany-audit/data/third-party-sites.jsonl`. Fetch each and record title, H1,
word count, and whether it says Somany. Screenshot 3 typical ones (see Part 3 for the browser).

## Part 3: Google PageSpeed Insights (in the Ego browser)
Read ~/.agents/skills/ego-browser/SKILL.md, run `ego-browser skill`, and follow it. Create one task
space named "somany audit: pagespeed" and reuse one page. Other agents use the same browser in their
own spaces; never touch them. Run https://pagespeed.web.dev/ for these URLs, Mobile first (that is
the default tab), then Desktop:
- https://www.somanyceramics.com/
- https://www.somanyceramics.com/find-near-me
- https://dealers.somanyceramics.com/tiles-and-bathware/hyderabad/madhapur/somany-experience-centre-tiles-bath-and-building-solution-in-madhapur-hyderabad--OHoc7l/home
- 5 more official store pages: pick from the crawl one per region (north, south, east, west, and one
  franchise showroom), and note which
- https://somany-exclusive.grexa.site/ plus 2 other third-party sites from Part 2
- For comparison, one store page of a competitor network if one exists (search Kajaria's store
  locator pages, for example `kajariaceramics.com` store or dealer pages; record what you used)
For each, record Performance, Accessibility, Best Practices, SEO scores and LCP, CLS, TBT, Speed
Index, plus whether "Discover what your real users are experiencing" (field data) has data, into
`~/Downloads/somany-audit/data/psi.jsonl`. Screenshot the score area of each run to
`~/Downloads/somany-audit/evidence/psi/<short-name>-<mobile|desktop>.png`. Also take one full
screenshot of how each of 3 typical official store pages and 3 third-party sites look to a visitor,
to `~/Downloads/somany-audit/evidence/microsites/<short-name>.png` (1440 wide, first screen only).
Close your task space with `finish({ keep: [] })` at the end.

## Finish
Reply with: the 8 most important numbers (with how each was measured), the 5 most striking
findings with screenshot paths, and anything you could not do and why. No essays.

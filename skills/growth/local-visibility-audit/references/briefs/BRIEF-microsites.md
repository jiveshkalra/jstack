# Brief: <Brand> store pages and page speed

Role: read-only scout. Write only inside <audit>/.

## Why
<Brand> lists <N> stores in its locator (<locator URL>). <M> store pages exist on <store-page domain>; some stores use
third-party site builders; many have none. The deck must prove, with numbers and screenshots, how good or poor
these pages are and how inconsistent the setup is. Judge the brand's own page system; a single dealer's own site is
a one-off, not a finding. Record only what you measured.

## Part 1: crawl every official store page (plain HTTP, no browser)
Input: <audit>/data/store_pages.txt (one URL per line, from the sitemap, deduplicated by store id: sitemaps repeat
URLs). Python run with -I, or curl with a desktop Chrome user agent and a 30 s timeout, at most 4 requests at a time
and 4 s apart if the server errors. Save raw HTML under raw/store-pages/. Per URL into data/microsites.jsonl:
status, final URL, bytes, `<title>`, meta description, H1, canonical, robots (noindex?), structured data types
(JSON-LD AND microdata; LocalBusiness / Store / a subtype), whether it has address, telephone (may be a list),
geo, openingHours, aggregateRating; store name, phone and address as shown; Google Maps embed or directions link;
link to a Google listing (its cid or place id); reviews block; visible word count; images without alt text; the
store code if the page embeds one.
Then data/microsites-summary.json: counts and shares, the most common title pattern, duplicate titles and
descriptions, the share of sentences copied across pages, pages whose markup names another store, pages whose phone
differs from the locator, whether the locator links to any store page, and the 5 worst pages with why. Note what
platform runs the store pages (generator meta, script hosts, footer credit).
Personalisation: per page section, does the page carry that store's own content (photos, products, about text,
hours, services), and what share of its words are about this store (`personalisation.py` in the skill).

## Part 2: third-party store sites
Search `site:grexa.site <brand>`, `site:business.site <brand>`, `site:wixsite.com <brand>` and similar. Record each
URL, store, city and builder in data/third-party-sites.jsonl; fetch title, H1, word count, whether it names the
brand. Screenshot 3 typical ones.

## Part 3: PageSpeed Insights (Ego browser, pagespeed.web.dev; the API is rate-limited without a key)
One task space "<brand-slug> audit: pagespeed", one page. Mobile first, then Desktop: the brand home, the locator,
5-6 store pages (one per region or format; note which), 2-3 third-party sites, and one rival brand's store page.
Record Performance, Accessibility, Best Practices, SEO, LCP, CLS, TBT, Speed Index and whether field data exists into
data/psi.jsonl. Screenshot each score area: evidence/psi/<short>-<mobile|desktop>.png; the first screen of 3 store
pages and 3 third-party sites: evidence/microsites/<short>.png (1440 wide). Finish with `finish({ keep: [] })`.

## Finish
Reply: the 8 most important numbers (with how each was measured), the 5 most striking findings with screenshot
paths, anything you could not do. No essays.

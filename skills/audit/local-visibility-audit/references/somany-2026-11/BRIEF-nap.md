# Brief: Somany store data consistency (website vs Google profile)

Role: read and follow ~/.claude/agents/scout.md (read-only research; you write only inside ~/Downloads/somany-audit/).

## Why
We are pitching Locus (local SEO and location management) to Somany Ceramics. A customer who
sees one phone number on Somany's website and another on Google, or a Google profile that links to
the wrong site, is a lost lead. The deck will show real cases with side-by-side screenshots. Record
only what you saw; null when not visible.

## Sources to compare, per store
1. **Locator feed**: rows in ~/Downloads/somany-audit/roster.csv (from
   https://www.somanyceramics.com/api/dealers/tiles; this is what the "Find near me" page shows).
2. **Somany web page for the store**: the official store page on dealers.somanyceramics.com, and
   for experience centres also the page on www.somanyceramics.com/experience-centres/<city>
   (delhi, mumbai, bangalore, hyderabad, pune).
3. **Google profile**: the store's Google Maps listing.

## Which stores (about 30)
- All 16 rows with category "Company Showroom" in roster.csv (Somany Experience Centres), plus the 5
  experience-centre pages on www.somanyceramics.com.
- 14 stores that have an official store page: pick from
  ~/Downloads/somany-audit/data/official_microsites.txt, spread across cities, skipping the ones
  that are experience centres; match each to its roster row by name and city.

## Per store, record into ~/Downloads/somany-audit/data/nap.jsonl
For each of the three sources: name, phone(s), address, PIN code, hours, website link (Google
only), map pin location if shown. Then: `phone_consistent`, `address_consistent`,
`name_consistent`, `hours_consistent`, `google_links_to` (the URL the Google profile's Website
button opens, and whether it is that store's own official page, the brand home page, a third-party
site, or none), `web_page_links_to_google` (does the store page link to the right Google listing),
and `issues` (a short list, each one line, for example "Google phone 9xxxx differs from website
8xxxx"). Compare phones on the last 10 digits; treat a toll-free number on the web page as
"different, central number" rather than a mismatch, and say so.

## Evidence
For every store with at least one mismatch, take two screenshots that show the mismatched field
clearly: the web page (`~/Downloads/somany-audit/evidence/nap/<slug>-web.png`) and the Google listing
(`~/Downloads/somany-audit/evidence/nap/<slug>-google.png`). Absolute paths.

## Browser
Use the Ego browser: read ~/.agents/skills/ego-browser/SKILL.md, run `ego-browser skill`, follow it.
One task space named "somany audit: nap", one page reused. Other agents use the same browser in
their own spaces; never touch them. Wait 5 to 8 seconds between Google searches. On a CAPTCHA, wait
3 minutes and retry once; if it is still there, stop and report what you finished. Read only: no
sign-in, no "Claim this business", no edits. Finish with `finish({ keep: [] })`.

## Finish
Reply with: stores checked, how many have each kind of mismatch, the 5 clearest cases with their
screenshot paths, and anything you could not do. No essays.

# Brief: <Brand> store data consistency (finder, store page, Google listing)

Role: read-only browser scout. Write only inside <audit>/.

## Why
A customer who sees one phone number on <Brand>'s site and another on Google, or a Google listing that links to the
wrong page, is a lost lead. The deck shows real cases with side-by-side screenshots. Record only what you saw; null
when not visible.

## Sources to compare, per store
1. **Locator feed / finder card**: the row in <audit>/roster.csv (from <locator URL>), and the card a customer sees.
2. **The brand's page for the store** on <store-page domain> (and flagship or experience-centre pages if any).
3. **The Google listing.**

## Which stores (about 30)
- Every company-run store or experience centre.
- Stores that have an official store page, spread across cities; match each to its roster row by the store code the
  page embeds, else by phone, else by name and city (record how you matched).

## Per store, record into <audit>/data/nap.jsonl
For each source: name, phone(s), address, PIN, hours, website link (Google only), map pin if shown. Then
`phone_consistent`, `address_consistent`, `name_consistent`, `hours_consistent`, `google_links_to` (the Website
button's URL and whether it is the store's own page, the brand home page, a third-party site, or none),
`web_page_links_to_google` (does the store page link to the right listing), and `issues` (one line each, e.g.
"Google phone 9xxxx differs from the page's 8xxxx"). Compare phones on the last 10 digits. A toll-free or central
number on the page is "different, central number", not a mismatch; say so.

## Evidence
For every store with a mismatch, two screenshots that show the mismatched field clearly:
`<audit>/evidence/nap/<slug>-web.png` and `<audit>/evidence/nap/<slug>-google.png`. Crop and outline later for the
deck. Before calling a listing "another brand's", match it by phone and address, not by name, and say only what the
customer sees.

## Browser
Ego browser: one task space "<brand-slug> audit: nap", one page reused; never touch other spaces. 5-8 s between
Google searches; CAPTCHA: wait 3 minutes, retry once, then stop and report. Read only: no sign-in, no claiming, no
edits. Finish with `finish({ keep: [] })`.

## Finish
Reply: stores checked, how many have each kind of mismatch, the 5 clearest cases with screenshot paths, anything
you could not do. No essays.

# Brief: <Brand> store finder, Google listings and page speed (browser)

Role: read-only browser scout. Write only inside <audit>/.

Goal: screenshots and measurements an audit deck can quote about <Brand>'s store finder, its <N> stores' Google
listings, and the speed of its store pages.
Done when: data/psi.jsonl, data/locator-tests.jsonl and data/gbp-browser.jsonl exist and every row has a screenshot
under evidence/.

## Why
<Brand> (<store-page domain>) sells <category> through <N> <company-run stores | dealers>. The store finder is
<locator URL>. <What the network map found in its page source: e.g. "two store lists: one shown as cards (N) and one
read by the PIN search code (M)".> Roster with every store's phone, address, PIN, place_id, cid and page:
<audit>/roster.csv.

## Browser rules
Use the Ego browser (ego-browser skill): one task space named "<brand-slug> audit", one page reused; never touch
other spaces. Never sign in, claim, edit, review or suggest edits. A consent or sign-in wall: dismiss without signing
in. Blocked (403, CAPTCHA): wait 3 minutes, retry once, then stop that part and report it. Wait 5 to 8 seconds
between Google searches. Absolute paths under <audit>/. Window 1440 wide.

## Part 1: the store finder (what a customer sees)
1. Screenshot the finder's first screen and the full card list: evidence/locator/overview.png, cards-<n>.png.
2. City and PIN search: type each audit city's name, then a PIN where a store exists (one per city, plus one control
   that works), and screenshot each result: evidence/locator/pin-<pin>.png, pin-<pin>-cityname.png. Record in
   data/locator-tests.jsonl (type "pin" / "pin-cityname"): query, stores listed (names, order, distance shown),
   whether the store in that area appears, screenshot path.
3. Directions, Share and Google links on the cards: read each button's href (element attribute; never open WhatsApp
   or send anything), open the Google link it carries, and record where it lands (business name, address shown).
   Screenshots evidence/locator/dir-<id>.png; rows of type "link".
4. Every card: rating and review count shown, phone printed on the card, directions link (type "card").

## Part 2: each store's Google listing
For every roster row open https://maps.google.com/?cid=<cid> (no cid: search Maps for "<Brand> <area> <city>").
Record in data/gbp-browser.jsonl: id, url opened, listing name, category, rating, review count, phone, address,
hours shown, website link target, status (open, temporarily/permanently closed, opening soon), anything odd
(duplicate listing, another brand's name). Screenshot evidence/gbp/<id>.png. Review details (newest date, owner
replies) are hidden from signed-out browsers: leave them to the DataForSEO lane.

## Part 3: PageSpeed Insights (pagespeed.web.dev, Mobile then Desktop)
The brand home, the finder, 6 store pages spread across cities, and one store page from each of 2-3 rival brands
(find their store-page system; record the URL and how many store pages it has if visible). Record Performance,
Accessibility, Best Practices, SEO, LCP, CLS, TBT, Speed Index and whether field data exists into data/psi.jsonl.
Screenshot each score area: evidence/psi/<short>-<mobile|desktop>.png; first screen of 3 store pages:
evidence/store-pages/<short>.png. The API's free daily quota runs out; the web page does not need a key.

Finish the space with `finish({ keep: [] })`. Reply with the 8 most striking findings, each with its screenshot
path, and anything you could not do. No essays.

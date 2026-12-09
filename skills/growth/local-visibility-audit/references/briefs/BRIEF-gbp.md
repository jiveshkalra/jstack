# Brief: Google Business Profile audit of sampled <Brand> stores

Role: read-only browser scout. Write only inside <audit>/.

## Why
We are auditing <Brand>, <one line: category, about <N> listed stores/dealers>, for Locus Intelligence. The deck
must show, with real screenshots and numbers, how well their Google profiles are run. Every number you record may
appear in front of the client, so record only what you saw. A field not visible is null, never a guess.

## Tool
Ego browser (ego-browser skill). ONE task space named in your input line, one page reused for all locations. Other
agents use the same browser in their own spaces at the same time; never touch theirs. Wait 5 to 8 seconds between
searches. CAPTCHA or "unusual traffic": wait 3 minutes and retry once; still there: stop and report what you
completed. Do not sign in, do not click "Claim this business", do not write reviews or suggest edits. Read only.

## Input
Your CSV (named in the task): id, group, code, name, type, city, state, postcode, phone, address, store_page. These
come from <Brand>'s own store-locator feed.

## For each location
1. Open `https://www.google.com/maps/search/<name> <Brand> <city>` (URL-encoded). From a list, pick the listing that
   matches the address or phone; none clearly matches: try `<name> <locality> <city>` once. Record the query used.
2. Record (null when not visible):
   - `found`: "yes" | "no" | "ambiguous"; `maps_url`
   - `gbp_name` exactly as shown; `name_has_brand` (true/false)
   - `primary_category`; `rating`; `review_count`
   - `latest_review_age` (as Google shows it, sorted by newest), `owner_replies_in_latest_5` (0-5)
   - `photo_count` if shown; `has_owner_photos`
   - `website_url` and `website_kind`: "official-store-page" (<store-page domain>), "brand-home", "third-party-builder"
     (grexa, business.site, wixsite...), "other", "own-site", "none"
   - `gbp_phone`, `phone_matches_roster` (last 10 digits); `address_matches_roster` ("yes" | "partly" | "no")
   - `hours_listed`; `status` ("open" | "temporarily closed" | "permanently closed" | other)
   - `has_updates_posts` and `latest_post_age`; `has_products_section`, `has_services_section`
   - `qa_count`; `attributes_seen` (list)
   - `claim_this_business_visible` ("Claim this business" or "Own this business?" shown)
   - `duplicates_seen` (other listings that look like the same store)
   - `notes`: one short line on anything striking (wrong name, closed but listed, another brand's name)
3. Screenshot the listing panel to `<audit>/evidence/gbp/<id>-<city-slug>.png`. Something striking visible (claim
   link, third-party website, closed store, duplicates, unanswered bad reviews): one extra `-detail.png` showing it.
4. Append one JSON line to your output file, including the input id, group, type, city, name, store_page.

Signed-out browsers often hide review details: when the newest-review age or owner replies are not visible, leave
them null; the DataForSEO lane fills them (my_business_info + reviews).

## Finish
Close the space with `finish({ keep: [] })`. Before that, check every input id has a line with no visible field
left null. Reply: number done, found / not found, the 5 most striking observations with screenshot paths, and
anything you could not do. No essays.

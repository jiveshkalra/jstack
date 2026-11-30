# Brief: Google Business Profile audit of Somany Ceramics stores

Role: read and follow ~/.claude/agents/scout.md (read-only research; you write only inside ~/Downloads/somany-audit/).

## Why
We are pitching Locus (local SEO and location management for multi-location brands) to Somany
Ceramics, a large Indian tiles and bathware maker with about 2,600 listed dealers and showrooms.
The deck must show, with real screenshots and numbers, how well their Google profiles are run.
Every number you record may appear in front of the client, so record only what you saw.
If a field is not visible, record null, never a guess.

## Tool
Use the Ego browser. Read ~/.agents/skills/ego-browser/SKILL.md, run `ego-browser skill`, and follow
it. Create ONE task space named in your input line below and reuse one page for all locations.
Other agents use the same browser in their own spaces at the same time; never touch their spaces.
Wait 5 to 8 seconds between searches so Google does not block us. If Google shows a CAPTCHA or
"unusual traffic" page, wait 3 minutes and retry once; if it is still there, stop and report what
you completed. Do not sign in, do not click "Claim this business", do not write reviews or suggest
edits. Read only.

## Input
Your CSV (given in the task) has: id, group, code, name, type, city, state, postcode, phone,
address, microsite. These come from Somany's own store-locator feed.

## For each location
1. Open Google Maps: `https://www.google.com/maps/search/<name> Somany <city>` (URL-encode it). If a
   list appears, pick the listing that matches the address or phone; if none clearly matches, try
   `<name> <locality> <city>` once more. Record the query that worked.
2. On the listing, record (null when not visible):
   - `found`: "yes" | "no" | "ambiguous"; `maps_url` (the listing's URL)
   - `gbp_name` exactly as shown; `name_has_somany` (true/false)
   - `primary_category`; `rating`; `review_count`
   - `latest_review_age` (as Google shows, for example "2 weeks ago", sort by newest)
   - `owner_replies_in_latest_5` (0 to 5: how many of the 5 newest reviews have a "Response from
     the owner")
   - `photo_count` if shown; `has_owner_photos` (true/false/null)
   - `website_url` on the profile (full URL) and `website_kind`: "official-dealer-microsite"
     (dealers.somanyceramics.com), "somanyceramics.com", "grexa", "other-third-party", "own-site",
     "none"
   - `gbp_phone`, `phone_matches_roster` (compare last 10 digits)
   - `address_matches_roster` ("yes" | "partly" | "no")
   - `hours_listed` (true/false); `status` ("open" | "temporarily closed" | "permanently closed" | other)
   - `has_updates_posts` (true/false) and `latest_post_age` if any
   - `has_products_section`, `has_services_section` (true/false)
   - `qa_count` if shown; `attributes_seen` (list, for example "Wheelchair-accessible entrance")
   - `claim_this_business_visible` (true/false: the listing shows "Claim this business" or "Own this
     business?")
   - `duplicates_seen` (number of other listings that look like the same store)
   - `notes`: one short line on anything striking (wrong name, closed but listed, spam name, etc.)
3. Screenshot the listing panel to
   `~/Downloads/somany-audit/evidence/gbp/<id>-<city-slug>.png` (absolute path). If something
   striking is visible (a "Claim this business" link, a third-party website, a closed store,
   duplicate listings, no replies to bad reviews), take one extra screenshot with suffix
   `-detail.png` that shows it clearly.
4. Append the record as one JSON line to the output file named in your task, including the input
   `id`, `group`, `type`, `city`, `name`, `microsite`.

## Finish
- Close your task space with `finish({ keep: [] })`.
- Reply with: number done, found/not found, the 5 most striking observations with the screenshot
  path of each, and anything you could not do and why. No essays.

# Brief: proof screenshots for the finder's wrong links

Role: read-only browser scout. Write only inside <audit>/.

Goal: for each claim below, a 3-step proof a sceptical reader can follow: (1) the store's card on <Brand>'s finder
with the button outlined, (2) the exact link behind that button, (3) the page it opens. Done when data/proof.jsonl
has one row per item and every screenshot exists and you have looked at each one.

## Browser rules
Ego browser (ego-browser skill). One task space "<brand-slug> proof", one page; never touch other spaces. Never
sign in, never press a WhatsApp send, never edit anything. Consent wall: dismiss without signing in. 403 or
CAPTCHA: stop that part and report. Window 1440 wide. Absolute paths under <audit>/.

## How the finder works (from its page source)
<locator URL> shows <city tiles / a list>; <how a customer reaches a store card>. Each card has <phone, Directions,
Share...>. <Share's href is `https://api.whatsapp.com/send?text=...` whose text contains a Google Maps link
`https://www.google.com/maps/search/?api=1&query=<lat>,<lng>&query_place_id=<id>`: do not open WhatsApp; read the
href attribute and open the Google Maps link it contains directly.>

## Items
A. <Button> opens the wrong place: <store ids>.
B. Controls (open the right store): <2 store ids>.
C. Links never opened yet: <store ids>. Open each and record what it lands on.
D. <A single odd case, e.g. a Directions href that names another store>. Open it.

For every item:
1. Card screenshot with the button outlined: scroll the card into view, inject a 3px red outline on that button via
   JS (style only), screenshot the card area: evidence/proof/<id>-card.png (optional for C).
2. Record the button's href exactly, and the decoded Google Maps URL.
3. Open the Google URL, wait for the listing panel, screenshot: evidence/proof/<id>-lands.png. Record business name,
   rating, review count, address, and any "Permanently closed" text.

data/proof.jsonl fields: id, item (A-D), button ("share" | "directions" | ...), href, google_url, landing_name,
landing_rating, landing_reviews, landing_address, landing_closed (bool), is_brand (bool), card_png, landing_png.

Finish with `finish({ keep: [] })`. Reply: a table id / button / lands on / screenshot paths, and anything you could
not do. No essays.

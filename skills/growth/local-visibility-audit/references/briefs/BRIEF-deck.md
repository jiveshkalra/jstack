# Brief: build the <Brand> audit deck from the deck kit

Role: deck builder (Claude Opus or Sonnet, e.g. `claude -p --model opus` run in <audit>/, or a Claude subagent).
Write only inside <audit>/. Never ask the user; if blocked, end with the question and your default. Read the
local-visibility-audit SKILL.md first: its deck rules and lessons are binding.

Goal: a Locus Intelligence x <Brand> hyperlocal visibility audit deck in the kit's system, look and plan pattern,
with <Brand>'s own story and data.
Done when: `cd <audit>/deck && python3 -I build.py` builds index.html with no check failing, every slide is
screenshotted (`python3 -I shoot.py`) to <audit>/screenshots/, and you have looked at every one and fixed what is wrong.

## Starting point
- `<audit>/deck/` is a copy of the skill's `deck-kit/` (build.py, render.py, audit.py, parts/, shoot.py, share.py,
  pdf.sh, assets/). Delete deck/demo/. Rewrite `audit.py` (the data section) and every file in `parts/` for <Brand>;
  the kit's parts are templates showing each slide type on fake data. Never edit build.py or render.py for one
  client: deck-specific CSS goes in a new `CSS += r"""..."""` block at the end of render.py, class names prefixed.
- Logo: deck/assets/<brand-slug>-logo.png (the official file, transparent). On the burgundy cover the same file
  turns white through CSS. Set BRAND_LOGO in audit.py. Never retype the brand name as a logo.
- DATE = "<date>" in audit.py, repeated by every source line.
- LEFTOVER_NAMES in audit.py: the names, products and domains of the deck you copied from (e.g. the previous
  client's brand, `\btiles?\b`, `\bdealers?\b`), plus directories the deck must not name. The build fails on any hit.

## <Brand> in one paragraph (context, not slide text)
<What they sell; how many stores of which format in how many cities; where the store list lives; what the audit
found is strong and what is broken; the deck's one-sentence argument, e.g. "your own website sends customers to
wrong, old or missing information; Locus keeps every source in sync and tracks it".>

## Data (all under <audit>/)
<One bullet per file: roster.csv (fields), raw/ (finder source), data/store-pages.jsonl, data/gbp-match.json (only
verified rows), data/gbp-dfs.jsonl, data/locator-tests.jsonl, data/proof.jsonl, data/psi.jsonl, data/maps.jsonl,
data/organic.jsonl, data/ai.jsonl, data/reddit.jsonl, evidence/<area>/... Note any join-key quirks (ids spelled
differently between files: join on a normalised key in audit.py).>

## Slides (one finding each; every number computed from the files; titles about 8 words, plain)
Contents: 01 The audit · 02 Store finder · 03 Store pages · 04 Google listings · 05 Store data · 06 Local search ·
07 Reddit and Quora · 08 AI answers · 09 Plan (adapt names in CONTENTS; drop a section with no finding).
1. Cover (Locus lockup x brand logo, burgundy). 2. Contents. (Both come from build.py.)
01 The audit: the network (stores per city, bars), what we checked (one row per source).
02 Store finder: city/PIN search results with the screenshot; proof chains for wrong links (card with the button
   outlined -> where it lands); directions buttons classified; reviews on pages vs Google (paired bars).
03 Store pages: right / wrong / missing Google link (named lists + dot grid); markup that names another store (table
   + a real markup excerpt, outlined); phone page speed with one line on why it matters.
04 Google listings: only problems (website buttons that skip the store page, unanswered reviews, missing hours).
05 Store data: phone (and address) agreement across sources (dot rows, one dot per store); 1-2 store cases with
   evidence_cols (finder / page / Google side by side, differing values washed burgundy).
06 Local search: rank heatmap, cities x non-branded searches from the city (Google's map box); name rival brands
   when the data shows them winning, never directories.
07 Reddit and Quora: local "where to buy" threads, who gets recommended, the brand named or not; complaint threads
   only as proof of a problem.
08 AI answers: per city question, which of the brand's stores each engine names (dots); one real answer shown.
09 Plan: recap of six FACTS (big serif numbers) -> six fixes (fix / how Locus does it / measured by) -> how Locus
   handles every store (Collect, Understand, Act, Show) -> the engine slide (optional) -> close (brand only, no pricing).
Appendix: every search and AI question, and every listing checked.

## Hard rules
- Cream background; palette ink / burgundy / status green-amber-red; no gradients on content slides; no new accent
  colours. "X of Y" only where a chart shows the count; sample sizes in a starred footnote; one short source line
  with the date; real logos only; no revenue, investor or annual-report slides; FACTS feed the recap.
- Problems, not praise: no "X is solid / already / well kept" titles or slides (the build refuses them).
- Every finding slide links its proof (live pages a reader can open); the build refuses one without.
- Every number via the parts from the files. If a number in this brief disagrees with the files, the files win; say so.
- Never name a company that owns or is buying the brand as a "competitor" or "rival"; say what the customer sees.

## Check your own result
Build, screenshot every slide, look at every one: overflow, clipped text (contents page, long titles), empty
charts, missing images, a title on two lines. Fix and rebuild. Do not export the PDF; that happens once, after review.

## Finish
Reply with: slide count, one line per slide (title), slides dropped or added and why, numbers that differed from
this brief, and anything you could not compute.

# Scout briefs

One brief per lane. Copy the ones the audit needs into the audit folder, replace every `<placeholder>`, and send
each to its lane. Placeholders: `<Brand>`, `<brand-slug>`, `<category>` (what they sell: mattresses, tiles...),
`<locator URL>`, `<store-page domain>`, `<cities>` (the 8 audit cities), `<audit>` (the audit folder, e.g.
`~/Downloads/<brand-slug>-audit`), `<date>`, `<N>` (stores), `<rival brands>`.

| Brief | Lane | Writes |
|---|---|---|
| BRIEF-research.md | research scout | data/research.md |
| BRIEF-browser.md | browser scout (finder, listings, page speed) | data/locator-tests.jsonl, gbp-browser.jsonl, psi.jsonl |
| BRIEF-gbp.md | browser scout, listing per sampled store (large networks) | data/gbp-<half>.jsonl |
| BRIEF-nap.md | browser scout, the same fields in every source | data/nap.jsonl |
| BRIEF-microsites.md | crawler + browser, store pages and page speed | data/microsites.jsonl, psi.jsonl |
| BRIEF-dataforseo.md | DataForSEO lane (handles credentials and spend) | data/gbp-dfs.jsonl, gbp-match.json, maps/organic/ai.jsonl |
| BRIEF-proof.md | browser scout, proof chains for the finder's wrong links | data/proof.jsonl, evidence/proof/ |
| BRIEF-deck.md | deck builder (Claude Opus or Sonnet) | deck/ |

Small network (under ~100 company stores): BRIEF-browser covers the finder and every listing; skip BRIEF-gbp.
Large dealer network (thousands): build a stratified sample, two BRIEF-gbp lanes on its halves, BRIEF-nap, BRIEF-microsites.

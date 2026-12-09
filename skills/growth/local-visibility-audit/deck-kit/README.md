# Deck kit

The engine for local-visibility audit decks. Try it: `python3 -I build.py --demo && python3 -I shoot.py --demo`
(fake brand, 29 slides, screenshots in demo/screenshots/).

| File | What it is | Edit per client? |
|---|---|---|
| build.py | helpers (`slide`, `section`, `img`, `evidence_cols`, `proof_chain`, `share`, `FACTS`...) and the checks | never; improve it in jstack |
| render.py | the design system: CSS for every component, and `render()` | never; a deck-only style goes in a new prefixed `CSS +=` block at the end |
| audit.py | the data section: brand, date, CONTENTS, check settings, data files, live-link helpers | yes, rewrite |
| parts/*.py | one file per section, run in name order; here, templates on fake data | yes, rewrite |
| assets/ | Locus lockup and platform logos; add the client's official logo | add the logo |
| shoot.py, share.py, pdf.sh | screenshots, self-contained HTML + PDF, PDF + previews | no |
| demo/ | fake data and placeholder screenshots for the demo | delete in a client copy |

How to start a deck, what each check does, and the rules the parts follow: the skill's SKILL.md ("Deck kit").

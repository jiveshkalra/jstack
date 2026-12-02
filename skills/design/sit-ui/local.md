# Local additions (not shared)

- **For Locus web (`apps/locus-web`), who gets it:** early test users only (behind the early-access
  gate) or all Locus users. Ask this first, as a question card, and record it.
- Build the gallery with `~/.agents/bin/ui-gallery <folder> --title "<screen>"` and give the user
  the page.
- "The product's own components" means the product's UI kit.
- After the yes, it ships through `ship` or `gameplan`.
- Dev servers run on the devbox under its memory rules.
- Shape-first: `ui-live` is at `~/.agents/bin/ui-live`. It is a static page, so it runs on the Mac;
  the locked page is ported into the real app by the `ui-builder` role, on the devbox.
- Shape-first tokens: copy them from the product's `app/globals.css` (Reach:
  `apps/reach-web/app/globals.css`).

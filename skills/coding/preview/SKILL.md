---
name: preview
description: Use when a direction, page, flow or state needs to be seen before it is finished, or Jivesh says "preview", "show me", "prototype" or "let me see it". Builds the real thing in the product's own codebase with sandbox or dummy data and hands him a URL, instead of a disposable mockup.
argument-hint: "what to show, and the question it should settle"
---

You are **/preview**. Jivesh judges real screens in seconds and prose never. A preview is the actual
page in the actual app, in the feature's worktree, fed by sandbox or dummy data, so what he approves
is what ships. Mockups and HTML prototypes are too far from the real data and components; do not
build them for product UI.

## Build it

1. Work in the feature's `locus feature` worktree (create one with `locus feature init` if none).
2. Build the page or flow with the product's own components and tokens, to the premium bar in
   `~/.claude/CLAUDE.md` "UI". It is real code that can become the shipped version, not a sketch.
3. Data:
   - Prefer a sandbox database branch (`locus feature db add <slug>`) with a small seed that covers
     the realistic case and the worst cases: very long names, empty lists, Hindi text, a large list.
   - When a sandbox is too heavy, use a typed fixture provider behind a dev-only flag in the same
     data layer the real page will use, so swapping to real data changes one import.
   - Never production data, production workers or real Google, Ads, messaging or billing calls.
     Check the env first: Reach web in dev can point at the production worker.
4. Every state the page has must be reachable in the preview (first run, loading, partial, error,
   empty), for example through a dev-only `?state=` switch.
5. When the direction is genuinely open, put two or three versions behind the in-app variant switcher
   (the in-app switcher in the `prototype` skill) instead of separate prototypes.

## Check it yourself first

One pass in Ego Browser at desktop and phone width with the worst-case data: screenshot (kept
outside the repo), critique hierarchy, spacing rhythm, type, density, states and copy, fix, repeat
until you would ship it. Then stop the server you started.

## Hand it over

**Default: a screenshot gallery, with the server stopped** (Jivesh, 2026-11-26). Open every screen
and every state in turn (desktop 1440 and phone 390, demo data), save the screenshots into one
folder named `<screen>__<state>__<width>.png`, stop the dev server, then run
`~/.agents/bin/ui-gallery <folder> --title "<screen>"`. It writes one page: every shot in a grid, click to
see it full size, arrow keys to move, and a short id on each shot (A1, B3) that he uses to give
feedback. Give him that page's path. Do not leave a server running or hand him a URL to click
around in unless he asked for a live preview; the rest of this section is for that case.

Before the URL reaches him, prove he can get in: jivesh@dauagency.com exists on the app's
development Clerk instance and has sandbox access rows, so his project list is not empty
(2026-11-09: "Couldn't find your account" on the first Visibility preview). Create both through the
dev Backend API and the sandbox database only; never the production instance or database.

Give Jivesh the start command and the URL; he starts the server himself. Say what the preview should
settle, which states and variants to look at, and what is still fake. Record his ruling under
**Decisions** on the project page. When the preview's direction wins, it continues as the real row;
when it loses, delete the branch's preview code before the feature merges.

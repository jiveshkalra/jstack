---
name: prototype
description: 'Use when Jivesh says "prototype", "preview", "show me" or "let me see it", wants to work out a screen or UI piece together, asks for versions to flip through ("make 4 variations"), or work needs to be seen before it is finished.'
---

# Prototyping

Two ways to run it. **Together** is the default. **Flip-through** only when he asks for a set of
variations of one small piece.

When invoked with nothing to prototype, reply only: "Ready. What are we working out, and do you
already picture it?"

## Why the default changed

The old flow chose the directions for him: models sketched ideas, another model culled them, and he
first saw anything when three finished variants existed. He rejected all of them, rounds were slow,
and the session ended on an average screen. The design idea has to come from him or be found with
him, cheaply, before anything is polished. The agent's job is to draw fast and listen, not to guess
what is in his head.

Three rules follow, and they outrank everything below:
1. **His picture leads.** A reference, a sketch or a described layout from him is the starting
   point. Draw its structure first: parts, order, grouping and words in grey boxes. His drawn
   sizes and proportions are accidents of drawing, never copied. Your own ideas are offered beside
   it, never instead of it.
2. **Rough before polished.** Nothing is styled until the layout is locked.
3. **One named change per round.** Never re-roll the whole thing from a reaction.

## Together

### 1. Brief (one card, at most four questions)

Read the current screen, its code and its real data first. Never ask what you can find out. Then ask
only what is still open, through the question tool, your best guess first:
- **The job:** who uses this and what they came to do or find out.
- **The content:** write the list of what must be on the screen yourself, from the real data. He
  strikes and adds.
- **His picture:** does he have a reference from another product, a rough sketch, or a layout in
  words? Ask for it. When he gives an image, read it yourself and say its structure back in three
  lines before drawing, so a misread is caught in seconds.
- **Fixed and free:** what must stay (data, behaviour, a neighbouring screen) and what is open.

Skip any question his message already answered. Write the brief back in six lines or fewer. That
text travels with the work.

### 2. Rough layouts (on his screen within ten minutes)

One self-contained HTML file. Grey boxes, system font, no colour, no icons, no product components,
no dev server. Real labels and content shaped like the real data, because lorem ipsum hides whether
a layout works. Three or four layouts, labelled A to D, each full width, one under the other.

- If he gave a picture: **A is his idea, with his structure** (parts, order, grouping, words; grey
  boxes, so "faithful" means structure only). The others each change one thing about
  the structure (what comes first, how things are grouped, how dense it is), with a one-line reason.
- If he gave none: each layout starts from a different answer to "what does this person need
  first", stated in one line above it.

Open the file in his browser yourself. Then ask with a card: pick one, mix parts ("header from A,
table from C"), or none. On "none", do not redraw: ask which region is wrong, one region at a time,
with your own guesses as the options.

### 3. Steer (rounds of minutes)

- Change only what he named. Say back in one line what changed.
- Label every version (B2, B3) and keep the earlier ones in the file so he can go back.
- An idea of your own goes in as one extra labelled alternative, at most one per round, and never
  mixed into the version he asked for.
- Keep a running list of decisions, one line each, with his reason when he gave one.
- When words run out, show the same part two ways side by side and ask which is closer.
- Three rounds without getting closer means the brief is wrong. Stop drawing and go back to the job.
- **Council checks defects, never taste** (Jivesh, 2026-12-08). An AI council judging AI-built screens
  drifted the Reach v2 rounds into slop within two rounds: a decorative gradient behind the score,
  stock icons pasted into award medals, a phone layout stretched to desktop, more mechanisms per
  "fix". So reviewers only catch defects: overlap, clipping, contrast, tap size, broken states,
  contradictory sample data, and anything that reads as fake. Direction, look and what to add come
  from him and his references. A "should" that adds a mechanism or decoration is declined by
  default. Never apply a reviewer's design idea that he has not seen.
- **Leave the prototype early.** Once he has picked a direction, build it in the real app with the
  product's kit and API-shaped data (labelled samples where real data does not exist yet), so he
  judges the real thing. HTML prototypes are for picking a direction, not for polishing one.
- **Keep him in the loop anyway** (same day: "I want to be in the loop on whatever you make so I can
  quickly guide you"). After every lane report and every council round, send a short update: 2–3
  screenshots, the scores, what is being fixed, marked work in progress. Never wait for a reply;
  fold in whatever he says.
- Every builder lane gets the same restated problem statement (who, what is wrong, what we solve,
  the bar, what it is not, what done looks like), so parallel lanes cannot drift apart.

### 4. Polish the locked layout, once

Only now build it properly: the product's own components and tokens, real states, desktop and
phone. The styled build takes its structure from his picture and its look and motion from the kit
and the `ui-builder` craft bar, never from his drawn proportions. New or design-bearing screens go through the `ui-builder` role. Before showing it, put it
next to two existing screens of the same product; if it could belong to any product, it is not
done. Show a screenshot gallery, each shot labelled.

Feel questions (density, type size, what is emphasised) use the same loop as step 3: two crops side
by side, one change per round. Never a full rebuild.

### 5. Handoff pack

One page a teammate can read and a builder agent can build from:
- the brief;
- labelled screenshots of the final screens and states;
- the decisions, each with why;
- the pieces: each part of the screen, the data it needs, its states;
- what is fixed and what is free for the builder to decide;
- open questions.

A builder's brief links this page as its acceptance test. Never touch production code before this
point; the prototype file is thrown away once the real screen ships, unless he asks to keep it.

## Flip-through

For one small piece ("a toast", "the pricing card", "a hold-to-delete button") when he asks for
versions to compare. One thing per run; if the ask spans several components, pick the single most
important one, say which, and offer the rest as later runs.

1. **Agree the directions first.** List three (up to five on request), each with a name that
   describes it ("Quiet", "Dense", "Editorial"; never "Option A") and the one axis it explores:
   layout, density, personality, motion or interaction. Two that differ only in colour or copy are
   one direction. Ask him to approve or change the list before building. He chooses the directions;
   you do not cull them for him.
2. **Recon.** Stack, tokens, the product's personality, and where the piece renders (background,
   neighbours, sizes). Variants share the product's tokens and should look shippable tomorrow.
3. **Build.** Every variant fully works: real interactions, real motion, product-shaped content. No
   dead buttons. In a project with a dev server, an isolated route (`/prototypes/<slug>`), one file
   per variant plus a small harness; otherwise one self-contained HTML file. Nothing in production
   imports from it.
4. **Picker.** Markup, styles, keys and placement come from [PICKER.md](PICKER.md), verbatim. Its
   look is not a design decision. Show one variant at a time, full size, in realistic surroundings;
   switching is instant, with no animation.
5. **Check and hand over.** Flip through every variant yourself, with a clean console and a
   screenshot of each. Then a table: variant, axis, when it is the right choice, its cost. Do not
   pre-pick. Say where it runs and the keys. The choice is his.
6. **After the choice.** `keep <variant>` integrates it by the project's conventions and deletes the
   prototype surface (`leave the picker` keeps it). `riff <variant>` keeps the harness and builds a
   new set around that direction.

## In-app variants (inside the real running product)

When the variants must be compared inside Jivesh's real product shell, not on a separate prototype route, use the fixed in-app switcher instead of the picker. It is already ruled on: rebuild it verbatim from `reference/variant-switcher.tsx` and `reference/use-variant.ts`, edit only the `VARIANTS` array and the storage key (React + Tailwind; port classes literally for other stacks), and mount it once at the app shell. Spend the design effort on the variants.

- It is throwaway scaffolding: dark pill, dashed magenta border, monospace, bottom-centre, above everything. Never mistaken for product UI.
- First option is always the baseline, labelled `Current` / chip `NOW`. Every variant carries a one-line thesis under its name. Chips are clickable; `←`/`→` cycle, ignored while an `input`, `textarea`, `select` or `contenteditable` has focus.
- State in `localStorage` plus a URL param (param wins on load). Hidden unless `NODE_ENV !== 'production'`.
- Vary structure, not palette; if two theses are interchangeable, redo one. Use the product's theme tokens, never hardcoded hex. Every variant must be good narrow/collapsed. Share small pieces, never a layout wrapper.
- Real data for live product claims; labelled local fixtures ("Sample data", dev flag, local only) are allowed to compare populated, sparse and empty states.
- Own worktree on a throwaway branch; the winner is rewritten properly, prototype code is never promoted.
- Handover: local URL, the shortcut, each variant's thesis in a table, and whether a screenshot pass was run. Compiling is not looking.

## Preview (the real page with dummy data)

When he says "preview", "show me" or "let me see it", or work needs to be seen before it is
finished. Jivesh judges real screens in seconds and prose never. A preview is the actual
page in the actual app, in the feature's worktree, fed by sandbox or dummy data, so what he approves
is what ships. Mockups and HTML prototypes are too far from the real data and components; do not
build them for product UI.

### Build it

1. Work in the feature's `locus feature` worktree (create one with `locus feature init` if none).
2. Build the page or flow with the product's own components and tokens, to the `ui-builder`
   craft bar. It is real code that can become the shipped version, not a sketch.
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
   ("In-app variants" above) instead of separate prototypes.

### Check it yourself first

One pass in Ego Browser at desktop and phone width with the worst-case data: screenshot (kept
outside the repo), critique hierarchy, spacing rhythm, type, density, states and copy, fix, repeat
until you would ship it. Then stop the server you started.

### Hand it over

**Default: a screenshot gallery, with the server stopped** (Jivesh, 2026-11-26). Open every screen
and every state in turn (desktop 1440 and phone 390, demo data), save the screenshots into one
folder named `<screen>__<state>__<width>.png`, stop the dev server, then run this skill's
`bin/ui-gallery <folder> --title "<screen>"` (linked as `~/.agents/bin/ui-gallery`). It writes one page: every shot in a grid, click to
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

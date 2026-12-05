---
name: html
description: 'Use when Jivesh asks for an HTML page ("brief me", "html", "decision sheet", "show me the plan"). Architecture diagrams in it use `stack-diagram`.'
---

## First: does this need a page at all? (Jivesh, 2026-11-08: "I drown in HTMLs")

Make or update a page only when one of these is true:

1. He asked for a page.
2. A decision with real trade-offs he must see (a feature's direction, a UI or pricing fork, a
   gameplan decision sheet).
3. A big project's single living plan. Update its one file; never start a second page for it.

Everything else is one line on today's page plus a short chat message:
`~/.agents/bin/today add <needs-you|decided|live|problem> "<one plain line>" --source "<who>" [--link URL] [--undo "how"]`.
That covers status, triage, audits, explainers, review results and every call you made with a
default. `today open` shows the page. Never wait for him to read anything; keep working.

# html: one page Jivesh reads and answers

Every page is laid out for its own content; no two need look alike. It tells him what is happening and how it connects, and, only when something truly
needs him, lets him answer inline and copy every answer back in one click.

His words, 2026-10-13: "I just get an overview of how things are going to connect and what things
are going to be made. Anything that actually depends on me or … has a big impact will be the things
I'll need to reply to directly in an HTML plan or HTML review." And: "in that brief I want something
like the HTML plan thing that I can just give input to. That gets missed."

## Files in this skill

- `template.html` holds the palette, a parts bin of components, and the Your calls script. Take the
  palette (`:root`) and the calls block and script as they are. Everything else in it is optional:
  use a part when it fits the content, and write new layout CSS when it does not.
- **Architecture diagrams use the `stack-diagram` skill's look by default** (Jivesh, 2026-11-26: "I
  really love the stack diagrams ... as the default architecture diagrams in all my htmls and it should
  be clickable"): logo tiles on a grid, grouped boxes, labelled arrows. `stack_embed.py` puts a built
  diagram into the page and makes every tile clickable: a drawer says what that step does, the steps
  inside it, what comes in and goes out, and where it lives in the code. It refuses a diagram with a
  tile that has no details. See "Architecture breakdowns" below.
- `arch_diagram.py` draws the older swimlane map (`arch_diagram.py example > map.json`, then
  `arch_diagram.py build map.json`; no coordinates needed). Use it only when a map is too dense for
  tiles: dozens of boxes that each need lines of routes and tables.
- Delegating a page to another agent: tell it to read this SKILL.md. The palette is fixed; the
  layout is the agent's to design.

## Process

1. **Gather facts before writing.** Read the conversation for intent and rulings. Confirm mechanical
   facts against reality: `git status`, `git log --oneline -15`, `gh pr view`, CI and release runs,
   the Notion project page, running agents or tasks. A fact you cannot confirm is written `unconfirmed`.
2. **Design the page for its content** ("What goes on a page" below). Nothing goes in without real content.
3. **Sort every open decision.** Decide it yourself with a default and record it, unless it is high
   impact (next section). Only high-impact calls reach the page.
4. **Write the file** with the Write tool (the shell may be TCC-blocked from `~/Downloads`):
   `~/Downloads/locus-html-plans/<slug>-<YYYY-MM-DD>.html`. Slug: short kebab topic, such as
   `reach-ai-visibility-plan`. A page updated later the same day overwrites its own file.
   Never `/tmp`, never the session scratchpad: both are wiped, and plans were lost that way.
5. **Run the preflight** (below), then `open <absolute path>`. If `open` is blocked, give the path.
   An inline render or file-share tool may supplement the file. It never replaces it.
6. **Mirror to Notion** when the work has a project page (below).
7. **In chat**, give one or two lines: the path, how many calls need him, and what proceeds now.
   If there are no calls, keep working. Do not wait for him to read the page.

## What goes on a page

Design the page for what it has to explain (Jivesh, 2026-11-27: the fixed structure made every
page "the exact same report ... dull and tiring"; he likes the colours). Use the `frontend-design`
skill for layout and type, on the house palette. Before writing, ask what one picture would make
the point (a time chart, a before and after, the thing drawn), and build the page around it;
tables and cards are for content that really is tabular or parallel. Number things only when they
are a sequence.

`parts.css` (beside this file) holds layout pieces from earlier pages: a serif reading column, a
time chart, a numbered ladder (with an optional status per step), before and after rows, a proof list,
side-by-side panels, three big numbers with their sources, a staircase drawing of steps that stand on
each other, a red stop box for a blocker the reader must not miss, and a "not known yet" list. Paste
only the ones a page needs after the template's styles, and write new ones when the content
calls for a picture that is not there. It is a parts bin, not a layout to repeat: two pages in a
row should not look the same.

Only these are fixed:
- **The short version first:** a few sentences a reader can stop after, ending with "N calls need
  you" linked to them, or "No calls need you; work proceeds."
- **Plain words.** When he has to understand a problem before deciding, write it the way a `sit`
  session runs: the problem in everyday words with one real example, why it happens, the ways to
  solve it with what each gains and costs, your pick, then the calls. Explain a term the first
  time, or do not use it.
- **How it connects** for systems, pipelines or data flow: a clickable `stack-diagram` (see
  Architecture breakdowns).
- **Claims carry their proof**, and what is unverified says so.
- **Your calls** (below) when something high impact needs him, and a last line with the date and
  sources.

## Architecture breakdowns

**Default for every plan that involves systems, pipelines, engines or data flow** (rulings 2026-11-09
and 2026-11-26). The Overview's "how it connects" is a `stack-diagram` skill diagram embedded with
`python3 ~/.claude/skills/html/stack_embed.py built.html details.json`, so every tile opens a drawer
with what that step does. Today and target are two separate diagrams. Never plain flow-lane cards, and
the `arch_diagram.py` swimlane map only when the map is too dense for tiles. Flow-lane cards remain for pure UI or process plans
with no systems behind them. Also use when he asks how things connect, for an architecture diagram, a
deep dive, or "exactly how X works step by step". His bar (2026-10-21) was the Locus Intelligence architecture page: one system map he can
read in a minute, then every arrow, table and prompt traceable to a file and line.

1. **Facts first, from traces.** Send read-only scout lanes to trace each subsystem with `path:line`
   (routes, functions, tables, triggers, thresholds, prompts). Save their reports beside the page's
   generator (for example `<project>/arch/*.md`). Nothing on the map comes from memory.
Before proposing new components, trace the existing equivalent workflow and reuse its owner. Show
the simple user-to-result path on the overview; put tables, retry bookkeeping and execution safeguards
inside the owning block's drawer rather than drawing each as a new service.

2. **Build the map from a spec, don't hand-write it.** `python3 ~/.claude/skills/html/arch_diagram.py
   example > map.json` gives the shape: lanes (columns, in the order data flows), boxes, arrows. Every
   box carries `what` (one or two plain sentences), `steps` (what happens inside, in order) and `code`
   (`path:line` from the trace); every arrow carries `what` travels. `arch_diagram.py build map.json`
   lays it out, routes and numbers the arrows, and prints the HTML to paste: legend, map, arrow table,
   a drawer per box, and the CSS and script. A JSON list of specs builds today and target in one go.
   `--page /tmp/map.html` writes a standalone page to look at before pasting. The build fails with the
   missing field named when a box would not be clickable. Hand-placed `box()` and `arrow()` calls in a
   Python generator are only for a map the automatic layout cannot draw.
3. **The system map** (`arch_diagram.py`): swimlane frames per deployable or layer, in the order data
   flows (Google + GCP, workers, Postgres, web app, people), with pure shared packages as a band along
   the bottom. Each box has the real name as its title and 2-4 short lines of real routes, functions or
   tables. Every arrow is numbered. Locked write paths are dashed red, code imports dashed olive. Put a
   legend in words above the map.
4. **Under every map, an arrow table** (`arrow_table()`) in `<details>`: number, from → to, what
   travels, code `path:line`.
5. **Today and target are separate maps.** A proposed direction gets its own part: its own map and arrow
   table, the contract (types) it introduces, and a table of what changes.
6. **Then step by step, per engine or flow:** flow lanes for the run order, a module table (what it
   reads, what it proposes, its thresholds), and only the extra diagrams that carry facts: a state
   machine for the main record, a timeline for data windows.
7. **Data model:** one table row per table: migration, what one row is, key columns, key constraint.
8. **Any AI call:** the full prompt stack verbatim (system, user, schema), and one real request and
   response. Rebuild them through the code's own functions on real data, and run them through its
   validator. Say which model actually answers today, and what is only planned.
9. **Show what the user would see:** when the direction changes a screen, draw it in `.screen` frames
   with real data, labelled as a drawing, next to today's stored output.
10. **Check the drawing:** screenshot at desktop and 390px wide. Zoom in on every arrow label: no circle
    on a box title or on another circle, and no arrow ending inside a box. The SVG scrolls inside
    `.svgbox` on a phone.


### Click through the architecture

Every semantic block in an architecture diagram is clickable, including overview maps and diagrams
inside individual technical findings. Clicking opens a right-side drawer with the internal flow; it must not
merely jump to a paragraph or a source file. Keep the overview easy to scan, then reveal depth on demand.
Each panel contains:
- A source-grounded flowchart of the steps, decisions, failure branches and outcomes inside that block.
- A visual code structure: deployable/package → module → real function or route, with input/output and
  DB, queue or provider boundaries. Link exact source lines and include a short real code slice when useful.
- The failing boundary and evidence status, then a separately labelled proposed flow where relevant.
Unknown internals stay unknown. Proposed components show intended placement and contract, never invented
implemented functions. Leaf flow steps can link to exact source; they do not need infinite nested panels.

Use `box(..., detail_id="unique-panel-id")`, `detail_panel()` and `internal_flow()` from
`arch_diagram.py`; include `DRILLDOWN_CSS` and `DRILLDOWN_SCRIPT`. Put `data-arch-code` on each
panel's code-structure container. `box()` rejects a missing detail target. Call
`validate_drilldowns(full_html)` before saving: it rejects static blocks, missing/incomplete panels and
duplicate IDs. Group a map and its panels in `.arch-explorer`. Use the shared native-dialog drawer: right-aligned
on desktop, full-width on phones, scrollable internally, with a sticky Close control. Keep the diagram
and page scroll position unchanged. Support keyboard focus containment, Escape, backdrop close and focus
return. In a long embedded document, anchor the drawer beside the clicked block when the host viewport
is unavailable. Never reveal the details at the bottom of the page.
For issue lists, show the attempted user action, current flow, failing step, smallest justified change,
and impact/proof. Explain what information or work is lost and why existing recovery does not cover it.
A chain of function names is not an explanation. Name blocks by their action and consequence; keep exact
identifiers and meaningful source excerpts in their drawers. Each proposed block explains its own change,
not a repeated copy of the whole proposal. Show the existing workflow being reused before adding components.
If the cause is unknown, visualize observations separately and show the next evidence to collect; do not
invent a failing sequence or a solution. Historical/deployed fixes and unverified recovery stay distinct.
Keep source excerpts large enough to include the relevant decision and outcome, rather than taking an
arbitrary number of nearby lines. Keep long raw evidence collapsed. A text-only technical finding is incomplete.
Preflight every block, not just the first: verify its correct panel, internal flow, code links and return
behavior at desktop and 390px, including a long function name. Verify no page jump when opening or closing. No dead click targets or duplicated panels.

## Your calls

**High impact means one of these:** product direction, money (spend, pricing, plans), real writes
to Google, Ads, GBP, messaging, calling or billing, irreversible data changes, credentials or access,
a fork that reshapes the build, or a change to something he explicitly ruled on. Anything else you
decide with a default, record under the page's Decisions, and do not ask. When he says "let me
review these", every item he named becomes a call.

Each call is one `.call` block from the template:
- `data-id` unique (`c1`, `c2` …) and `data-default` = the default in plain words.
- `h4`: the decision as a plain proposal ("Archive keywords when the trial ends").
- One or two sentences: what changes depending on the answer. Real numbers.
- A UI call carries a drawn `.screen` of the page he would land on, with real content and the click
  path. Rows that describe UI in abstract words are not reviewable for him.
- `Proposed: <b>…</b>` (never "Default": a blank call is not approval), then the Agree / Adjust / Drop buttons and the note field.

The template script persists answers per page in `localStorage`, shows "2 of 3 answered", and the
**Copy all answers** button copies plain text like:

```
Answers for: <page title>
Page: <file name>

1. <call>: AGREE
2. <call>: ADJUST: <his note>
3. <call>: UNANSWERED (proposed default, not approved: <default>)
```

If the clipboard is blocked, the text appears selected in a box for Cmd+C. Do not add download
buttons, servers or JSON sidecars: the paste into chat is the transport.

**When he pastes answers back:** apply each one, write the rulings under Decisions on the Notion
project page (or in chat if there is none), update the page only if he will read it again, and keep
working. A blank call is UNANSWERED, not approval: never act on an unanswered high-impact call; ask again in one line or keep it open.

## Notion mirror

When the work has a Notion project page, Notion stays the record and the HTML is where he reads and
answers. On writing the page, add to the project page:
- a short Overview: what gets built and how it connects, in 3-6 lines (no diagram);
- under **Decisions**: each call with its default, marked "awaiting Jivesh", plus the defaults you
  took yourself, one line each;
- one Reports line with the HTML path.
After he answers, replace "awaiting Jivesh" with his ruling. Keep the writes minimal: rulings,
status, PRs and blockers. No Notion page means no mirror; never create one just for this.

## Content rules

- Lead with the outcome; each section starts with its conclusion, then the evidence.
- Real numbers, paths, PR numbers and dates only. Never invent a plausible figure, hash or
  percentage. Unknown is written `unknown`.
- Name things by what he sees: the page name, the screen, the PR number, the sheet title. Never
  internal ids (row ids like e1/u1, task ids, agent names) without saying what they are.
- No people's names, no "X should", no key-person or ownership risk. The page may be shared.
- No optimism inflation: failed, skipped and abandoned steps appear as such.
- Short sentences, one idea each, concrete nouns.
  Tables for enumerable facts, prose for reasoning, `<code>` for every path, command and identifier.
- No emoji in headings. Title: `<Topic>: <state> (<YYYY-MM-DD>)`.

## Palette (in template.html)

Beige and cream panels, terracotta accent, olive and green for status, red for broken: the `:root`
variables in `template.html`. Keep these. Type, layout, spacing and components are free; a page
that looks like the last one is a sign the layout was not designed for this content.
A pristine copy of the pre-2026-10-23 template is `template.html.bak-2026-10-23`.

## Preflight before `open`

- No `{{` placeholder left.
- **Open it for him.** When the page passes these checks, run `open <path>` on the Mac so it is in his
  browser when he looks (Jivesh, 2026-11-26). A delegated lane does this itself. Then give the path too.
- Every in-page link points at an existing `id`.
- Self-contained: no external `href`/`src`, CDN, `@import`, `url(...)` or remote image.
- The page never scrolls sideways; wide tables, code and flows scroll inside their own box.
- The short version comes before any detail and states the calls count or "work proceeds".
- Every call has a unique `data-id` and a `data-default`; the answer bar exists only with calls, inside
  the template's `<section class="calls-section">` so it never covers content above the calls.
- Run `~/.claude/skills/html/check_page.sh <absolute path>`: it checks placeholders, external assets,
  dead in-page links and sideways scroll at 390px, without screenshots. Fix every FAIL before `open`.
  Do not screenshot a page to check it (Jivesh, 2026-12-06: screenshots of every page waste tokens);
  screenshot only an architecture diagram's arrow labels (step 10 above) or when he asks to see it.
- Grep the draft for people's names and internal ids.

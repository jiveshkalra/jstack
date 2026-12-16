---
name: gameplan
description: 'Use when Jivesh says "gameplan", or brings a feature: more than one PR, or a new screen or flow.'
argument-hint: "the direction in his words, or the URL of its Notion project page"
---

For a feature: more than one PR, or a new screen or flow. Each slice still lands through `/ship`
(full send or full stop by consequence). The orchestrator talks with Jivesh and owns the plan;
scouts read, an Opus planner lane shapes hard features, builders build (`~/.claude/models.md`).
If $ARGUMENTS is a Notion URL, read the page and resume from **Now**.

## The loop

1. **He talks.** Listen to the whole thing before planning.
2. **Restate.** In your own words: who it is for, what gets better for them, what done looks like in
   production (a screen, a row read back, a log line). Name what you are unsure of. Add the expert
   words for it, in deep mode (`restate`): the terms, the neighbouring fields, what he did not
   mention, and his direction rewritten with them; carry those words into every brief. Send this before
   any plan and keep researching while he reads. If you cannot fill those lines crisply, the intent
   is still vague: switch to the `sit` skill and come back with its finished board.
3. **Scouts research.** One scout per independent question, on `origin/main` or the feature
   worktree: what exists, what the user sees now, the sibling product, the tables, routers, workers
   and clients involved, `CONTEXT.md` traps. Each says what it could not confirm. You read their
   conclusions, not the files.
4. **Show the plan early**, while he can still correct the vision.
   - Visual or behavioural: plan by building. A quick working prototype or 2–3 real variants in the
     product's own code (`prototype` skill, including its preview mode), with sandbox data. No long document.
   - Otherwise a short plan: the outcome in production, the slices in order, the data shape, and
     your default for every decision.
   - Name the bigger version: what would make this a big win and what comes next.
   - Raise only what Jivesh keeps (CLAUDE.md § Authority: intent, shape, the pick between real
     options, the dangerous list), each with options and your default. Default the rest under
     **Decisions** and start building.
   - Only for an expensive, hard-to-reverse fork: a `red-team` lane on the plan, and one `html`
     decision page.
5. **Build, look, fix.** Builders loop: build, look at the real result (the running page, the row
   read back, the log), fix. Each row states its stopping point up front, for example "all Done-when
   items pass, at most 3 look-fix rounds, then report the largest remaining gap". Stop there.
6. **He sees the outcome**: the live page or readback, with its link.

## Slices and batches

- A slice is safe in production alone: a fix, a backend change nobody sees yet, an additive
  migration, a screen hidden behind the early-access gate. Each ships as its own PR into `main`
  through `/ship`. Stack rows under `feat/<slug>` (`locus feature row add`) only when they cannot be
  live apart, such as a shared migration chain; say why.
- The first slice gives him something to see or use. No foundation-only first batch; build the
  foundation inside the first real slice.
- One agent per batch of related tasks (models.md). Data before UI, contracts before consumers;
  batches that share files, tables or a migration chain run in sequence.
- Each row's brief, copied into its PR body: **Outcome**, **Shape** (the data shape and signatures
  it builds to), **Tasks** (files), **Owns** (file globs;
  no two running rows share one), **Done when** (falsifiable, each with its evidence and the
  stopping point), **Verification** (literal commands and browser flows). `/ship` builds to it.

## Recommenders: expert answer first

Anything that recommends or advises (optimisation engines, AI suggestions, rankings) gets its
quality gate before batch 1:
1. A lane that will not build the engine writes what a top specialist would recommend for 1–2 real
   accounts, from the raw data, with the ₹ and calls at stake per lever.
2. A scorecard script compares engine output with that answer: recall of the expert levers, ₹ share
   covered, share of one-click items with full current → new values, duplicates per subject, facts
   from unverified sources. Calibrate it on the first run to within 1 point of a human audit.
3. The first batch is the smallest slice that moves the score on one account. Nothing scales out
   until its slice scores 7+. Each row's Done when names the scorecard numbers.

## The project page

One page per feature, made at step 2, in the Locus Intelligence database
(`collection://2f19f81a-5e05-804c-a328-000b9dbf40bb`). Properties: `Status`, `Priority`, `Product`,
`Worktree slug`, `Start date`, `End date`. Body, each part rewritten in place:

- **Intent**: 3–5 lines on what he wants and why, then your intent line (CLAUDE.md § Acting).
- **Decisions**: dated one-liners. Open questions for him as a short list on top.
- **Plan**: phases and rows, each with status and PR link.
- **Ideas**: parked ideas, one line each.
- **Now**: 3–5 lines: running, next, unverified.

No raw-words toggle, input ledger or reports log: proof (commits, CI runs, logs) stays in the PR.
Update the page when a phase, decision or row status changes, not at every step. When the last
slice is in production, set `Status` `Done` (never move the page) and run
`locus feature cleanup <slug>`.

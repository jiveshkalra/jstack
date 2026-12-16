---
name: ui-council
description: 'Use ONLY when Jivesh says "ui council" or "ui council <number>": screenshot every screen, have the council score them, fix and repeat.'
argument-hint: "the screen or flow, and optionally the target score (default 8)"
---

# ui council

The council judging screens from the gallery, so the agent can improve a UI on its own before he
looks. Everything about the council itself (the two cheap reviewers, blind briefs, the round cap,
turning findings into actions, the optional final round on Opus or Sol) is in the `council` skill.
Read it and follow it; this file only adds what is specific to screens.

## The loop

1. **Capture.** Open a preview server, screenshot every screen and every state with demo data
   (desktop 1440 and phone 390, light; dark only if he asked), stop the server, and build the
   gallery: `~/.agents/bin/ui-gallery <folder> --title "<screen>"`. Each shot gets an id (A1, B3).
2. **Judge.** Both reviewers, blind, read the screenshot files in gallery order and judge them one
   by one. They look at pictures; they do not run the app. That keeps a round cheap.
3. **Act.** Turn the findings into the action list (`council` skill). For screens, findings on one
   screen usually point at one thing wrong with its design: fix that, not each remark.
4. **Recapture into a new folder** (`round-2`, `round-3`) and build its gallery, so each round's
   screens stay comparable. Run the next round on the new gallery.
5. **Stop** on a pass or at the cap, exactly as the `council` skill says. Then give him the final
   gallery, the scores per round and the action list.

## What the reviewers are told

No checklist and no style to match. They are told what the screen is for, restate the problem
themselves, and then look. A design is judged against the job it has to do, not against taste.

```
Review only. Do not edit, commit, push or start subagents. Do not run the app.
These are screenshots of <product> <screen>. Who uses it: <...>. What they come to do: <...>.
What the owner asked for, in his words: <his words, not your fix list>
First, before opening any image, restate the problem in at most 4 lines: who it is for, what they
come to do, what is hard about it, and what a great screen would let them do at a glance.
Then judge every shot against that restatement.
Open each image in this folder, in this order, and look at it properly before the next one:
<absolute folder path>
<A1 file name: what state it shows>
<A2 ...>
Judge each as a new product shown to a stranger, not against the rest of this app.
For each shot: in one line, what a first-time user would understand and do; then what is weak, if
anything (at most two points, each naming the exact place on the screen).
Then, at most 7 findings for the screen as a whole, most important first:
RESTATEMENT: <your 4 lines>
SCORE: x/10 (halves allowed)
F1 [blocker|should|nit] <shot id, where on it>: <what is wrong>. Fix: <suggestion>
```

## What a screenshot cannot show

Hover, focus, motion, loading and anything that needs a click are not judged from stills. Say so in
the report. For a design-bearing screen a still-screenshot council is not enough: the review drives
the running page and records a short clip (costs several times more). Score four things: has what
the sketch has; feels premium; motion and flow; no wasted space. Never score matching the sketch's
proportions. Reviewers fix polish and never redirect his structure.

## Report

If a reviewer's restatement misses the point he made, its score is not trusted: fix the brief and
rerun that reviewer; it does not count as a round.

The final gallery path, then per round: Sonnet and Terra scores and the actions with their states.
Name the shots that are still the weakest by id. Do not call the UI good because it passed; say
what you would still change.

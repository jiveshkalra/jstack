---
name: teach
description: 'Use when the user says "teach me", asks "how does X work", where something lives, or "why does X work this way" / why a decision was made. Explains; changes nothing.'
argument-hint: "the change, system, PR, flow or decision to understand"
---

If a `local.md` sits next to this file, read it and follow it: it holds this setup's own additions.

Adapted from pstack's `teach`, `how` and `why` (Lauren Tan). The goal is that the user understands
it, not that anything changes. This is how they keep ownership of a system agents build. Read-only.

Pick the mode from the ask: **how** ("how does X work", "where does X live"), **why** ("why is X
this way", "why did we decide X"), or **teach** ("teach me", "help me really understand X"), which
runs how and why in parallel.

## How: from the code

1. If the scope is unclear, state your reading in one line and go; the user can redirect.
2. Send one read-only subagent (a `scout` if you have one) on the current main branch or the
   feature branch. Brief: "Explain how <X> works for a senior engineer new to this area: the parts,
   the data shapes, the runtime flow from trigger to result, where each part lives (file:line), and
   the traps. Say what you could not confirm."
3. Present its answer with light edits only. Lead with a one-sentence definition, then the flow.

## Why: from the record, not the code

1. Find where the target came in and each later change: `git log -S`, `-G` or `--follow` on the
   main branch, then the pull requests with their discussion (`gh pr view <n> --comments`), their
   project docs (intent and decisions), and agent memory rulings that touch it.
2. If the trail is thin, widen: related pull requests from the same branch, deleted docs
   (`git log --diff-filter=D --oneline -- '<path>'`).
3. Reply: the reason in one or two sentences, then the evidence, each point cited (PR number,
   commit, page). Label your own inferences "inference". Say plainly what the record does not answer.
4. Keep the confidence words as found. A hedge is a finding, not style.

## Teach: both, for understanding

1. Pick the few things they should walk away with, from why they are asking (about to change it,
   reviewing it, debugging it, new to it). Skip what they plainly know.
2. Get oriented, then run the how and why digs in parallel (two subagents); do not redo their
   digging. A small change may need only one.
3. Start with a plain definition: what the thing is, with its common name if it has one, then
   "in our product, we use it to ...". Then how it works, then why it is that way, then the edge
   cases. Explain the mechanism, never a list of functions.
4. Smallest complete answer first, two or three sentences, then stop. Add layers when they ask. It
   is a conversation: no quizzes, no "here is the tricky part", no headers that echo these steps.
5. Plain English. Keep the record's hedges intact. One name per concept.

## In every mode

- Show it: open the diff, the page or the data when that lands faster. For three or more moving
  parts, a short series of small diagrams, each redrawing the last and adding one part, not one
  diagram with everything.
- Reply with the explanation itself, never a report about what you did. End with the two or three
  threads worth chasing next.

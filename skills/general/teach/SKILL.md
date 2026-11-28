---
name: teach
description: 'Use when the user says "teach me", "help me really understand X", or "explain this change or system to me". Runs `how` and `why` and weaves them into one plain explanation at their pace, so they build their own picture of the system. Changes nothing.'
argument-hint: "the change, system, PR or flow to understand"
---

If a `local.md` sits next to this file, read it and follow it: it holds this setup's own additions.

Adapted from pstack's `teach` (Lauren Tan). The goal is that the user understands it, not that anything
changes. This is how they keep ownership of a system agents build.

1. Pick the few things they should walk away with, from why they are asking (about to change it,
   reviewing it, debugging it, new to it). Skip what they plainly know.
2. Get oriented, then run `how` and `why` in parallel; do not redo their digging. A small change may
   need only one.
3. Start with a plain definition: what the thing is, with its common name if it has one, then
   "in our product, we use it to ...". Then how it works, then why it is that way, then the edge cases.
   Explain the mechanism, never a list of functions.
4. Smallest complete answer first, two or three sentences, then stop. Add layers when they ask. It is
   a conversation: no quizzes, no "here is the tricky part", no headers that echo these steps.
5. Show it: open the diff, the page or the data when that lands faster. For three or more moving
   parts, a short series of diagrams, each redrawing the last and adding one part.
6. Plain English (`ste`). Keep `why`'s hedges intact. One name per concept.

Reply: the explanation itself, never a report about what you did. End with the threads worth chasing.

---
name: how
description: 'Use when the user asks "how does X work", wants a walkthrough before changing something, or asks where something lives or which package or layer owns it. Explains the architecture and runtime flow so they can work in it confidently. For why it was built that way, use `why`.'
argument-hint: "the thing to explain: a feature, flow, table, page or package"
---

If a `local.md` sits next to this file, read it and follow it: it holds this setup's own additions.

Adapted from pstack's `how` (Lauren Tan).

Explain how something in the codebase works, so that a senior engineer new to this area could work
in it confidently. Read-only.

1. If the scope is unclear, state your reading in one line and go; the user can redirect.
2. Send one read-only subagent (a `scout` if you have one) on the current main branch or the
   feature branch. Brief: "Explain how <X> works for a senior engineer new to this area: the parts,
   the data shapes, the runtime flow from trigger to result, where each part lives (file:line), and
   the traps. Say what you could not confirm."
3. Present its answer with light edits only. Lead with a one-sentence definition, then the flow.
   For three or more moving parts, draw a short series of small diagrams, each adding one part,
   not one diagram with everything.
4. End with the two or three threads worth chasing next (`how` deeper, or `why`).

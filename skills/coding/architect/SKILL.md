---
name: architect
description: 'Use when Jivesh says "architect this", "design the shape", or before non-trivial code where jumping straight in would lock in the wrong data shape: sketch types, signatures and module boundaries first, compare at least two shapes (an arena of models for big or contested work), let him pick, then keep the build honest against the sketch.'
argument-hint: "the change to shape, ideally with its walkthrough or Notion page"
---

Adapted from pstack's `architect` and `arena` (Lauren Tan). Shape before implementation.

1. **Trace.** A scout maps every system the change touches on `origin/main`: tables, routers,
   workers, clients, the sibling product (the repo `CLAUDE.md` "Hit every affected surface" list).
2. **Sketch two shapes.** Types, function signatures, module boundaries and the call site that uses
   them, no bodies. Prefer the shape where each piece of state has one owner, each task has one way
   to do it, bad states cannot be represented, and callers need to know least.
3. **Arena for big or contested work.** Instead of sketching alone: 2–3 runners from different
   model families get the same prompt (the walkthrough, the trace, "sketch the shape, name the
   alternatives you rejected"), each writing to its own scratch path. Runners: Codex `gpt-6.1-terra`
   medium and Claude Sonnet high (`~/.claude/models.md`); high is the effort ceiling. One read-only
   judge from a family that is not yours scores them on a 3–6 point rubric you wrote first.
   Pick a base, graft the one or two best ideas from the others by hand. Wild divergence means the
   prompt was vague: reframe and rerun, never average.
4. **He picks.** Show the shapes side by side with the trade-off of each and your recommendation.
   A shape that needs `any`, casts or a flag-soup of booleans is rejected before it reaches him.
5. **Save the sketch** on the Notion page under **Decisions** (or in the PR body for one-PR work).
   Every builder brief names it.
6. **Hold the build to it.** Before a slice closes, compare it with the sketch. An accepted
   deviation updates the sketch with who accepted it; an unaccepted one stays visible in the
   report. Never edit the sketch to justify what got built. If workarounds repeat, redesign.

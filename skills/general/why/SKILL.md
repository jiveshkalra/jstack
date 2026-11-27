---
name: why
description: 'Use when Jivesh asks "why does X work this way", "why did we pick Y", or about a design decision, regression, threshold or past incident. Answers from the record (commits, PRs, Notion pages, memory), cites it, and marks guesses as guesses. For how it works now, use `how`.'
argument-hint: "the decision, behaviour, value or file to explain"
---

Adapted from pstack's `why` (Lauren Tan).

Answer from the record, not from the code. Read-only.

1. Find where the target came in and each later change: `git log -S`, `-G` or `--follow` on
   `origin/main`, then the pull requests with their discussion (`gh pr view <n> --comments`), their
   Notion project pages (Intent and Decisions), and agent memory rulings that touch it.
2. If the trail is thin, widen: the surface `CONTEXT.md`, `docs/agents/`, related pull requests from
   the same branch.
3. Reply: the reason in one or two sentences, then the evidence, each point cited (PR number, commit,
   page). Label your own inferences "inference". Say plainly what the record does not answer.
4. Keep the confidence words as found. A hedge is a finding, not style.

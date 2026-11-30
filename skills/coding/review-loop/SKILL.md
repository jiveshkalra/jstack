---
name: review-loop
description: 'Use ONLY when Jivesh says "<model> loop" ("terra loop", "sol loop", "sonnet loop", "opus loop") or "review loop": one reviewer model, rounds until it approves.'
argument-hint: "the PR number or change to review"
---

# Review loop

Adapted from tstack's `sol-loop` (Theo Browne, MIT). Run it **only when Jivesh asks by name**; no
change gets a review loop on its own, whatever it touches.

## 0. Pick the model

The word before "loop" names the reviewer; bare "review loop" means the default. Look it up in
`~/.claude/models.md` § Review loop, which gives each reviewer its model, effort and round budget.
Take the live model id from `orchestrator_capabilities`, never a hardcoded one. If no route runs the
named model, say so and stop; never substitute another. When a cheaper reviewer returns an empty or
partial round, move up to the next one in that table and carry the ledger over.

Make the smallest changes that satisfy the reviewer and push back on scope creep. One reviewer only,
and it starts no subagents. Keep a ledger: id, severity, outcome, usage if returned (never guess).

## 1. Scope

`git status --short`. Never stash, discard or include unrelated changes; limit review to the change
paths, or stop and ask. After `git fetch origin` find the base: for a PR, `gh pr view <n> --json
baseRefName,headRefOid` (HEAD must be the PR head or ahead only by this change; base is
`git merge-base HEAD origin/<baseRefName>`); locally, `git merge-base HEAD origin/<default>`. The
change is base to working tree in those paths, plus untracked files; use the same diff command every
round. State the intent and what is out of scope in 1–2 sentences, run the covering checks, and note
missing or failing ones in the brief.

## 2. Start the reviewer

In T3: `delegate_task` every round (`role: "review"`, `mode: "async"`, a new `clientRequestId` per
round), never `t3_thread_send`. Outside T3: a native subagent of the chosen model. Do not edit the
scoped files while review runs; wait for the notice, don't poll. A timeout, error or empty reply is
not approval: cancel, confirm it stopped, restart with the ledger.

Round 1 brief (the reviewer has no history):
```
Review only. Do not edit, commit, push, comment on PRs, or start subagents.
Repo: <abs path> Base: <sha> Intent: <intent> Out of scope: <scope> Checks: <results>
See: git diff <base> [-- <paths>]; git status --short (read untracked).
Read surrounding code. Find bugs, broken callers, mismatch with intent. Skip style unless it hides
a bug. Hold to the smallest change; flag code, tests or guards the intent does not need.
blocker = intended case wrong. should = real bug callers will hit, in intent. nit = the rest.
Reply: VERDICT: APPROVE or CHANGES, then S1 [blocker|should|nit] <file>:<line> <claim>. Fix: <suggestion>
```

## 3. Answer findings

Check each finding and its severity yourself. Agree: the smallest fix (deleting or narrowing beats a
new lock, cache, helper or option). Disagree: say why with evidence (file:line, output). Nit or out
of scope: decline in one line. Re-run the checks and `git diff --shortstat <base>`; if review grew
the diff, cut first. Never agree just to end the loop.

## 4. Next round

Only while budget remains and a blocker or should is open, or behaviour code changed since the last
approval. A fresh `delegate_task` with the round 1 brief plus the ledger (`fixed:` / `disagree:` /
`declined:` with evidence) and what changed; each old id comes back `resolved` or `still open`.

## 5. Stop and report

Agreed: APPROVE on the current diff, nothing blocker or should open, no concern of your own. Stuck:
an item disputed after two replies, or the budget ends (which is not approval); show both sides in
2–3 lines and Jivesh decides (a delegated lane ends its turn with both sides and its default). For a
PR, push the candidate before the final round so the reviewer sees the exact head. PR footer:
`Reviewed with review-loop: <N> rounds with <model>. Verdict: <approved|stuck>`. Report rounds,
model, what changed, diff size before and after, fixed and declined findings, pushed or not.

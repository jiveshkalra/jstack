---
name: terra-loop
description: Use ONLY when Jivesh says "terra loop" or "sol loop" in his own words. Never start it on your own, including for risky changes. One review loop with GPT Terra by default, and GPT Sol when he says "sol loop".
---

# terra-loop (also "sol loop")

Run this loop **only when he says "terra loop" or "sol loop"** (Jivesh, 2026-11-26). No PR gets a
review loop on its own, whatever it touches.

One loop, the model is a switch:

- **Terra (default):** latest Terra from `orchestrator_capabilities`, `reasoningEffort: "medium"`,
  default tier. Budget 2 rounds; stop after round 1 if it returns only nits.
- **Sol:** use for the riskiest kinds above, when Jivesh says "sol loop", or when Terra returns an
  empty or partial round (carry the ledger over, don't restart). Latest Sol, never a hardcoded ID.
  Budget 3 rounds; extend to 5 only for security, auth, data loss or concurrency while a blocker or
  should stays open with evidence.

Make the smallest changes that satisfy the reviewer. Watch scope creep; push back. One reviewer only,
and it starts no subagents. Keep a ledger: id, severity, outcome, usage if returned (never guess).

## 1. Scope
`git status --short`. Never stash, discard or include unrelated changes; limit review to the change
paths, or stop and ask. After `git fetch origin` find the base: PR `gh pr view <n> --json
baseRefName,headRefOid` (check out only if clean; HEAD must be the PR head or ahead only by this
change; base `git merge-base HEAD origin/<baseRefName>`); local `git merge-base HEAD
origin/<default>`. The change is base to working tree in those paths, plus untracked files. Use one
diff command every round. State intent and out-of-scope in 1-2 sentences, run the covering checks,
and note missing or failing ones in the brief.

## 2. Start the reviewer
In T3 call `orchestrator_capabilities`, then `delegate_task` every round (`role: "review"`,
`mode: "async"`), saving `taskId`, new `clientRequestId` per round. Never `t3_thread_send`,
`create_threads` or `t3_thread_launch` for review. Outside T3 use a native subagent of the chosen
model and keep its ID. If no route runs the chosen model, report the blocker; never substitute.
Do not edit scoped files while review runs; wait for the notice, don't poll. Timeout, error or no
reply is not approval: cancel, verify stop, restart with the ledger.

Round 1 brief (children get no history):
```
Review only. Do not edit, commit, push, comment on PRs, or start subagents.
Repo: <abs path> Base: <sha> Intent: <intent> Out of scope: <scope> Checks: <results>
See: git diff <base> [-- <paths>]; git status --short (read untracked).
Read surrounding code. Find bugs, broken callers, mismatch with intent. Skip style unless it hides
a bug. Hold to the smallest change; flag code, tests or guards the intent does not need.
Other paths, rare cases, small perf, extra compat: nits.
blocker = intended case wrong. should = real bug callers will hit, in intent. nit = rest.
Reply: VERDICT: APPROVE or CHANGES, then S1 [blocker|should|nit] <file>:<line> <claim>. Fix: <suggestion> (stable ids)
```

## 3. Answer findings
Check each finding and its severity yourself. Agree: smallest fix (delete or narrow beats a new
lock, cache, helper, option). Disagree: say why with evidence (file:line, output). Nit or out of
scope: decline in one line. Update the ledger, re-run checks and `git diff --shortstat <base>`; if
review grew the diff, cut first. Never agree just to end the loop.

## 4. Next round
Only if budget remains and a blocker or should is open, behavior code changed, or approval does not
cover the current behavior diff. Fresh `delegate_task` with the round 1 brief, the ledger (`fixed:` /
`disagree:` / `declined:` + evidence), the same base diff and what changed. Open ids and changed
code only; each old id `resolved` or `still open: <reason>`.

## 5. Stop and ship
Agreed: APPROVE on the current behavior diff, no blocker or should open, no concern of your own.
Stuck: an item stays disputed after two replies, or budget ends; show both sides in 2-3 lines each
and Jivesh decides (a delegated lane ends its turn with both sides and your default). Budget end is
not approval. For a PR, commit and push the candidate before the final review so the reviewer sees
the exact head; push fixes and review the new head. PR footer above the model blurb:
`Reviewed with <terra-loop|sol-loop>: <N> rounds with <model>. <Terra|Sol> verdict: <approved|stuck>`
(add `on <effort>` only if verified). Report: rounds, model, what the reviewer changed, diff size
before/after, fixed and declined findings with reasons, usage if exposed, pushed or not.


---
name: full-send
description: Trigger this if the user says 'full send' (finish unattended through merge, release and production readback) or 'full stop', even as a closing "Full stop." that reads like emphasis (same work, stop at a ready, unmerged PR).
---

# Full Send / Full Stop

Jivesh is not watching this thread; your messages go unread until long after you stop. Own the work
from its current state to the end below. Only an explicit "full send" or "full stop" triggers this.

- **Full send**: the `/ship` path to production. Merge, follow the release, read production back,
  clean up. `/ship` § 5 still applies: a hidden or daily-page change ships; a change that is hard to
  undo or on the dangerous list stops at a ready PR.
- **Full stop** (said by Jivesh, an order): the same work, but stop at a ready, unmerged PR.

## What the request grants

The test methods proof needs, without asking first: browser automation, computer use, simulators,
dev servers, screenshots. Rules about how to test still apply. It grants nothing on the dangerous
list in CLAUDE.md: no force-push (a branch behind main gets `gh pr update-branch`), no production
data changes, nothing outside the repo.

## Steps

1. **Finish the change**: the smallest change that does the job, in a `locus feature` worktree
   (elsewhere, a branch off the default branch). Write the intent line first.
2. **Prove it** (CLAUDE.md § Proof): reproduce the failure, fix, watch the same reproduction pass;
   run the repo's focused checks; for UI, run the app and look. Mocked green tests are not proof. No
   way to prove it means no confidence: stop and say so.
3. **File the PR** with `file-pr`; the body follows `/ship` § 4.
4. **Land**: `/pr-babysit` (in locus-platform; elsewhere, the repo's merge method once required
   checks are green, bot findings are fixed or answered, and the branch is up to date; never
   `--admin`). Do not sit on CI: call `watch_pull_request` (`until: "merged"`) and end
   the turn; T3 wakes you when checks finish. After the merge, schedule the readback and stop.
5. **Clean up** the moment it is live: `locus feature cleanup <slug>` (elsewhere
   `git worktree remove` and the merged local branch), every dev server or watcher you started (by
   exact PID), then `unwatch_pull_request`. Never delete unmerged work or other agents' worktrees.
   If it did not merge, keep the worktree and say so.
6. **Report** per CLAUDE.md § Talking to me: PR, merge commit, release run, the production
   readback, what you cleaned up.

## When blocked

Ask only for the dangerous list, or when proof or the merge gate cannot pass and you cannot fix it.
Use the harness question tool (`AskUserQuestion`; `request_user_input` in Codex) with the PR link,
the blocker and options, your default first. No tool or no answer: leave the PR open and unmerged
and start the final message with the question. Decide everything else and list it in the report.

## Full stop

Never merge, enable auto-merge, enter a merge queue, push to the default branch or bypass
protection, and do not delegate those. Before work and before each push, disable auto-merge and
remove the PR from any merge queue. Replace steps 5–6 with a handoff: check the live PR (open, not a
draft, head, base, checks, reviews, mergeable) and give the verdict **Ready to merge**, **Waiting
for required approval**, or **Blocked** (what, what you tried, what is needed). Call
`unwatch_pull_request` before the handoff.

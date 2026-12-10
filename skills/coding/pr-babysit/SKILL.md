---
name: pr-babysit
description: 'Use when Jivesh says "babysit", "get this merged" or "ship the PR", or a ready PR needs landing without anyone watching CI.'
argument-hint: "PR number, plus the feature slug"
---

Landing a PR is mostly waiting, and CI and releases here are slow. **No agent waits.** No
babysitter subagent, no polling loop, no `gh run watch`, no Monitor on a run, no sleeping. An agent
that sits on CI stays busy for hours, and by the time something happens its context is cold.
(Jivesh, 2026-11-26.) Waiting is done by T3, which wakes a thread when there is something to do.

Not for a PR that still needs code, belongs to another session, or is a full stop (`/ship` § 5).
In a stack, only the lowest unmerged PR matters.

## Who does what

- **A builder lane (any delegated agent) stops at "ready".** It pushes, marks the PR ready so CI
  starts, and ends its turn with the PR line (URL, head SHA, "CI started"). It never waits for CI,
  never merges, never follows a release. Its work is done; its thread closes.
- **The thread that owns the PR lands it**: the thread Jivesh talks to. Delegated
  children never watch.

## Landing, for the owning thread

1. **Hand the wait to T3.** `gh pr ready <PR>` if it is still a draft, then
   `watch_pull_request` with `until: "merged"`, say in one line what you are waiting for, and end
   your turn. T3 wakes you when checks pass or fail, on a conflict, on a comment, and on merge.
   **No review bot works on these PRs.** A comment from a bot (Copilot's "unable to review" or
   quota note, Vercel preview links, any `*[bot]` or `*-reviewer` login) is never work: do not
   mention it, do not reply, end the turn. Only a person's comment that asks for a change is work.
   A wake that leaves nothing to do ends the turn with no message to Jivesh.
2. **On a wake, read state fresh** (`gh pr view <PR> --json state,mergeStateStatus,headRefOid` and
   `gh pr checks <PR>`), then do the one thing it calls for and end the turn again:
   - **Green on the exact head:** merge. Row: `locus feature row merge <slug> <row-id>`. Into main:
     `locus pr merge <PR> --repo LocusIntelligence-DauAgency/locus-platform --no-wait`. `--no-wait`
     matters: without it the command itself sits waiting for CI. If it refuses because the branch
     is behind main, run `gh pr update-branch <PR>` and end the turn; the new CI run wakes you.
     Any other refusal is reported word for word.
   - **Red:** read `gh run view <id> --log-failed | tail -80` and classify. A network or runner
     flake gets one rerun (`gh run rerun <id>`), never two. A failure in code the diff never
     touches means a stale base: `gh pr update-branch <PR>`. Every job dying at about 10 minutes
     with zero steps is runner billing: tell him. The diff's own code: fix it in the worktree (or
     send a fresh, short builder lane the failing log), push, and end the turn. Any push voids
     earlier CI and browser proof.
   - **Still running:** nothing to do. End the turn without a message.
3. **After a merge into main, do not follow the release.** Schedule one readback and stop:
   `schedule_task` with `{type: "once", runAt: <about 45 minutes after the merge>}`,
   `bindToCurrentThread: true`, and a prompt that names the PR, the merge commit, the slug and what
   to do: check the `release.yml` run for that commit; if it is still running, schedule one more
   check 30 minutes later and stop; if it failed, report the failing step (never retry or migrate
   by hand; the playbook is the repo's `docs/agents/CI-CD.md`); if it succeeded, read production
   back, run `locus feature cleanup <slug>` (dry run first), set the Notion page Status to Done if
   one was named, add the `~/.agents/bin/today add live` line, and report in under 10 lines.
   Then `unwatch_pull_request` and tell him: merged, readback scheduled for <time>.
   A docs-only merge releases nothing; the readback is "main contains the merge commit".
4. **Reading production back.** A merge is not production. The production tag lags 30 minutes or
   more, so for workers check `gcloud run revisions list --service <svc> --region asia-south1
   --project geoclarity --limit 2` (a revision created after the merge); for web `curl -sI` the
   product URL (https://reach.locus-intelligence.com/dashboard, https://app.locus-intelligence.com).

## Several PRs

Read each deploying release back before merging the next deploying PR. Better: do not have
several. Long work is stacked and reaches main as one PR (repo `CLAUDE.md`), so there is one CI run
and one release to wait for, not ten.

When several ready PRs do wait, batch them with `locus pr train <PR...>` (up to 5, one CI run).
- A train runs for up to 2 hours, so start it on the devbox, in tmux:
  `ssh locus-devbox 'cd ~/code/locus-platform && tmux new-session -d -s train1 "locus pr train <PRs> --wait-timeout 6600 > ~/.agents/logs/train1.log 2>&1; echo exit=\$? >> ~/.agents/logs/train1.log"'`
  Restarts of the agent host kill Mac background shells, nohup ones included: three trains died that
  way on 2026-12-10.
- Then schedule one check (`schedule_task`, once, about 45 minutes out) that reads the log, and end
  the turn.

## Never

Force-push, rebase, add a release-now label, dispatch `release.yml`, migrate by hand, `--force` a
cleanup, delete a branch by hand, or merge on anything but green CI on the exact head.

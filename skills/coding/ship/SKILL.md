---
name: ship
description: 'Use when Jivesh says "ship", or to take one slice or small fix from its brief to production with proof.'
argument-hint: "the row's PR or brief, or <slug> <row-id>"
---

You take one slice from its brief to production. The brief (Outcome, Shape, Tasks, Owns, Done when,
Verification) is the spec: build all of it and nothing else; extra work becomes a new row. Write
the intent line first (CLAUDE.md § Acting); it opens the PR body.

The repo owns the mechanics: `locus feature --help` and `locus pr --help` (worktrees, the stack,
merging), the root `CLAUDE.md` / `AGENTS.md` and the checks themselves (`pnpm check:ownership`). Where this skill and the repo disagree, the repo wins.

## 1. Worktree

Never the shared main checkout. A small fix: `locus feature init`; a row of big work:
`locus feature row add <slug> <id> --parent <parent> --worktree`. Check `locus feature row status
<slug>` first: a row touching the same files, tables or migration chain as one in flight waits
behind it as a child.

## 2. Build and check

You own the slice end to end: code, git, checks, `locus db` on a sandbox branch, the PR.
Production deploys and production migrations never run from a lane. Run the brief's
**Verification** literally, then the package-filtered checks; UI also needs desktop and phone
screenshots. Fix failures at the root; never skip a check. Before a fix, check `git log
origin/main` for one that already landed.

**Push once.** The PR stays a draft (no CI) until its final head: review rounds happen locally,
then one push and mark ready. Every push to a ready PR re-runs CI for everyone.

## 3. PR body

Readable in a minute: the intent line; **How it works** (data shape, trigger to result, a small
diagram for three or more parts); **Scope** (in and deliberately out); **Blast radius** for any
`packages/*` change (`/blast-radius`: each affected app and worker, "changes" or "unaffected");
**Where to look** (3–5 files); **Verification** (commands and real output, screenshot paths);
**Decisions** (where you departed from the brief and why).

## 4. Land

Decide by consequence (CLAUDE.md § Acting):

| The slice is | Do |
| --- | --- |
| Easy to undo, users don't see it | Land it, read production back. |
| Easy to undo, users see it | Land it hidden (early-access gate or org flag; unlinked for Reach). What cannot hide ships with a line in your reply saying how to undo it. Jivesh switches it on: say "<screen> ready to switch on" in your reply. |
| Hard to undo, or on the dangerous list | Stop at a ready, unmerged PR and raise it. |

- A row: `locus feature row merge <slug> <id>` merges it into its parent. The integration PR is
  marked ready only when every row has merged.
- A PR into `main`: `/pr-babysit`. A lane stops at "PR ready, CI started"; the owning thread is
  woken by `watch_pull_request`, merges with `locus pr train` (or `locus pr merge` for a lone PR), and schedules the readback.
- Review comments are work: answer each, with evidence where you disagree.
- Same failure twice: stop, write it down (page **Now** or the report), move on.

Done means live and read back, not merged. When proof only exists after a later run (a nightly job),
schedule the readback with `schedule_task` (`{type: 'once'}`, `bindToCurrentThread: false`) naming
the exact log or query and the expected result, and report `Inspector: pending (readback scheduled
<time>)`.

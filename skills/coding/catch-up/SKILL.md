---
name: catch-up
description: 'Use when the user says "catch up", "catch me up" or "catchup" on an old or cold thread: check whether the work is still needed, then drop it cleanly, or modernize it and explain it in plain English.'
---

# Catch up

Get the user back into flow on an old thread with the least effort from them, or clear the thread
out if the work is no longer needed. Judge from live state, never from what the thread remembers:
the world has moved since it went quiet.

## What "catch up" allows

Saying "catch up" authorizes, for **this thread's own work only**:

- closing the PRs and issues this thread opened;
- one handoff comment on a teammate's PR, when ours is closed in favor of theirs;
- rebasing this thread's branch and pushing it with `--force-with-lease`;
- stopping the processes and resources this thread started;
- marking the thread done, when the harness has a way to.

It never authorizes merging, closing, editing or pushing to a teammate's PR or branch, changing a
PR's base, or growing the scope. If the user's own rules ask for approval before a force-push (or
the repo has its own rebase tooling, such as a stack CLI), follow those: stop with the command
ready and ask. A project's own instructions beat this file.

Comments written for the user are short and plain: the finding, one line of evidence, a link. No
praise, filler or sign-off. Check them for secrets and private details before posting.

## 0. Find what this thread owns

Look before you act. From the thread itself, `git status`, `git log`, `gh pr list --author @me
--head <branch>` and the issues it opened, list:

- the branch, the worktree, and any uncommitted edits (those are the user's: leave them alone);
- the PR(s) and issue(s) this thread opened, with their URLs;
- the processes and resources this thread started (dev servers, watchers, tunnels, preview
  processes, temp databases or branches), each with its recorded handle: a task id, a PID whose
  command line you checked, a database or branch name.

If you cannot tell which PR or branch is this thread's, say so and ask once. Do not guess.

## 1. Is the work still needed?

Fetch `origin`, then check against live GitHub and the freshly fetched default branch:

- Was our PR already merged or closed?
- Does the problem still exist on the default branch, or was it fixed, removed or made moot by a
  newer design? Reproduce it or read the code; do not infer it from the title.
- Is a core teammate already further along: a merged fix, or an open PR that does more than ours?
- Is it still big enough to deserve the user's attention?

Choose **DROP** only when the evidence is clear. Choose **CONTINUE** when the work is still needed
or dropping is a borderline call. Age alone is not evidence, and neither is sunk effort.

## 2A. DROP: close, notify, clean up, settle

1. **Close** this thread's open PR(s) and the obsolete issues it opened, each with a one-line
   reason. If closing in favor of a teammate's *open* PR, leave the shared bug or feature issue
   open for their PR to close.
2. **Notify.** If closed in favor of a teammate's open PR, comment on theirs: ours (linked) was
   closed in favor of theirs, and please tell the user directly if theirs will not merge.
3. **Clean up** the resources from step 0, strictly by recorded handle. Never by port, process
   name or pattern. Leave shared data, anything this thread did not start, and the user's dirty
   files untouched, and list them. In T3 Code, call `unwatch_pull_request` if watching.
4. **Settle.** Only if every close and comment succeeded, mark the thread done (in T3 Code:
   `t3_thread_organize` with `settle`, as the last tool call), then post a brief receipt: what was
   closed, why, what was left. On any failure, report the blocker and leave the thread open.

## 2B. CONTINUE: modernize, then explain

1. **Check the conceptual fit.** Read what landed on the base branch since this work diverged. A
   clean rebase does not prove the idea still fits: look for changed APIs or invariants and
   deleted or moved paths. If the goal holds but the implementation no longer fits, stop before
   pushing and put the smallest credible rewrite in the explanation. (`modernize` goes deeper when
   it is installed.)
2. **Rebase** onto the freshly fetched base. Use a disposable worktree if the active one has
   uncommitted edits. Verify intent with `git range-diff`, and run the focused checks for the
   touched area. Push with `--force-with-lease` against the head SHA you saw before the rebase;
   if the lease fails, fetch and reassess instead of overwriting.
3. **No PR yet?** Rebase a clean local branch onto the latest base and leave dirty edits alone.
4. **Leave the thread open** and write the explanation below.

### The explanation

Plain English the user can scan in 15 seconds. No commit log, no diff play-by-play, no ids they
cannot act on.

- **What this is:** one sentence on the problem and why it still matters.
- **Where it's at:** the PR or issue link, what is built, the rebase or rework status, and the
  live CI and review state (read it now, do not recall it).
- **What's left:** one to three bullets, only real blockers or remaining work.
- **Next step:** one concrete action or one decision, your recommendation first. If it is a
  decision, ask it with the harness's question tool when there is one.

Lead with the verdict (`DROP` or `CONTINUE`) and the evidence behind it. Separate what you
observed from what you judge, and say what you could not verify.

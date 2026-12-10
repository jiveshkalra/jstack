# <Run name>: shared lane brief

Every lane reads this whole file first. Your task message names your lane, your files and your done-when.

## Goal
<The core problem in Jivesh's words, quoted. The measurable target. What must not regress.
Name the techniques and how each is judged ("server-rendered first data plus prefetch on hover,
judged by full-data p95"), not an adjective ("fast", "premium").>

## You may be bold
<What lanes may change: structure, data flow, schema, UI. Visible changes are made and shown with
before/after screenshots; Jivesh switches them on.>

## Size budget
<About how many changed lines and which files each lane's slice may touch. Over budget: stop and say
why before writing more. No new docs, helpers, refactors or tests the slice didn't ask for. Codex lanes
drift big; the coordinator compares `git diff --shortstat` with this before accepting.>

## Who owns what
- **<Lane>:** <exclusive files or surfaces>.
- A fix that needs a file another lane owns goes to the coordinator as a request; don't edit it.

## Where you work
<Worktree or branch rule, machine, dev server or sandbox rule, the heavy-check slot.>

## Proof
<What every claim needs: before and after from the same runner and batch, equality of outputs,
permissions untouched (direct test when a scope path changes), screenshots for anything visible.>

## Hard rules
- Secret values never enter your context, output, PR or logs.
- <Repo and run specific: production is read-only, no IAM, trash only, no force-push, spend caps.>
- You are a delegated lane: never ask Jivesh. Take the reversible default, or bring the question to the coordinator.

## Talk to the coordinator (push, don't wait to be read)
Send a short message to the coordinator thread with `t3_thread_send` (threadId `<coordinator thread id>`, mode `auto`) whenever:
- **Decision:** you are about to choose between real approaches, change a schema or migration, touch a
  shared package or a file outside your lane, or make a change a user would see. Wait for the
  coordinator's `go`, and keep working on other parts meanwhile. If there's no answer in 20 minutes, send a one-line nudge.
- **Breakthrough:** a cause found, or before/after numbers in. Report it and continue.
- **Stuck:** about 10 minutes without progress, or blocked by something shared. Report it and switch to other work.
- **Correction:** you find that an earlier claim (yours, another lane's or the coordinator's) is wrong. Report it at once.
- **PR:** a draft opened, marked ready, CI failed, or a new head the coordinator should merge. Include the PR number and head sha.

Format, at most 8 lines:
```
[<lane>] <decision|breakthrough|stuck|correction|pr>
Intent: I intend to <X> because <Y>.
Evidence: <numbers, file:line, command and result>
Steps: <1-3 steps>
Risk: <what could regress> / Check: <how you'll prove it didn't>
```
The coordinator verifies the evidence and answers `go`, `change: …` or `stop: …` in your thread.
Routine work inside your own lane needs no message. If the send fails, put the message in your final report.
A lane on another machine than the coordinator (devbox lane, Mac coordinator) cannot message it: the send
is refused with `capability_denied`. Coordinators: for such lanes, replace this section with "don't send;
take reversible defaults inside your files, list them in the final report, stop only for out-of-scope files,
a shared export's behaviour change or the size budget". The coordinator answers in the lane's thread.

## Report (end of your turn)
- **Done**, with proof.
- **What you changed and why.**
- **Where you disagreed** with this brief or the coordinator, and what you did instead.
- **Requests to other lanes.**
- **Blocked.**
- **Found:** risks you did not act on.

Before you mark a PR ready, run the repo's contract checks locally (Locus: the "Repository
contracts" set, including file-lines, client-names and tenant-projections), not only typecheck,
lint and tests: twice in one night CI failed on a contract check the lane never ran.

Stop when your draft PR has your commits and the report is written. Never wait on CI.

## Rulings (the coordinator appends; newest last)
<Timestamped decisions that bind every lane: holds, ownership changes, measurement rules.>

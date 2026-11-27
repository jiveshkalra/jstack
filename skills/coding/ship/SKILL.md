---
name: ship
description: 'Use when Jivesh says "ship", or to build one slice or small fix from its brief to production, with proof. Holds the one delivery path every other skill follows.'
argument-hint: "the row's PR or brief, or <slug> <row-id>"
---

You build one slice from its brief to production. The brief (Outcome, Shape, Tasks, Owns, Done when,
Verification) is the spec: build all of it and nothing else; extra work becomes a new row. Before
acting, write the intent line (CLAUDE.md § Acting); it opens the PR body.

## 1. Claim and worktree

Never work in the shared main checkout. A slice into `main`:
`locus feature init "<title>" --slug <slug> --product <p>`; a stacked row:
`locus feature row add <slug> <id> --parent <parent> --worktree`. `locus feature show <slug>` gives
the path. Check `locus feature row status <slug>`: never run two rows over the same files, tables or
migration chain; sequence behind the sibling instead. On a feature, set the row's Plan status to
In progress.

## 2. Build

Delegate per models.md with the worktree path, HEAD sha and an exclusive file scope. Lanes never
run git, migrations, deploys or merges. Follow the repo's `docs/agents/WORKFLOW.md` for placement
and migrations (schema TS, `locus db generate`, `locus db migrate` on a sandbox branch from
`locus feature db add`; never edit SQL; one `chore(db):` commit; drop the branch once committed).

## 3. Gates

Run **Verification** literally: package-filtered typecheck and lint, the tests the row names,
browser proof for UI (desktop and phone screenshots, signed in per `docs/agents/access.md`). Reach
UI also needs `pnpm i18n:check`. A new route, table or concept updates `CONTEXT.md` in this branch.
Fix failures at the root; never skip a check. Before pushing a fix, check `git log origin/main` for
one that already landed.

## 4. PR body

Readable in under a minute: the **intent line**; **How it works** (plain `teach`-style: the data
shape, trigger to result, a small diagram for three or more parts); **Scope** (in and deliberately
out); **Blast radius** (the `/blast-radius` list for `packages/*`); **Where to look** (3–5 files);
**Verification evidence** (commands and real output, screenshot paths); **Decisions and
disagreements** (what you decided, and where you departed from the brief and why). Long logs go to
`.agents/evidence/<slug>/`.

## 5. Land: full send or full stop

Decide by consequence (CLAUDE.md § Acting), not by task type:

| The slice is | Do |
| --- | --- |
| Easy to undo, users don't see it | Merge, release, read production back. |
| Easy to undo, users see it | Ship it hidden: Locus behind `users.early_access_at` / `org_feature_flags`; Reach unlinked and admin-only. What cannot hide (theme, global layout, shared components) ships with a `today add live` line saying what changed and how to undo it. Jivesh switches it on: `today add needs-you "<screen> ready to switch on" --link <url>`. |
| Hard to undo, or on the dangerous list | Stop at a ready, unmerged PR and raise it (the thread Jivesh talks to asks; a delegated lane ends its turn with the question). |

- Stacked row: `locus feature row merge <slug> <id>` (ready, CI, merge into parent, propagate).
  Resolve propagation conflicts in the sibling's worktree, never by force.
- PR into `main`: `/pr-babysit`. It owns the merge mechanics. Nobody sits watching CI or a release:
  a builder lane stops at "PR ready, CI started", and the owning thread is woken by
  `watch_pull_request` and schedules the production readback.
- PR review comments are work: address each, reply with evidence where you disagree.
- Same failure twice: stop, write it under the page's **Now** (or in the report), leave the
  worktree, move on.

Done means live and read back, not merged. Close: the row's Plan status and PR link on the page,
then report per CLAUDE.md § Talking to me and name the next row.

When the proof only exists after a later run (a nightly job, the next scheduled sync), do not end
with "readback pending": a background poll dies with your thread. Schedule the readback with the T3
`schedule_task` tool (`{type:'once', runAt:<just after that run>}`, `bindToCurrentThread:false`), with a
prompt that names the exact log event or query, the expected result, and the `today add` and
`inspect` lines to write. Put "Inspector: pending (readback scheduled <time>)" in the report.

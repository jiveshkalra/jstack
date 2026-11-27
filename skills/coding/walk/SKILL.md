---
name: walk
description: Use only when Jivesh says "walk", "walk this" or "walk the PR". Signs in to a local product as a test user, opens its key pages by address and by menu click, and fails if any page breaks.
---

# Walk

A walk opens pages the way a customer does and fails if one breaks. Each page is opened two ways: by typing its address, and by clicking its menu link from another page. The second way catches crashes that only happen on client-side navigation.

## Rules

- Only when Jivesh asks. Never automatically, never in CI, never as part of "ship".
- Only against a local server, before production. Never against production.
- Read-only: it navigates and clicks menu links. It clicks no save, send or write button.
- Rule zero is built in: a served `pk_live` key stops it before sign-in.

## Steps

Products: `reach` (`reach-web`, sandbox `--product reach`), `locus` (`locus-web`, `--product locus`), `visibility` (`locus-visibility`, `--product keywords`).

1. Work in a `locus feature` worktree, never the shared checkout. Give it a sandbox: `locus feature db add <slug> --product <p> --env-sync`.
   - Visibility also needs its dev Clerk keys in the worktree root `.env` (`LOCUS_VISIBILITY_NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY`, `LOCUS_VISIBILITY_CLERK_SECRET_KEY`), then `pnpm env:sync locus-visibility`. See `docs/agents/access.md`.
   - Check: `pnpm check:dev-env reach-web -- check-local-dev-env` (or `locus-visibility`).
2. Start the server: `~/.agents/skills/walk/serve.sh start <product> "$PWD"`. It checks free memory (6 GB), caps the server at 6 GB, points every worker URL at a dead address, and checks rule zero. One server at a time.
3. Set up the test user, once per fresh sandbox (and again after anything re-runs the demo seed):
   `node ~/.agents/skills/walk/setup-sandbox.mjs --product <p> --repo "$PWD" --base http://localhost:<port>`
   Ports: reach 3001, locus 4500, visibility 3007. It refuses to run unless the sandbox marker is set and the database is not a production endpoint. Without this step the test user lands on onboarding.
4. Walk: `node ~/.agents/skills/walk/walk.mjs --product <p> --base http://localhost:<port> --repo "$PWD"`
   Add `--changed` for the pages this branch touched, `--pages /a,/b` for only those, `--mobile` for phone shots.
5. Read the summary (one line per page). Open a screenshot only for a failed page; the gallery path is the last line.
6. On a failure, fix the cause and walk again. At most 3 rounds, then stop and report what still fails.
7. Stop the server: `serve.sh stop <product> "$PWD"`. Hand Jivesh the gallery path. Retire the worktree and sandbox with `locus feature cleanup <slug>` when it is no longer needed.

## Reading a result

- `ok`: no uncaught error, no error screen, no blank main area, no 500, no loader stuck past the limit (15 s; Visibility 45 s).
- `FAIL` shows the first reason; `result.json` beside the gallery has all of them.
- `n/a` under CLICK: no menu link points there. Not a failure.
- A page that failed once and passed on retry is `flaky` in `result.json`. A real crash fails twice.
- Console errors and error banners are warnings only.

## Known limits

- A cold dev server compiles each page on first visit, so the first walk is slow. A warm walk of 8 pages takes 1 to 4 minutes.
- Workers are dead on purpose, so work that waits on a worker never finishes. `expectedHttp` in `products.json` lists those calls.
- `setup-sandbox.mjs` repairs two defects in the Reach demo seed (hours as strings, no Google link row). Each repair is commented so it can be deleted once the seed is fixed.
- Sign-in is cached in `~/.cache/walk` (cookie file, mode 600). `--fresh` signs in again.

## Files

`walk.mjs` (the walk), `setup-sandbox.mjs` (test user setup), `serve.sh` (dev server), `products.json` (sign-in fields, menu, must-never-break pages per product).

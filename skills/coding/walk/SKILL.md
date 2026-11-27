---
name: walk
description: Use only when Jivesh says "walk", "walk this" or "walk the PR". Signs in to a local product as a test user, opens its key pages by address and by menu click, and fails if any page breaks.
---

# Walk

A walk opens pages the way a customer does and fails if one breaks. Every page is opened two ways: by typing its address, and by clicking its menu link from another page. The second way catches crashes that only happen on client-side navigation.

## Rules

- Run it only when Jivesh asks. Never automatically, never in CI, never as part of "ship".
- Run it only against a local server, before production. Never against production.
- It is read-only. It navigates and clicks menu links. It clicks no save, send or write button.
- Rule zero is built in. If the served sign-in page carries `pk_live`, it stops before signing in.

## Steps

1. Confirm the worktree (a `locus feature` worktree, never the shared checkout) and the product: `reach`, `locus` or `visibility`.
2. Make sure the worktree has a sandbox database for that product: `locus feature db add <slug> --product <reach|locus|keywords> --env-sync`. Visibility uses `keywords`. Then `pnpm check:dev-env <app> -- check-local-dev-env` where the app has one.
3. Make sure one memory-capped dev server runs for the worktree. Check `free -g` first and wait while under 6 GB is free. Start it as a systemd user unit with `MemoryMax=6G`, from the app folder, with every worker URL set to `http://127.0.0.1:9` so nothing local can reach Google, Ads, email or messaging. At most one dev server at a time.
4. Run the walk from the worktree:

   ```sh
   node ~/.agents/skills/walk/walk.mjs --product reach --base http://localhost:3001 --repo "$PWD"
   node ~/.agents/skills/walk/walk.mjs --product reach --base http://localhost:3001 --repo "$PWD" --changed
   ```

   `--changed` adds the pages this branch touched (from `git diff origin/main...HEAD`) to the must-never-break list. `--pages /a,/b` walks only those pages. `--mobile` adds a phone-size shot per page.
5. Read the summary. It is one line per page. Open a screenshot only for a page that failed; the gallery path is the last line.
6. On a failure, fix the cause and walk again. At most 3 rounds. After the third, stop and report what still fails.
7. Stop the dev server (`systemctl --user stop <unit>`). Hand Jivesh the gallery path.

## Reading a result

- `ok` means no uncaught error, no error screen, no blank main area, no 500 and no loader stuck for 15 seconds.
- `FAIL` shows the first reason. The full list is in `result.json` next to the gallery.
- `n/a` under CLICK means no menu link points to that page. It is not a failure.
- A page that failed once and passed on retry is listed as `flaky` in `result.json`. A real crash fails twice.
- Console errors are warnings only.

## Known limits

- The first walk after a server start is slow: a dev server compiles each page on its first visit. A warm walk of 8 pages takes about two minutes.
- Workers are dead on purpose, so anything that waits on a worker never finishes. Those states are not counted as stuck loaders; calls that need a worker are listed in `expectedHttp` in `products.json`.
- The sign-in is cached in `~/.cache/walk` (a session cookie file, mode 600). `--fresh` signs in again.
- A test user with no business or no organisation lands on onboarding, not on the pages. See `products.json` for the user per product.

## Files

- `walk.mjs`: the walk.
- `products.json`: per product, the sign-in fields, menu selector, loader selector and the must-never-break pages.

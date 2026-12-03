---
name: reddit-quora-audit
description: 'Use when asked for a Reddit or Quora thread audit for a brand: real threads, screenshots and honest draft replies, zipped.'
---

# Reddit and Quora audit

Find real Reddit and Quora threads where people choose, buy or complain about what a brand sells, and hand back one markdown file per site, screenshots and draft replies, zipped. Read-only: never log in, post, vote, comment or follow.

## Output (per site)

`reddit_<brand>.md` and `quora_<brand>.md`. Header: `# <Site> scan for <Brand>, <date>`, then `Threads reviewed in total`, `Threads in this file`, `Threads naming <Brand>`, `Brand counts`. One block per thread: title, URL, subreddit or space, date, upvotes and comments, topic, intent, brands named, brand named yes/no, post text (exact, about 400 characters), up to 3 top comments or answers (exact, about 300 characters), why the brand should reply, draft reply.

Draft rules: start "(I work with the <Brand> team.)", 2 to 4 sentences, no em or en dash, never the word "shortlist", never knock a competitor, no claims about the brand's own process or numbers (the brand team checks those before posting). Put an assertion for these rules in the builder script.

Also `screenshots/` (3 to 10 per site) and `zip`. Save the zip to `~/Downloads`, never into a repository checkout.

## Browser setup (do this first)

1. Read the `ego-browser` skill, then run `ego-browser skill` and follow its output; run it again after any `ego-browser upgrade`. If `ego-browser` is not found, follow `~/.agents/skills/ego-browser/references/install.md`.
2. Work in a fresh directory: `mkdir -p /tmp/audit/out/screenshots`. The scripts read and write `/tmp/audit/` (threads.json, qthreads.json, cands.json, the PNGs). Copy `scripts/` there, edit the `EDIT:` lines (queries, URLs, jobs) and run `ego-browser nodejs < script.mjs`.
3. Use two named task spaces, `audit-reddit` and `audit-quora` (an empty name errors). The ego browser profile is the user's own and may be signed in to Reddit and Quora. That is fine for reading, but never click vote, follow, answer or comment, and always hide the signed-in chrome before a screenshot.
4. If a site shows a sign-in wall, a CAPTCHA or a block page, stop that site, tell the user, and use `task.handOff()` for a sign-in. Never solve a CAPTCHA. After a block, wait for a cooldown (at least 30 minutes) and resume at one page a minute or slower.
5. Leave the task spaces open when done; closing them has errored. Nothing else to clean up.

## Who runs it

A lane that does the audit is a `thread-scout` (template `skills/general/jstack-setup/templates/agents/thread-scout.md`): read-only on the web, writes only under `/tmp/audit/` and `~/Downloads`, never asks the user (it ends its turn with the question and a default), and does the drafting itself because the draft needs the thread text. The coordinating thread owns the reply to the user. Each lane runs about 25 to 40 minutes for 20 reads and 10 screenshots per site, so start it in the background.

## Steps

1. **Understand the brand.** Read its homepage: what it sells, who buys, who competes. Pick 6 to 8 search phrases: the brand name, "<brand> review legit", the category plus "worth it", competitor names, and the common complaint (calls, refund, fraud).
2. **Search, slowly.** `scripts/reddit_search.mjs` (past year, relevance) and `scripts/quora_search.mjs`. One page load at a time, 40 to 90 s random gaps, a scroll per page. Reddit rate limits after about 13 to 25 rapid loads; human pacing finished 22 reads without a block. Use www.reddit.com, not old.reddit or the JSON endpoints.
3. **Pick 15 to 22 threads.** Prefer threads naming the brand (sort first), then competitor or category threads at the decision moment. Date 2024 to 2026 only on Reddit. Quora shows ages ("2y", "Jun 11"), not dates: list them as shown and flag anything 3y or older. Drop employee-experience threads, bot answers and promoted answers.
4. **Read each thread.** `scripts/reddit_read.mjs` (DOM: `shreddit-post` attributes, `[slot="text-body"]`, `shreddit-comment`) and `scripts/quora_read.mjs` plus `scripts/quora_parse.py`. Stdout appears only when the script exits; the script writes JSON as it goes, so check that file for progress.
5. **Screenshots.** `scripts/reddit_shots.mjs` and `scripts/quora_shot.mjs`: 55 to 80 s gaps. The browser profile may be signed in, so hide the account bar, sidebars, ads and media before capturing (the tidy function does this) and, in long threads, hide comments that do not name a brand. Say so in the reply. Show the brand in view when the thread names it. Open at least the brand-naming PNGs and look at them before you report; the first pass often shows the personal sidebar or leaves the body below the fold.
6. **Write the files.** Copy the structure in this skill (a Python builder with a per-thread dict of topic, intent, why and draft). Count brands by word-boundary regex, over title, post and shown comments. State what was left out and why, and what is odd (for example, templated positive answers under different names, or an old top answer that is a complaint).
7. **Zip and report.** `zip -r ~/Downloads/<brand>_reddit_quora.zip *.md screenshots`. Reply with the zip path, the "Threads naming <Brand>" line for each site, caveats, and a ledger.

## Gotchas

- `ego-browser nodejs < script.mjs`; the task space needs a non-empty name. Run long scripts in the background with `nohup`, then wait with a `while pgrep ...; do sleep 10; done` loop under 10 minutes per call. Foreground `sleep` is blocked.
- Quora search with a `time=year` filter returns little; plain search finds more. Question pages carry related-question view counts, which are a good traffic signal.
- Deleting files needs `/usr/bin/trash`, not `rm`.
- Keep client names out of this skill and out of committed files.

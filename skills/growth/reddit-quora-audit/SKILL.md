---
name: reddit-quora-audit
description: 'Use when asked for a Reddit or Quora thread audit for a brand: Google-ranked threads, screenshots and honest draft replies, zipped.'
---

# Reddit and Quora audit

Find the Reddit and Quora threads Google shows people who search for the brand, its rivals and what it sells (then its cities), read them, and hand back one markdown file per site, screenshots and draft replies, zipped. Read-only: never sign in, post, vote, comment or follow.

Google is the primary source. Searching inside Reddit or Quora hits a CAPTCHA within a few loads, and what matters is the threads buyers actually see on Google. Threads are then opened one by one by direct URL.

## Output

`out/reddit_<brand>.md`, `out/quora_<brand>.md`, `out/screenshots/` and `out/<brand>_reddit_quora.zip` (with `google_ranked_threads.csv`), copied to `~/Downloads`. Each file opens with threads reviewed, threads in the file, threads naming the brand and brand counts. Each thread has URL, where, date, votes and comments, Google rank and query, topic, intent, brands named, the post (about 400 characters), up to 3 top comments or answers, why the brand should reply, and a draft reply. `build` writes all of it; you write only `drafts.json`.

## Boundary

Everything runs as terminal commands (`python3 scripts/audit.py ...`) on one work folder, `~/audits/<brand-slug>/`. The scripts write only there and the zip copy in `~/Downloads`. No installs, no deletes outside that folder, nothing that sends, posts or signs in. If your agent runtime asks for approval on a step, run it as a terminal command instead of an inline code runner.

## Steps

1. **Browser.** Read the `ego-browser` skill and run `ego-browser skill`. If it is missing, follow `~/.agents/skills/ego-browser/references/install.md`.
2. **Brand.** Read the homepage: what it sells, who buys, competitors, cities. Pick 3 to 6 topics in buyer words ("best mattress", "bathroom tiles"), not the brand's jargon.
3. **Init.** `python3 audit.py init ~/audits/<slug> --brand "<Brand>" --site <url> --topics "<t1>" "<t2>" --cities "<c1>" "<c2>" --competitors "<x1>" "<x2>"`. It queues brand-led searches first (`<Brand> reddit|quora`, `<Brand> reviews`, `<Brand> vs <rival>`, `best <topic> brand`), then `<topic> <city> reddit|quora` to fill the rest (all counted as rank), plus `site:` searches (discovery only: a site: position is not a ranking). The audit is about threads where the brand or its rivals come up; generic "where to buy X in <city>" threads rarely name a brand, and `build` keeps at most 3 of those per site. Pass `--aliases "<full name>" "<short name>"` when people call the brand something other than its brand name (an acronym brand whose full name is what students or buyers type): aliases are searched and count as the brand everywhere (brand counts, sorting, proof quotes, screenshots). Aliases match whole names only, so a rival with a similar name (a big university sharing a word with a small college) never counts as the brand; take aliases only from names the brand's own site uses for itself (its full name), never a guessed nickname or a shared prefix: a group that runs sister schools or businesses under the same first words would pull them in. With `--focus negative`, `build` refuses a thread marked negative or doubtful about the brand that never names the brand or an alias. **More than one name in scope** (a group of sister institutions or brands): `--also "<Name 2>" "<Name 3>"` searches them like the brand (complaints and worth-it first in negative focus), `--aliases "<Name 2>=<alias>|<alias>"` gives their own-site names, and each draft takes `--about "<Name>"` (default the brand). `build` groups negatives by name, the brand first, shows "About" on each thread, and refuses a negative whose thread never names its `--about`. `--place "<City>" "<other spelling>"` limits the `--also` names to that place: they are searched with it, and a thread counts for one only if it also names the place (the brand itself counts anywhere), so same-named institutions elsewhere never count. Keep most of the search weight on the brand. Replies stay disclosed as the brand's own; a thread about another in-scope name may have an empty `--draft` and is then listed to watch. Edit `google/queue.txt` if needed; 30 to 45 queries is right. **Negative focus** (`--focus negative`, when asked for threads where people speak badly of or doubt the brand): complaint, "is <Brand> legit", scam, bad-experience, worth-it and problems searches go first, and titles with doubt words rank higher. Every draft then needs `--sentiment negative|doubt|neutral|positive`, and a negative or doubtful one needs `--issue "<what is actually wrong, one plain sentence>"`. `build` lists those threads first, shows the issue under each, and states the count, or says plainly that none were found (never pad). Their drafts own the real problem and say what the brand will do; no denial, no fake customer voices.
4. **Google.** `python3 audit.py google DIR`: one query every 60 to 85 s, so run it in the background and follow `run.log`. It stops on the first CAPTCHA and writes `google/BLOCKED.txt`. Never solve one; wait 30+ minutes, delete nothing, and rerun (it resumes).
5. **Pick.** `python3 audit.py pick DIR --reddit 20 --quora 12` scores every thread (organic rank on a buyer query, how many queries show it, AI Overview, forum box, brand in title) into `ranked.csv`, `picks.json`, `qpicks.json`. Look at `ranked.csv` and drop off-topic picks from the JSON before reading.
6. **Read.** `python3 audit.py read DIR reddit` and `read DIR quora` at the same time, as two background commands (each site has its own browser space and files; 40 to 80 s between pages on each site, so the pair takes about as long as Reddit alone). A CAPTCHA or sign-in wall skips that thread and logs it; two in a row stop that site. `retry DIR` clears skipped threads for a later rerun.
7. **Drafts.** `python3 audit.py drafts DIR` writes `drafts-todo.json` with each thread's text. Read each thread, then save one draft per thread with a plain command (no inline scripts or heredocs; those wait for approvals): `python3 audit.py draft DIR "<url>" --topic "..." --intent "..." --why "..." --draft "(I work with the <Brand> team.) ..."`, or `--skip "<reason>"` for off-topic, employee, bot or promoted threads. It refuses a draft that breaks the rules: starts "(I work with the <Brand> team.)", 2 to 4 sentences, no em or en dash, never "shortlist". Also never knock a competitor and make no claims about the brand's own process or numbers (the brand team checks those). A good draft answers the poster's exact question with specific help, and names the brand where it honestly fits (a thread comparing it with a rival, or asking which brands to consider); generic advice that never mentions the brand is a wasted reply. If your default model is not Claude, have Claude (Sonnet) write the drafts from `drafts-todo.json`.
8. **Screenshots.** `python3 audit.py shots DIR --per-site 5` (brand-naming threads first; write `shots.json` to choose). Open every brand-naming PNG: account chrome hidden, the body in view.
9. **Build.** `python3 audit.py build DIR`. It refuses until every read thread has a draft or a skip reason and every draft passes. Reddit threads before 2024 are dropped; Quora shows ages ("2y"), listed as shown.
10. **Report.** The zip, the "Threads naming <Brand>" line per site, what a block skipped, and anything odd (templated praise under different names, an old complaint as the top answer).

## Who runs it

A `thread-scout` lane (template `skills/general/jstack-setup/templates/agents/thread-scout.md`): read-only on the web, writes only in its work folder and `~/Downloads`, never asks the user (it ends its turn with the question and a default), and writes the drafts itself. A full run is about 45 minutes of Google, 30 of reads and 10 of screenshots.

## Gotchas

- Each job gets its own browser task spaces (`audit-<site>-<job folder>`). If a person holds one (Ego: "You're in control"), `read` stops and says so; hand it back and rerun.
- Reddit returns 403 to datacenter IPs. Run on a machine with a home or office connection.
- The Ego profile may be signed in to Google, Reddit or Quora. Reading is fine; click nothing that acts.
- Keep client names out of this skill and out of committed files.

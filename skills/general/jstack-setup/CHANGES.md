# What changed in jstack

"jstack update" (`jstack-setup` UPDATE.md) reads this file. Each entry is one change a person's machine may need, newest last.
Skills update by themselves; everything else here (hooks, the agreement file, routing, servers,
the cache guard) is copied or merged into the person's own files, so it needs an entry.

Entry format, kept exact because `bin/jstack-changes` parses the heading:

    ## <yyyy-mm-dd>-<letter> · <kinds>
    **What:** the change in plain words.
    **Why:** the reason, so a person can decide whether it fits them.
    **Apply:** what the updating agent does, per agent and role.

Kinds: `skills`, `hooks`, `agents-md`, `models-md`, `charter`, `agent-profiles`, `mcp`, `cache`,
`setup`. A maintainer who changes anything in `templates/` adds an entry in the same commit;
`bin/check` fails otherwise.

## 2026-12-02-a · hooks

**What:** Five new starter hooks and two stricter ones. New: `merge-needs-green.py` (no merge
while checks fail, never `--admin`), `brief-check.py` (build briefs need `Goal:` and `Done when:`),
`lanes-dont-ask.py` (delegated agents never open a question card), `cold-thread.py` (T3 Code only),
`no-ai-credit.py` (optional). Stricter: `protect-files.py` now also blocks shell writes, and
`report-shape.py` asks for "Where I disagreed" and an `Inspector:` line.
**Why:** Each one turns a rule that agents kept forgetting into a check.
**Apply:** Claude Code only. Copy new hooks the person does not have; replace untouched ones; for
edited ones apply only jstack's diff. Merge the new matchers from `hooks/settings-snippet.json`
into `~/.claude/settings.json` (back it up; keep their own hooks). Offer `no-ai-credit.py` and
`cold-thread.py` instead of adding them. Prove one: `rm -rf /tmp/jstack-test` is blocked.

## 2026-12-02-b · agents-md, models-md

**What:** The agreement gained: the intent line with `Risk:` and `Check:`; delegated agents never
ask the person; six numbers that show whether the team works; "context is not content"; the long
report shape; pull request and machine rules; the "garden" paragraph; offering `/correct`.
Routing gained: the exact first line of a brief, switching a lane's model, which machine and which
model for scheduled tasks.
**Why:** These came from real mistakes on a team that runs many agents a day.
**Apply:** Talk it through, one section at a time. Skip sections that don't fit their role (pull
requests and machines are for developers).

## 2026-12-02-c · skills

**What:** `sit-ui` has a shape-first mode: the person brings the view and the data shape, the agent
builds a finished, working page on typed sample data that reloads live (`ui-live`) while they
steer it.
**Why:** Faster rounds when the person already knows what they want.
**Apply:** Nothing; skills update by themselves. For a git-clone install, link
`skills/design/sit-ui/bin/ui-live` into the person's script folder if they use `sit-ui`.

## 2026-12-02-d · cache

**What:** Protection against sending into a cold prompt cache, for every agent the person uses.
**Why:** After a break the provider's cache is gone and the next message re-sends the whole
conversation at full price; on a long session that is dollars per message.
**Apply:** SETUP.md "Protect the prompt cache", for each agent in their setup.

## 2026-12-02-e · setup

**What:** Setup is now a skill that can be run again (`jstack-setup`), with "jstack update" (`jstack-setup` UPDATE.md) to apply
what changed. Setup keeps a record in `~/.jstack/state.json`.
**Why:** So every later change reaches the person without re-installing.
**Apply:** If `~/.jstack/state.json` does not exist, the person set up before this: ask their role
and agents, then `jstack-changes record` each hook and template they already have (matched by file
name) so later updates can tell untouched from edited.

## 2026-12-02-f · hooks

**What:** New hook `drafts-only.py`: agents may read mail and write drafts, but sending, replying,
forwarding, sharing files and inviting attendees stay with the person. It covers Claude's Google
connectors, Google's own servers, community mail servers and the `gog` command line.
**Why:** A sent email or a shared file can't be taken back, and it goes out under the person's name.
**Apply:** For anyone with a mail, calendar or file connection: copy and record the hook, and merge
its two entries from `hooks/settings-snippet.json` (the `Bash` list and the connector matcher).
Prove it: `echo '{"tool_name":"mcp__gmail__send_message","tool_input":{}}' | python3
~/.claude/hooks/drafts-only.py` prints a deny.

## 2026-12-02-g · mcp

**What:** A list of the connections each role's agent needs (`templates/connections.md`): Claude's
Google connectors, Notion, Mobbin, Google Analytics, Search Console, gog, plus a team's own servers
in `local.md`. Local servers now always run their newest release.
**Why:** An agent without the right data guesses; an old server version is the usual reason a
connection "isn't working".
**Apply:** Offer the connections for their role that they don't have (SETUP.md "Connect their
data"). Then check every server they already have against the table: fix a stale address, switch
a pinned or globally installed local server to `uvx <pkg>@latest` / `npx -y <pkg>@latest`, update
plugins, and list which need a fresh sign-in.

## 2026-12-03-a · charter, hooks, agents-md

**What:** The charter is no longer off-limits to agents. The "only you edit it" lines are gone from
the charter and agreement templates, and `protect-files.py` no longer lists the charter (it still
guards `.env`, keys and git internals).
**Why:** The person decides what goes in the charter; a hard block only made agents send edits back
as chat for them to paste.
**Apply:** Remove the "only I edit this file" line from their charter if they kept it (ask with a
card). In `~/.claude/hooks/protect-files.py`: if untouched, replace it; if edited, remove only the
charter entry from `PROTECTED`. If they wrote their own charter guard hook, ask before removing it.

## 2026-12-08-a · cache

**What:** Claude Code's cache guard is now the `compact-when-cold` mod
(github.com/jiveshkalra/compact-when-cold), built on cache-tax. A send into a cold, big session is
compacted first and then goes out, instead of being dropped until you press Enter again.
**Why:** Pausing the message stalled threads that run unattended. Compacting avoids both the stall
and the full re-write.
**Apply:** Claude Code only, mod form only. Back up `~/.claude/settings.json`, then
`claude plugin install compact-when-cold --marketplace jiveshkalra/compact-when-cold` and
`claude plugin disable cache-tax@claude-code-mods`. Keep the cache-tax hook form for anyone without
function hooks. It loads in new sessions: in one, `/cache-tax` prints the card with
`guard compact first, then send`.


## 2026-12-09-a · agents-md, agent-profiles, setup

**What:** Three changes. (1) The agreement (`templates/AGENTS.md`): regenerable build caches
(`.next`, `.turbo`, `node_modules`) are deleted directly, never trashed. (2) The `thread-scout`
profile writes in `~/audits/<brand>/` instead of `/tmp/audit/`. (3) jstack checkouts get a pre-commit
hook (`.githooks/pre-commit`, set by `bin/install` through `core.hooksPath`) that runs
`bin/check --clients`: it refuses a commit while any file names a client listed in a private
names file outside the repo (path at the top of `bin/check`; one name or regex per line; never committed).
**Why:** Trashed caches filled a disk within a day. The scout's folder now matches the
reddit-quora-audit skill, which keeps each audit in one work folder. jstack is public, and client
names had reached it.
**Apply:** Merge the cache line into the person's AGENTS.md "Operational safety" section and the
work-folder line into their `thread-scout` profile. Run `bin/install` in the jstack checkout once.
Maintainers who work on client projects create the private names file; without it the check
prints a warning and passes.

## 2026-12-11-a · cache, setup

**What:** The compact-when-cold mod is now installed and updated by one script,
`claude-cache-mod` (in `jstack-setup/bin`), instead of by the steps in prose. It sets
`CLAUDE_CODE_ENABLE_FUNCTION_HOOKS=1`, removes a `CLAUDE_CODE_PLUGIN_DIRS` entry that points at a
checkout of the mod, adds the mod's marketplace, installs and enables it, turns cache-tax off, and
prints the proof. The mod itself now also shows its cold-write cost line in T3 Code, and has no
`version` field, so every pushed commit is an update.
**Why:** A checkout path in `PLUGIN_DIRS` differs per machine and goes stale; the marketplace
install loads the same pushed commit everywhere and a re-run updates it. The earlier entry only
described the install, so machines drifted.
**Apply:** Claude Code only. Link `jstack-setup/bin/claude-cache-mod` into `~/.jstack/bin` if it is not
there, then run it (it backs up `settings.json` itself). Prove it: `claude-cache-mod --check` prints
`in place`, and a new session's `/cache-tax` prints the card. Run it again on every later update.

## 2026-12-16-a · skills

**What:** A skill stocktake trimmed the set. Merged: `how` and `why` into `teach` (how, why and
teach modes); `sharpen` into `restate` (sharpen mode); `preview` into `prototype` (preview section,
and `ui-gallery` now lives in `prototype/bin`); `jstack-update` into `jstack-setup` (UPDATE.md; say
"jstack update" as before). Retired: `reddit-automation`, `reddit-leads`, `codex-imagegen`, `brainstorming`
(`sit` and `gameplan` cover it) and the stale jstack copy of `ego-browser` (the Ego app ships the live one). Added on trial:
`make-interfaces-feel-better` (design). Skills no longer point at a repo's deleted `docs/agents/`.
**Why:** Nine fewer skill descriptions load into every session, and no trigger is lost. The retired
skills could not be followed or contradicted honest-disclosure rules.
**Apply:** Remove the links to the ten removed skills from each agent's skill folder, repoint a
`ui-gallery` link at `prototype/bin/ui-gallery`, and point any `ego-browser` link at the Ego app's
copy. Offer `make-interfaces-feel-better` to people with the Design set.

## 2026-12-19-a · skills

**What:** Added `catch-up` (coding): on "catch up" or "catch me up" it checks whether an old thread's
work is still needed, then either closes it cleanly (DROP) or rebases it and explains it in plain
English (CONTINUE). Adapted from Theo Browne's tstack, made self-contained.
**Why:** Cold threads were being resumed by reading transcripts; this gives one verdict and one next step.
**Apply:** Offer it to people with the Developer set; the daily update installs it for everyone who
tracks the whole repo.

---
name: jstack-update
description: 'Use when the user says "jstack update", "update jstack" or "update my setup": apply what changed in jstack (skills, hooks, servers, the agreement, routing, cache guard).'
---

# jstack update

Bring this person's setup up to date with jstack without losing anything they made their own.
Skills update by themselves; this applies the rest. Run it as often as they like: it only acts on
what is new.

## 1. See what is new

1. Update the skills first, so you read the newest `jstack-setup`: `npx -y skills update -g -y`
   for a skills.sh install, `git -C <their clone> pull --ff-only` for a clone. Show the output.
2. Run `jstack-changes status` (in `jstack-setup/bin/`, usually linked in `~/.jstack/bin`). It
   prints every `CHANGES.md` entry since their last update, and each file setup copied for them:
   - `untouched`: still the template it was copied from;
   - `edited`: they changed it;
   - `template changed`: jstack has a newer version, with the diff command for jstack's change.
3. No `~/.jstack/state.json` means they set up before updates existed: run the `setup` entry in
   `CHANGES.md` first.
4. No new entries and no changed templates: say "Up to date" with the newest entry id, and stop.

Tell them in a few plain lines what is new, grouped by what it does for them, before changing
anything.

## 2. Apply each entry, oldest first

Each entry says what changed, why, and how to apply it. Back up every file before you change it
(`<file>.bak-<date>`), and only touch agents and roles they use (`role` and `agents` in the state).

- **skills:** already done in step 1. Link any new script from a skill's `bin/` into
  `~/.jstack/bin`. Offer a new skill that fits their role; never install unasked.
- **cache:** `cache-guard` is linked, so the script is already current. Re-run SETUP.md's "Protect
  the prompt cache" step for
  each of their agents: add the hook entries that are missing, change none that exist, and prove
  each guard as that step says. For Claude Code that is `claude-cache-mod`: it installs the
  compact-when-cold mod if it is missing and otherwise updates it to the newest commit, so run it
  on every update even when no entry mentions the mod.
- **hooks, agent-profiles:**
  - `untouched` file: replace it with the new template, then `jstack-changes record` it again.
  - `edited` file: apply only jstack's own change (the printed diff) to their version, show them
    the result, and record it again once they agree.
  - new file: copy and record it.
  - Then merge new settings (matchers, hook entries) into the agent's config without removing
    theirs, and prove one hook fires.
- **agents-md, models-md:** their agreement is theirs. For each change, read their current file,
  explain the change and its why in two lines, and ask with a question card: take it as written,
  take it in their own words, or skip. Take is the default unless it contradicts a line they
  wrote, in which case show both and default to theirs. Write their answer into their file (for
  Claude Code and Codex alike if they keep both), then record the file again.
- **charter:** handle it like the agreement: explain each change and ask with a card before writing it.
- **mcp:** follow the entry, using `templates/connections.md` (and `local.md` for team servers)
  as the source of truth. Ask before adding a new connection. For ones they have, fix without
  asking what is plainly stale (an old address, a pinned version, an outdated plugin) and say what
  you fixed. List each agent's servers afterwards (`claude mcp list`, `codex mcp list`) as proof,
  and name any that need a fresh sign-in.

A skipped change is fine: note it in your summary. When every entry is handled, run
`jstack-changes applied <newest entry id>`.

## 3. Report

What changed for them in plain words, what was skipped and why, the backups made, and what was
proved (hook blocked, server listed, skills listed). Keep it short.

They can also change their own agreement any time by asking their agent ("add a rule that...",
"remove the PR section"). That is not an update; an update never undoes it.

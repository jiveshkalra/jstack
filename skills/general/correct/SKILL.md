---
name: correct
description: "Find the mistakes agents keep repeating in this repo and make each one impossible. Try architecture first, then types, then a lint whose error names the fix, then a test, and write docs last. Prove each check fails on a real past mistake. Repeat this each time the operator corrects you. Use for /correct, or at the end of a session to turn this session's corrections into enforcement."
disable-model-invocation: true
---

# Correct

The operator keeps correcting agents in this repo for the same mistakes. Change the repo so the next agent can't make them.

Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles. Design the repo so a change that looks right from one file is right for the whole repo.

## Find the mistake classes

First, read recent commits, reverts, review comments, agent instruction files, and comments that explain workarounds. Group the mistakes into classes. A class counts once it has happened twice.

## Fix each class at the highest level that works

1. **Eliminate it with architecture.** Give each piece of state one owner and each task one supported way. Hide internals so the wrong import fails. Replace hand-synced lists with one source of truth. Delete old ways and dead code an agent would copy.
2. **Enforce it with types so the bad state can't be written.** If bad code still compiles, add a lint or CI check whose error names the file, type, or function to use instead. If the pattern is already common, fail only when a change adds more.
3. **Test the behavior.** Fix or delete any test that would still pass if every function it calls returned nothing.
4. **Write docs or agent rules last, only for judgment calls.** Nothing fails when an agent skips them.

## Fix and prove

Then fix the most frequent classes now, one commit each. Repo fixes ship through the normal `locus feature` stack, never the shared main checkout. Prove each new check fails on a real past mistake. Run the same command locally and in CI. Exceptions go on the offending line with a reason, an expiry date, and a human's approval.

## Keep the rule table

Last, keep a table in the agent instruction file that pairs each rule with what enforces it. When the operator corrects you, fix the mistake and add the rule. If the rule was already there and nothing enforces it, that's a repeat, so fix it at the highest level in the same change. Drop a rule once its mistake can't happen.

## Session-end mode

At the end of a session, sweep only this session. **Only Luna scouts read the transcript.** You (the orchestrator) and every other model never open, cat, grep, `human`-print or otherwise read the session file or its slices, not even partly. You see slice paths and the scouts' findings files, nothing else.

1. `T=~/.agents/skills/correct/scripts/transcripts.py; F=$(python3 $T current)` (`--codex` in Codex), then `python3 $T slices "$F" --out /tmp/correct-<session-id>` writes slice files of 15 human turns each, with the agent's last 400 chars before each turn, and prints only their paths.
2. Launch one Codex `gpt-6-luna` scout per slice, in parallel from the main loop with T3 `delegate_task` (the scout row and the "Launch" section of `~/.claude/models.md`): `target: {providerInstanceId: "codex", model: "gpt-6-luna"}`, `mode: "async"`, a stable `clientRequestId` per slice (`correct-<session-id>-<n>`), and the brief in `task` asking it to write `<slice>.findings.json`. That role has no role file, so the brief states the read-only scope itself. Keep each `taskId`; completion wakes this thread, so end the turn instead of polling. The brief: read only that one slice file; list every correction or intervention (a redo, a "no", a stop, a rule restated, a frustration); per item return JSON `{turn, quote (≤25 words), what the agent did wrong (one sentence), mistake class (3-6 words)}`; nothing else; do not read the full transcript or other slices. No other model substitutes for Luna here; if Luna is unavailable, stop and say so.
3. Read only the `*.findings.json` files. Merge items of the same class across slices.
4. For each class, grep `~/.claude/projects/<slug>/memory/*.md` (index `MEMORY.md`), `~/.claude/CLAUDE.md`, and the repo's `CLAUDE.md`/`AGENTS.md`. Already covered means a repeat: the prose rung failed, so propose a higher one.
5. Propose the highest rung that works (judgment stays with you on Opus 5.5 at low or medium effort, never extra-high or max; a delegated judgment pass runs as `claude -p --model opus --effort medium`): architecture > types > lint or CI check > agent hook (a Claude Code `PreToolUse` guard in `~/.claude/hooks/`, precedent `safety_guard.py`, whose deny reason names the right command) > test > skill or memory rule. Repo fixes ship through the `locus feature` stack; agent-environment fixes go to hooks. Render the batch with the `html` skill as Your calls (Agree/Adjust/Drop). Apply only the agreed rows.

**Reply:** each class with its evidence, the level you picked, and why a higher level didn't work.

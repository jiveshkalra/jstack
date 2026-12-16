<!--
Template of a model routing sheet. Keep it next to your AGENTS.md / CLAUDE.md. Name model
families, never pinned versions, so a new release is picked up without editing this file.
-->

# Model routing

Briefs name a role; this file maps roles to model families. Always use the newest model of a
family. Never pin a version (`opus`, not `claude-opus-5-5`), so when the next Opus or Sol ships,
every agent uses it with no edit here.

## Three tiers

| Tier | Claude Code | Codex | Effort | Share of the work |
| --- | --- | --- | --- | --- |
| Strong | `opus` | newest Sol (`gpt-*-sol`) | high | Brainstorming, planning, and only truly critical work |
| Workhorse | `sonnet` | newest Terra (`gpt-*-terra`) | high | Most of the work: building, reviewing, checking, writing |
| Fast | `haiku` | newest Luna (`gpt-*-luna`) | low | Scouting: lookups, big reads, long logs, research |

Claude Code: the aliases `opus`, `sonnet` and `haiku` always mean the newest model of that family on
Anthropic's API. Codex has no such alias: use the newest version of the family in your model list,
and move to the next one when it appears.

## Who does what

- **The thread I talk to** plans with me and delegates. For a planning or brainstorming session I
  switch it to the strong tier (`/model opus`); for everyday work it stays on the workhorse.
- All work is one hop: my thread to an agent. No managers in between.
- The model I talk to directly (for example Fable) is never launched as a subagent.

| Role | Tier | Use for |
| --- | --- | --- |
| scout | Fast | Find, read, summarise. Never fixes |
| planner | Strong | Brainstorming, feature plans, architecture, critical builds (security, payments, data migrations) |
| implementer | Workhorse | The default builder |
| ui-builder | Strong (`opus`, medium) for new or design-bearing screens; Workhorse for small UI fixes | New or design-bearing screens |
| reviewer | Workhorse, a different family from the builder when possible | Reviewing a diff against its intent |
| ui-checker | Workhorse | Opening built UI in a browser and reporting what's broken |

Never: maximum effort unless I ask, or a silent switch to a more expensive model when one is
unavailable. Say so instead.

## Review loop

Named by what I say ("<model> loop"). Cheapest first; when a reviewer returns an empty or partial
round, move one row down and carry the findings over.

| I say | Model, effort | Rounds | Good for |
| --- | --- | --- | --- |
| sonnet loop | `sonnet`, medium | 2 | Docs, config, small UI |
| terra loop (default) | newest Terra, medium | 2 | Most code changes |
| opus loop | `opus`, medium | 3 | Design and architecture judgment |
| sol loop | newest Sol, medium | 3–5 | Security, auth, data loss, concurrency |

## Launch

1. The brief's first line is `Role: read and follow <role file>.` (hooks key on it). Then `Goal:`,
   the files the lane owns, and `Done when:` with the check that proves it; not the steps.
2. One agent per batch of related tasks (same files or surface). Each lane gets exclusive files and
   its own worktree. Only my thread starts agents.
3. Check a lane with a short read of its latest activity, never a whole transcript. Open a few of a
   checker's screenshots before trusting it.
4. A thread idle over an hour is cold: start a fresh one with a handoff note instead of continuing it.
5. Switching a lane's model: stop it, cancel anything it has queued, confirm it stopped, then relaunch.

## Which machine

| Machine | Send it |
| --- | --- |
| Laptop | Browser checks, signed-in sessions, simulators, anything I click. Only with memory to spare |
| <Remote machine, if you have one> | The default: builds, checks, crawls, research, parallel agents |

## Scheduled tasks

Scheduled runs use the workhorse tier unless I name a model. A scheduled task usually keeps the
model of the thread that created it, so create it from a workhorse-tier thread, not from a planning
session on the strong tier.

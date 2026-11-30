<!--
Template of a model routing sheet. Keep it next to your AGENTS.md / CLAUDE.md. Fill in the models
you actually have; the point is the shape, not these exact picks.
-->

# Model routing

Briefs name a role; this file maps roles to models. When a model ships, edit only here.

## Who does what

- **Orchestrator:** the thread I talk to (your strongest model). It talks with me, plans, writes
  briefs, integrates and verifies. It does no heavy reading and no building: it delegates both.
- All work is one hop: orchestrator to builder. No managers in between.

| Role | Model, effort | Use for |
| --- | --- | --- |
| scout | the cheapest fast model, low effort | Lookups, big reads, long logs, research |
| planner | the strongest model, high effort | Shaping a feature, architecture, cross-cutting code |
| implementer | a mid model, medium effort; the cheapest for mechanical edits | Default builder: small fixes, content, docs |
| ui-builder | the model with the best taste you have | Every UI build and iteration round |
| backend-builder | a strong coding model, medium effort | Workers, routers, data, migrations |
| reviewer | a different model from the builder (see Review loop) | Review loops, only when I ask by name |
| ui-checker | a mid model with a browser | Checking built UI for what is broken |

Never: a model I have not approved, maximum effort unless I ask, or a silent switch to a more
expensive model when one is unavailable. Say so instead.

## Review loop

Named by what I say ("<model> loop"). Cheapest first; when a reviewer returns an empty or partial
round, move one row down and carry the findings over.

| I say | Model, effort | Rounds | Good for |
| --- | --- | --- | --- |
| <cheap> loop | <mid model>, medium | 2 | Docs, config, small UI |
| <default> loop | <strong coding model>, medium | 2 | Most code changes |
| <hard> loop | <strongest model>, medium | 3–5 | Security, auth, data loss, concurrency |

## Launch

1. The brief's first line names the role file; the brief gives the outcome, the files the lane owns
   and the check that proves it, not the steps.
2. One agent per batch of related tasks (same files or surface). Each lane gets exclusive files and
   its own worktree. Only the orchestrator starts agents.
3. Check a lane with a short read of its latest activity, never a whole transcript. Open a few of a
   checker's screenshots before trusting it.
4. A thread idle over an hour is cold: resume it with fresh context plus a handoff note.

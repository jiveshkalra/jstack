---
name: handoff
description: 'Use when Jivesh says "handoff": make the Notion project page true before the session stops.'
argument-hint: "what the next session should focus on (optional)"
---

Make the project page true so an agent with no chat context knows what is done, what is running,
what is unverified, and what to do next. The page shape is defined once, in the `gameplan` skill
(§ The project page); update its parts in place, never append a second copy.

- **Intent**: rewrite it if the goal moved this session.
- **Decisions**: one dated line for every ruling, pivot or dropped approach this session, with a
  pointer (PR, SHA, `file:line`). A reversed call gets a new line; leave the old one.
- **Plan**: every row you touched has its true status and PR link. A half-built row stays In
  progress, and **Now** says why.
- **Ideas**: anything parked this session, one line each.
- **Now**: running, next (as a command, e.g. `/ship <row>`), and unverified, in those words: what
  was checked and passed, what was seen in a browser, what is only believed. Name live state a
  fresh agent could damage: worktree paths and branches (`locus feature row status <slug>`), running
  processes (`locus dev ps`), unpushed commits, any Cloud Run revision you deployed.
- Handoffs rows only for what is owed per CLAUDE.md: credentials, env values, access or a manual
  step from Jivesh; release readback or browser proof owed by an agent. Ask any open ruling in chat
  before stopping.

No secrets or personal data on the page: name where a credential lives, never its value.

If Jivesh passed a focus, order **Now** around it. Then report per CLAUDE.md with the page URL and
the one-line next step. Do not start it.

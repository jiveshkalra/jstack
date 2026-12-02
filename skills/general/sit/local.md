# Local additions (not shared)

- **The board is the feature's Notion project page** (make it in step 1, per `gameplan`), under
  Intent, Walkthrough, Decisions and Shape; update it after every decision. The finished board goes
  to `gameplan`; a small, obvious change goes to `ship`.
- **Locus web: ask who gets it, first.** When the change touches Locus web (`apps/locus-web`), the
  first card asks: early test users only (behind the early-access gate), or all Locus users? Record
  it as the first decision. It decides the gating, what "done" means and how it is checked.
- Show things with `send_to_user` or the gallery. Mobbin references come from the `mobbin-scout`
  agent, only when asked. For big work, the shape may use an arena of models.
- Anything needing Jivesh mid-session: a question card plus a spoken `~/.agents/bin/speak` ping.
- A correction during the session: offer `/correct` at the end.

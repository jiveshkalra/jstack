# jstack

jstack is the one home for Jivesh's agent skills. Public. Skills listed in `share.txt` are written for anyone; the rest are tuned to Jivesh's own setup.

## Rule

jstack is the one source. Your live skill folders (`~/.agents/skills`, `~/.claude/skills`, and the
Codex skills that exist in `~/.codex/skills`) are links into it, so an edit here is live everywhere.

- **New or changed skill:** edit it here, in the right folder, then run `bin/install` (links any new
  skill; never overwrites a copy that differs). `install.skip` lists links it must never make.
- **Check:** `bin/check` before every commit. It fails on a bad frontmatter, a stray `.bak` file
  (git history is the backup), or personal text in a shared skill, and says how to fix each.
- **Personal parts of a shared skill** go in a `local.md` next to its `SKILL.md`. The skill reads it
  if it exists; export leaves it out.
- **Sharing:** add the name to `share.txt`, run `bin/check`, then `bin/export [folder]` for a clean
  copy with a README and credits. Skills not in `share.txt` stay private.

## Layout

```
skills/
  coding/   building, shipping, reviewing, CI, repos
  design/   UX, screens, diagrams, images
  general/  working style, understanding, and everything else
  growth/   SEO audits, Reddit, leads, customer email
```

Each skill is a folder `skills/<category>/<name>/` with a `SKILL.md` and any `references/`.
Descriptions are trigger cues under 50 words (about 100 tokens), because every description loads
into every session; `bin/check` enforces it.

## New here

Install the `jstack-setup` skill and ask it "set me up" or "which skill should I use". It explains
the philosophy, each shared skill, and carries templates of the working agreement (`AGENTS.md`),
model routing (`models.md`) and charter to make your own.

## Skills by category

### coding

- `blast-radius`
- `council`
- `file-pr`
- `full-send`
- `gameplan`
- `modernize`
- `pr-babysit`
- `preview`
- `prod-cron-job`
- `prototype`
- `review-loop`
- `ship`
- `ui-council`
- `walk`

### design

- `codex-imagegen`
- `sit-ui`
- `stack-diagram`

### general

- `brainstorming`
- `check-in`
- `coordinator`
- `correct`
- `ego-browser`
- `handoff`
- `how`
- `html`
- `jstack-setup`
- `restate`
- `sharpen`
- `sit`
- `teach`
- `wait-what`
- `why`

### growth

- `customer-email`
- `local-visibility-audit`
- `reddit-automation`
- `reddit-leads`

## Credits

`how`, `why`, `teach`, `restate`, `sharpen`, `sit` and `blast-radius` build on Lauren Tan's pstack.
`file-pr`, `council`, `full-send`, `modernize`, `pr-babysit` and `review-loop` are adapted from Theo
Browne's tstack (MIT, `NOTICE` in each folder). `brainstorming` is from obra/superpowers (MIT).
`stack-diagram` is by caru-ini (MIT).

## Notes

- `ego-browser` is copied from `~/.local/share/ego/ego-skills`, and `codex-imagegen` from `~/.codex/skills`. Both are also maintained elsewhere, so the live copy may move ahead of this one.
- Not included: `~/.claude/skills/synced` (managed by Claude, not authored here), `.trash`, `.DS_Store`, `*.bak-*` files.

## Archive

`archive/ux-skills-2026-11-27/` holds the 18 general UX skills (the Intent set), archived on 2026-11-27 and linked nowhere. To bring one back, move its folder into `skills/design/` and link it.

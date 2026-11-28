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
  audit/    audits of a brand, site or system
  coding/   building, shipping, reviewing, CI, repos
  design/   UX, design systems, words, decks, creatives
  general/  working style and everything else
```

Each skill is a folder `skills/<category>/<name>/` with a `SKILL.md` and any `references/`.

## Skills by category

### audit

- `local-visibility-audit`

### coding

- `architect`
- `benchmark-checklist`
- `blast-radius`
- `ci-step-audit`
- `council`
- `engineering-foundations`
- `file-pr`
- `full-send`
- `gameplan`
- `locus-feature-orchestrator`
- `locus-feature-planning-room`
- `modernize`
- `pr-babysit`
- `preview`
- `prod-cron-job`
- `prototype`
- `ship`
- `terra-loop`
- `ui-council`
- `walk`

### design

- `codex-imagegen`
- `landing-page`
- `launch-creatives`
- `sit-ui`
- `stack-diagram`
- `thinking-jobs-to-be-done`

### general

- `brainstorming`
- `check-in`
- `coordinator`
- `correct`
- `customer-email`
- `ego-browser`
- `handoff`
- `how`
- `html`
- `reddit-automation`
- `reddit-leads`
- `restate`
- `sharpen`
- `sit`
- `teach`
- `wait-what`
- `why`

## Notes

- `ego-browser` is copied from `~/.local/share/ego/ego-skills`, and `codex-imagegen` from `~/.codex/skills`. Both are also maintained elsewhere, so the live copy may move ahead of this one.
- Not included: `~/.claude/skills/synced` (managed by Claude, not authored here), `.trash`, `.DS_Store`, `*.bak-*` files.

## Archive

`archive/ux-skills-2026-11-27/` holds the 18 general UX skills (the Intent set), archived on 2026-11-27 and linked nowhere. To bring one back, move its folder into `skills/design/` and link it.

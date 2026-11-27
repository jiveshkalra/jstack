# jstack

jstack is the one home for Jivesh's agent skills. Private, because skills carry internal paths and names.

## Rule

A new skill is written here first, in the right folder, then linked into `~/.agents/skills/<name>` and `~/.claude/skills/<name>`.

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

### design

- `articulate`
- `blueprint`
- `codex-imagegen`
- `evaluate`
- `fortify`
- `include`
- `intent`
- `investigate`
- `journey`
- `landing-page`
- `launch-creatives`
- `localize`
- `measure`
- `organize`
- `present`
- `sit-ui`
- `specify`
- `stack-diagram`
- `storytelling`
- `strategize`
- `thinking-jobs-to-be-done`
- `transpose`
- `wireframe`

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
- `philosopher`
- `reddit-automation`
- `reddit-leads`
- `restate`
- `sharpen`
- `sit`
- `ste`
- `teach`
- `wait-what`
- `why`

## Notes

- `ego-browser` is copied from `~/.local/share/ego/ego-skills`, and `codex-imagegen` from `~/.codex/skills`. Both are also maintained elsewhere, so the live copy may move ahead of this one.
- Not included: `~/.claude/skills/synced` (managed by Claude, not authored here), `.trash`, `.DS_Store`, `*.bak-*` files.

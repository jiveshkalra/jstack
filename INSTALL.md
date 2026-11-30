# Installing jstack (for agents)

You are an agent setting jstack up for a person. Follow these steps in order. Ask the person only
the questions in step 1, as question cards if your harness has them, with the default first. Before
you overwrite anything they already have, copy it to `<file>.bak-<date>`.

The goal: their chosen skills installed for every agent they use and **updated by themselves** when
jstack changes, plus a working agreement (`AGENTS.md`) and model routing (`models.md`) written for
their job, not for a developer by default.

## 1. Ask three things

1. **What is your work?** Developer / Design / Growth, SEO or marketing / Something else (ask for
   one line).
2. **Which agents do you use?** Claude Code / Codex / Cursor / several (look at which of `~/.claude`,
   `~/.codex`, `~/.cursor` exist and suggest those).
3. **How should skills stay up to date?**
   - **Automatic through skills.sh (default).** Installed with the `skills` CLI and updated by it
     every day. Best for most people.
   - **A git clone.** The repo is cloned and each skill folder is linked into the agents' skill
     folders; a daily `git pull` updates everything at once. Best for people who will also write
     or edit skills.

Then tell them in three lines what you are about to install, and go.

## 2. Pick the skills

Install **Everyone** plus their role's set. Offer the rest by name; don't install everything.

| Set | Skills |
| --- | --- |
| Everyone | `jstack-setup`, `restate`, `sit`, `sharpen`, `check-in`, `wait-what`, `how`, `why`, `teach`, `html` |
| Developer | `file-pr`, `blast-radius`, `review-loop`, `pr-babysit`, `full-send`, `modernize`, `brainstorming`, `preview`, `stack-diagram` |
| Design | `sit-ui`, `prototype`, `preview`, `stack-diagram`, `brainstorming`, `codex-imagegen` |
| Growth, SEO, marketing | `local-visibility-audit`, `reddit-automation`, `reddit-leads`, `customer-email`, `ego-browser` |

`gameplan`, `ship`, `coordinator`, `handoff`, `walk`, `prod-cron-job` and the council skills are
tuned to the Locus Intelligence team's own repo and tools. Install them only for that team.

## 3. Install the skills

### Option A: skills.sh (default)

```sh
npx -y skills add jiveshkalra/jstack -g -y \
  -a claude-code -a codex \
  -s restate -s sit -s sharpen   # one -s per skill from step 2
```

Use one `-a` per agent from step 1 (`claude-code`, `codex`, `cursor`, `gemini-cli`,
`github-copilot`, …; `npx skills add --help` lists them). `-g` installs for the user, not one
project. Check with `npx skills list -g`.

**Make it update itself.** Add a daily job that runs the update. On macOS or Linux, add this line
with `crontab -e` (use the full path from `command -v npx`, because cron has a short PATH):

```
0 10 * * * /full/path/to/npx -y skills update -g -y >/dev/null 2>&1
```

Run `npx -y skills update -g -y` once now to prove it works, and show the person the output.

### Option B: a git clone

```sh
git clone https://github.com/jiveshkalra/jstack ~/.jstack
```

For each chosen skill, link its folder into each agent's skill folder (`~/.claude/skills`,
`~/.codex/skills`, …), creating the folder if needed:

```sh
ln -s ~/.jstack/skills/general/sit ~/.claude/skills/sit
```

Skills sit in `skills/<category>/<name>`; `ls ~/.jstack/skills/*/` shows where each one is. Never
replace an existing folder of the same name; ask first.

**Make it update itself:**

```
0 10 * * * git -C ~/.jstack pull --ff-only -q
```

Because the skills are links, a pull is live everywhere at once. A new skill that appears in jstack
still needs its own link.

### Either way

- **Don't edit installed skill files.** An update overwrites them. A person's own additions belong
  in their `AGENTS.md`, or (Option B) in a `local.md` next to the skill's `SKILL.md`, which the skill
  reads and git leaves alone.
- **Jivesh's own machine:** don't run this. jstack is already the live source there (`bin/install`).

## 4. Write their AGENTS.md, models.md and charter.md

The templates are in `skills/general/jstack-setup/templates/` (in the clone, or in the installed
`jstack-setup` folder). These three files are **the person's own**: copy them, never link them, and
fill them in with the person. Updates to jstack never touch them.

| File | Where | Who edits it |
| --- | --- | --- |
| `AGENTS.md` | `~/.claude/CLAUDE.md` for Claude Code, `~/.codex/AGENTS.md` for Codex (same text in both) | The person, with agents proposing changes |
| `models.md` | next to it | The person |
| `charter.md` | next to it | Only the person |

If they already have a `CLAUDE.md` or `AGENTS.md`, merge: keep every line of theirs, add what is
missing, and show them the diff before saving.

Fill in every `<angle bracket>` by asking, one question at a time, then adapt the template to the
role:

### Developer

Keep the templates almost as they are.
- `AGENTS.md`: keep **Code** and **Proof**. Ask for their spend cap and their repo's check commands.
- `models.md`: keep the full role table (scout, planner, implementer, ui-builder, backend-builder,
  reviewer, ui-checker) and the Review loop. Fill in the models they actually have access to.
- **Agent profiles** (Claude Code only): link each file in `templates/agents/` into
  `~/.claude/agents/` (Option B: from the clone; Option A: from the installed `jstack-setup`
  folder), so they update with the rest. Set `"env": {"CLAUDE_CODE_SUBAGENT_MODEL": "sonnet"}` in
  `~/.claude/settings.json` so a subagent that names no model doesn't run on the expensive one.

### Design

- `AGENTS.md`: keep **Proof**, and replace most of **Code** with: show every screen and state as
  screenshots, use the product's design system, one finished design rather than many experiments.
- `models.md`: three roles are enough: **builder** (the model with the best taste they have),
  **checker** (a mid model with a browser, for broken layouts), **scout** (cheap, for references
  and reading). Keep `ui-builder` and `ui-checker` profiles if they use Claude Code.

### Growth, SEO, marketing

- `AGENTS.md`:
  - remove **Code**;
  - replace the dangerous list with what can't be taken back in their work: publishing or posting
    anything public, emailing or messaging customers, ad spend and bid changes, editing live
    listings (Google Business Profile, directories), anything under the company's name;
  - add **Real data or honest silence** near the top: no invented numbers, rankings, quotes or
    sources; every figure says where it came from;
  - add a **Voice** section: who they write for, words to use and avoid, two short examples.
- `models.md`: drop the build roles. Three are enough:

  | Role | Model | Use for |
  | --- | --- | --- |
  | researcher | a cheap fast model | Reading pages, threads, exports and reports; summarising |
  | writer | the strongest model they have | Audits, decks, emails, posts, strategy |
  | checker | a different model from the writer | Fact-checking numbers and claims before anything goes out |

- No agent profiles needed.

### Something else

Start from the Growth version (no Code section, the dangerous list rewritten for what is
irreversible in their work), then ask what they produce and who checks it.

## 5. Prove it and hand over

1. List what is installed (`npx skills list -g`, or `ls -l` on each skill folder) and show it.
2. Run the update command once and show the output.
3. Start a fresh session and have the person say **"jstack setup"**: the guide should load and
   answer. Then ask them to try `restate` on a real task.
4. Tell them, in plain words: what was installed, that it updates itself every morning, which three
   files are theirs to edit, and that "which skill should I use" is always a question they can ask.

## Optional extras

- **cache-tax** (Claude Code, for long sessions): stops an accidental expensive send after a long
  break and keeps the prompt cache warm. See the README's "The prompt cache plugin".
- **A skill repo of their own:** when they start writing skills, Option B's layout (one git repo,
  linked into every agent's folder, a check that fails on long descriptions) scales well. See the
  README's "Maintaining this repo".

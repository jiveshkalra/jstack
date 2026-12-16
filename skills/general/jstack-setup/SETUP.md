# Setting jstack up (for agents)

You are an agent setting jstack up for a person. Run this again any time: every step checks what
is already there and only adds what is missing. Follow these steps in order. Ask the person only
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

Save the answers, so "jstack update" ([UPDATE.md](UPDATE.md)) never asks again (the script is in this skill's `bin/`; step
3 puts it on the path):

```sh
jstack-changes set role developer      # or design, growth, other
jstack-changes set agents claude-code,codex
jstack-changes set install skills.sh   # or clone
```

## 2. Pick the skills

Install **Everyone** plus their role's set. Offer the rest by name; don't install everything.

| Set | Skills |
| --- | --- |
| Everyone | `jstack-setup`, `restate`, `sit`, `check-in`, `wait-what`, `teach`, `html` |
| Developer | `file-pr`, `blast-radius`, `review-loop`, `pr-babysit`, `full-send`, `modernize`, `brainstorming`, `prototype`, `stack-diagram` |
| Design | `sit-ui`, `prototype`, `make-interfaces-feel-better`, `stack-diagram`, `brainstorming` |
| Growth, SEO, marketing | `local-visibility-audit`, `reddit-quora-audit`, `customer-email`; `ego-browser` comes with the Ego app |

`gameplan`, `ship`, `coordinator`, `handoff`, `walk`, `prod-cron-job` and the council skills are
tuned to the author's own team, repo and tools. Install them only for that team.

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
- **The maintainer's machine:** don't run this part; jstack is the live source there (`bin/install`).

### Scripts

Some skills and the cache guard call small scripts in a `bin/` folder inside the skill. Link each
one into `~/.jstack/bin` (`ln -s <installed skill>/bin/<script> ~/.jstack/bin/<script>`); the skill
folders update in place, so the links stay current. Make them executable and add `~/.jstack/bin`
to the person's `PATH` in their shell profile. `sit-ui` uses `ui-live`, `prototype` uses
`ui-gallery`; skill text that names a script by path in another bin folder means this folder.

## 4. Write their AGENTS.md, models.md and charter.md

The templates are in `skills/general/jstack-setup/templates/` (in the clone, or in the installed
`jstack-setup` folder). These three files are **the person's own**: copy them, never link them, and
fill them in with the person. Updates to jstack never touch them.

| File | Where | Who edits it |
| --- | --- | --- |
| `AGENTS.md` | `~/.claude/CLAUDE.md` for Claude Code, `~/.codex/AGENTS.md` for Codex (same text in both) | The person, with agents proposing changes |
| `models.md` | next to it | The person |
| `charter.md` | next to it | The person, with agents proposing changes |

If they already have a `CLAUDE.md` or `AGENTS.md`, merge: keep every line of theirs, add what is
missing, and show them the diff before saving.

After writing each file, record it, so later updates can apply jstack's changes to it without
touching the person's own lines:

```sh
jstack-changes record ~/.claude/CLAUDE.md AGENTS.md
jstack-changes record ~/.codex/AGENTS.md AGENTS.md
jstack-changes record "$HOME/.claude/models.md" models.md
```

The agreement is theirs to shape by talking to their agent ("add a rule that...", "drop the PR
section"). jstack's later changes arrive through "jstack update" as proposals, never overwrites.

Fill in every `<angle bracket>` by asking, one question at a time, then adapt the template to the
role:

### Developer

Keep the templates almost as they are.
- `AGENTS.md`: keep **Code** and **Proof**. Ask for their spend cap and their repo's check commands.
- `models.md`: keep the full role table (scout, planner, implementer, ui-builder, backend-builder,
  reviewer, ui-checker) and the Review loop, with the tiers from step 5.
- Agent profiles: all of them (step 5).

### Design

- `AGENTS.md`: keep **Proof**, and replace most of **Code** with: show every screen and state as
  screenshots, use the product's design system, one finished design rather than many experiments.
- `models.md`: three roles are enough: **builder** (workhorse; strong for a flagship screen),
  **checker** (workhorse with a browser, for broken layouts), **scout** (fast, for references and
  reading). Agent profiles: `scout`, `planner`, `ui-builder`, `ui-checker` (step 5).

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
  | researcher | Fast | Reading pages, threads, exports and reports; summarising |
  | writer | Workhorse; Strong for strategy and big audits | Audits, decks, emails, posts |
  | checker | Workhorse, a different family from the writer when possible | Fact-checking numbers and claims before anything goes out |

- Agent profiles: `scout`, `planner` and `reviewer` (step 5); the reviewer doubles as the checker.

### Something else

Start from the Growth version (no Code section, the dangerous list rewritten for what is
irreversible in their work), then ask what they produce and who checks it.

## 5. Set the model defaults

The rule: **most work runs on the workhorse model at high effort, scouting on the fast one, and the
strong model only for brainstorming, planning and truly critical work.** Always the newest model of
each family, never a pinned version, so the next release is picked up with no edit.

| Tier | Claude Code | Codex | Effort |
| --- | --- | --- | --- |
| Strong: brainstorm, plan, critical | `opus` | newest `gpt-*-sol` | high |
| Workhorse: almost everything | `sonnet` | newest `gpt-*-terra` | high |
| Fast: scouts | `haiku` | newest `gpt-*-luna` | low |

### Claude Code

1. In `~/.claude/settings.json` (back it up first), set:

   ```json
   {
     "model": "sonnet",
     "env": { "CLAUDE_CODE_SUBAGENT_MODEL": "sonnet" }
   }
   ```

   `model` is the main session's default; `CLAUDE_CODE_SUBAGENT_MODEL` is the model for any subagent
   whose profile names none. Both are aliases, which mean the newest Sonnet on Anthropic's API.
   Never write a full model id such as `claude-sonnet-5-5`. (On Bedrock or Vertex an alias can lag
   behind; tell the person if they use one.)
2. Have the person run `/effort high` once in Claude Code; it is remembered.
3. **Agent profiles.** Link the profiles their role needs (step 4) from the installed
   `jstack-setup/templates/agents/` folder into the `agents` folder of `~/.claude`, so they update with the rest.
   Each profile sets its own tier: `scout` is `haiku`, low effort; `planner` is `opus`, medium (high only when you ask for it); every
   other profile is `sonnet`, high. Skip any name that already exists there and say so.
4. Tell the person: for a planning or brainstorming session, switch with `/model opus`, and back
   with `/model sonnet`.

### Codex

Codex has no "newest" alias, so pick the newest version of each family yourself: list the models
(the `/model` picker in Codex, or `~/.codex/models_cache.json`) and take the highest version number
of `gpt-*-terra`, `gpt-*-sol` and `gpt-*-luna`. In `~/.codex/config.toml` (back it up first):

```toml
model = "<newest terra>"
model_reasoning_effort = "high"

[profiles.plan]
model = "<newest sol>"
model_reasoning_effort = "high"

[profiles.scout]
model = "<newest luna>"
model_reasoning_effort = "low"
```

Tell the person: `codex --profile plan` for planning, and say **"update my models"** to any agent
when a new Sol, Terra or Luna ships; it re-runs this step.

In `models.md`, write families ("newest Terra"), never versions, so the file never goes stale.

## 6. Add the starter hooks (Claude Code)

Hooks are code that runs on every tool call and can block it with a message naming the fix. They
are the best way for the person to make the setup theirs. Follow
`jstack-setup/templates/hooks/README.md`: copy the hooks into `~/.claude/hooks/` (copies, so they
can change them), merge `settings-snippet.json` into the `hooks` key of `~/.claude/settings.json`
without removing hooks already there, record each copied hook
(`jstack-changes record ~/.claude/hooks/block-destructive.py hooks/block-destructive.py`), and prove
one works (`rm -rf /tmp/jstack-test` should be
blocked). `drafts-only.py` is in the set: agents draft mail, the person sends (it matters once
step 7 connects mail, calendar or files). For growth and marketing people, also offer a hook that
blocks their publish tools until they approve; that README ends with ideas by role.

## 7. Connect their data

An agent is only as useful as the data it can read. Offer the connections for their role from
`templates/connections.md` (and the team's own in this skill's `local.md`, when present), easiest
first: one card listing the ones that fit, defaults ticked. Then for each one they pick:
1. Add it to every agent from step 1, with the exact command in the table.
2. Have them sign in (`/mcp` in Claude Code, `codex mcp login <name>`) and prove it with one read:
   list one page, one recent email subject, one report row.
3. Record it: `jstack-changes set connections notion,gmail,...`.

Anything marked **needs a Cloud project** is not for a first setup unless they are a developer or a
team admin set it up for them. Any mail, calendar or file connection gets the `drafts-only.py` hook
(step 6): agents draft, the person sends.

## 8. Protect the prompt cache, for every agent

Providers keep a conversation's prompt cache for a while after the last message (Anthropic: 5
minutes, or 1 hour for Claude Code's main conversation; OpenAI: about 30 minutes; Gemini: best
effort). A message after a longer break re-sends the whole conversation at full price. Set up a
guard for each agent from step 1 that stops that send once, with the price, and lets a resend
through:

| Agent | What to install |
| --- | --- |
| Claude Code | The **compact-when-cold** mod (built on Karan Bansal's cache-tax, MIT): a cold, big session is compacted before the message goes out instead of being paused, and it can keep the cache warm. Run `~/.jstack/bin/claude-cache-mod` (linked in step 3). It backs up `~/.claude/settings.json`, sets `CLAUDE_CODE_ENABLE_FUNCTION_HOOKS` to `1` in `env`, removes any `CLAUDE_CODE_PLUGIN_DIRS` entry for a checkout of the mod, adds the `jiveshkalra/compact-when-cold` marketplace, installs and enables the mod, and turns cache-tax off (never both). Re-running it updates the mod to the newest commit. Prove it: `claude-cache-mod --check` prints `in place`, and a new session answers `/cache-tax` with a card that ends `guard       compact first, then send`. If they won't turn on function hooks, use the cache-tax hook form instead: `claude plugin marketplace add karanb192/claude-code-hooks` and `claude plugin install cache-tax@claude-code-hooks`. |
| Codex | `~/.codex/hooks.json`: `UserPromptSubmit` runs `~/.jstack/bin/cache-guard codex submit`, `Stop` runs `~/.jstack/bin/cache-guard codex stop`. Codex asks the person to trust a new hook once. |
| Factory Droid | `~/.factory/hooks.json`: `UserPromptSubmit` → `cache-guard droid submit`, `Stop` → `cache-guard droid stop`. |
| Gemini CLI | `hooks` in `~/.gemini/settings.json`: `BeforeAgent` → `cache-guard gemini submit`, `AfterAgent` → `cache-guard gemini stop`. |
| Cursor | `~/.cursor/hooks.json`: `beforeSubmitPrompt` → `cache-guard cursor submit`, `stop` → `cache-guard cursor stop`. |
| Copilot CLI, OpenCode, Amp | No guard: their hooks cannot stop a message (as of Dec 2026). Tell the person to start a new session after a long break. |

Use each agent's own hooks file format (read its docs; the event names above are exact). Keep any
hooks already there, back the file up first, and use the full path to `cache-guard`.
`cache-guard` picks the cache lifetime from the model name; the person can override it in
`~/.jstack/cache-guard.json` (`{"ttl_minutes": {"claude": 60}}` for an agent whose Claude calls
use the 1 hour cache).

Prove each one: `echo '{"session_id":"t","prompt":"hi"}' | ~/.jstack/bin/cache-guard codex submit`
prints nothing (a new session is never stopped).

## 9. Prove it and hand over

1. List what is installed (`npx skills list -g`, or `ls -l` on each skill folder) and show it.
2. Run the update command once and show the output.
3. Start a fresh session and have the person say **"jstack setup"**: the guide should load and
   answer. Then ask them to try `restate` on a real task.
4. Tell them, in plain words: to say **"jstack update"** when jstack announces a change (or once
   a week); what was installed, that it updates itself every morning, which files
   are theirs to edit (`AGENTS.md`, `models.md`, the charter, the hooks), that most work runs on
   Sonnet with Opus for planning, and that "which skill should I use" is always a question they can
   ask. Suggest: "when you correct an agent twice, ask it for a hook".

Last, mark everything in `CHANGES.md` as handled, so the first "jstack update" starts from here:
`jstack-changes applied <newest entry id>` (the newest `## yyyy-mm-dd-x` heading).

## Optional extras

- **A skill repo of their own:** when they start writing skills, Option B's layout (one git repo,
  linked into every agent's folder, a check that fails on long descriptions) scales well. See the
  README's "Maintaining this repo".

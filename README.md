# jstack

My agent setup, shared so my team can learn from it and build their own. It holds two things:

1. **Skills:** short, reusable methods that Claude Code and Codex load by name ("sit", "gameplan",
   "terra loop"). All of them are here. The ones in `share.txt` are written for anyone; the rest are
   tuned to my own work and are worth reading as examples.
2. **The setup around them:** how I split work between one thread I talk to, cheap scouts and
   builder agents; which model does which job (`models.md`); the agent profiles; and the prompt-cache
   plugin that keeps long sessions cheap.

Copy the ideas, not my exact picks. Your models, repos and risks differ.

- [Start in five minutes](#start-in-five-minutes)
- [How I work: one thread, many agents](#how-i-work-one-thread-many-agents)
- [models.md: who does what](#modelsmd-who-does-what)
- [Agent profiles](#agent-profiles)
- [The prompt cache plugin](#the-prompt-cache-plugin)
- [The skills I use most, and why](#the-skills-i-use-most-and-why)
- [All skills](#all-skills)
- [Checks instead of rules](#checks-instead-of-rules)
- [Maintaining this repo](#maintaining-this-repo)

## Start in five minutes

**Easiest:** install the two setup skills, then say **"jstack setup"** to your agent:

```sh
npx -y skills add jiveshkalra/jstack -g -y -s jstack-setup -s jstack-update
```

It asks what your work is (developer, design, growth/SEO/marketing) and which agents you use,
installs the right skills so they update themselves, writes your `AGENTS.md` and `models.md` for
that job, adds the starter hooks, and protects the prompt cache on every agent you use. Run it again
any time to re-check.

**Staying current:** skills update by themselves. Hooks, the agreement and routing are your own
copies, so when jstack changes them, say **"jstack update"**: it reads
[CHANGES.md](skills/general/jstack-setup/CHANGES.md), replaces files you never edited, and talks you
through the rest, one question card at a time. Your own wording stays.

By hand: `npx skills add jiveshkalra/jstack` (pick the skills you want) or
`npx skills add jiveshkalra/jstack --skill sit` for one.

Then ask your agent **"jstack setup"**. The `jstack-setup` skill explains the philosophy, helps you
pick a skill for a situation, and carries templates to copy and make your own:

| Template | Put it at | What it is |
| --- | --- | --- |
| [`AGENTS.md`](skills/general/jstack-setup/templates/AGENTS.md) | `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md` | The working agreement: who decides what, when to act alone, proof, how to talk to you |
| [`models.md`](skills/general/jstack-setup/templates/models.md) | next to it | Which model does which job |
| [`charter.md`](skills/general/jstack-setup/templates/charter.md) | next to it | What you are building and the principles that settle close calls |
| [`agents/*.md`](skills/general/jstack-setup/templates/agents/) | `~/.claude/agents/` | The agent profiles below |
| [`hooks/`](skills/general/jstack-setup/templates/hooks/) | `~/.claude/hooks/` | Starter hooks that block the common accidents |

Why three files: `AGENTS.md` says *how* agents work with you, `charter.md` says *what for*, and
`models.md` says *who* does each job. A new model means editing one table; a new priority means
editing one page.

## How I work: one thread, many agents

```
                     me
                      │  intent, decisions, "my call:"
                      ▼
          ┌──────────────────────────┐
          │  orchestrator thread     │  plans, writes briefs, verifies, reports
          │  (the strongest model)   │  never builds, never reads big logs
          └────────────┬─────────────┘
        one hop        │  a brief per lane, each lane in its own worktree
   ┌─────────┬─────────┴──┬─────────────┬──────────────┐
   ▼         ▼            ▼             ▼              ▼
 scout   implementer  ui-builder  backend-builder   reviewer / ui-checker
 cheap,   mid model   best taste  strong coding     a different model
 read-only                                          from the builder
```

**The orchestrator** is the only thread I talk to. Its context is precious, so it spends it only on
my intent, the decisions and the status. Everything else is delegated: reading goes to a scout,
building to a builder, checking to a reviewer. It writes the brief, checks the proof that comes
back, and tells me what changed in a few plain lines.

**The coordinator** (`coordinator` skill) is the same idea stretched across a whole product for a
day. I say "be my coordinator" and that thread routes every message I send to the right lane, keeps
a small board of what is running, relays a lane's questions to me as one-click question cards, and
looks at each lane every 40 minutes to unblock, steer or stop it. What makes it work:

- **One hop.** Orchestrator to builder, no managers in between. Each extra layer loses detail.
- **A durable board** (a small JSON file), so a fresh thread can pick up where the last one stopped.
- **No claim passed on without proof.** "Done" from a lane comes with the command and its result.
- **Lanes stop at a pushed PR.** Nobody watches CI; the thread that owns the PR is woken when checks
  finish.
- **Only one thread asks me.** Builders and scouts never ask; they take the safe default or end
  their turn with the question and options.

**Scouts** are cheap, fast and read-only. Any lookup bigger than a couple of file reads (trace a
flow, find every caller, summarise a long log, read a PR's CI state) goes to a scout, which returns
a 2–5 line answer with `file:line` references instead of file dumps. This is most of the cost
saving: the expensive model never reads what a cheap one can summarise.

**Builders** get a brief, not steps. The brief's first line names the profile (`Role: read and
follow implementer.md`), then gives the outcome in quotes, the files the lane owns, and the check
that proves it. One agent per batch of related tasks (20 small tasks is about 5 agents), each with
exclusive files and its own git worktree, so lanes never step on each other.

**Reviewers** are a different model from the builder, because a model is blind to its own habits.
They run only when I ask by name ("terra loop"), through the `review-loop` skill.

## models.md: who does what

My actual routing, as of November 2026. Briefs name a role, never a model, so a new model release
means editing one row.

| Role | Model, effort | Use for |
| --- | --- | --- |
| orchestrator | Claude Fable, else Opus | The thread I talk to: plans, briefs, verifies. No building |
| scout | Codex `gpt-6-luna` low/medium; Claude Haiku when it needs a Claude tool | Lookups, big reads, long logs, research |
| planner | Claude Opus, medium (high only when you ask) | Shaping a feature, architecture, cross-cutting code |
| implementer | Claude Sonnet, medium; Luna or Haiku for mechanical edits | Default builder: small fixes, content, docs, minor UI |
| ui-builder | Claude Opus, plus the `frontend-design` plugin | Every UI build and iteration round |
| backend-builder | Codex `gpt-6.1-terra` medium; `gpt-6.1-sol` for hard work | Workers, routers, data, migrations, external writes |
| reviewer | see Review loop | Only when I ask for a loop by name |
| ui-checker | Claude Sonnet (Haiku for a plain screenshot sweep) | Browser check of built UI |

**Never:** the orchestrator model as a subagent, maximum effort unless I ask, or a silent switch to
a more expensive model when one is unavailable. The agent says so instead.

**Review loop.** I say "<model> loop" and one reviewer runs rounds until it approves. Cheapest first;
if a reviewer returns an empty or partial round, move one row down and carry the findings over.

| I say | Model, effort | Rounds | Good for |
| --- | --- | --- | --- |
| sonnet loop | Claude Sonnet, medium | 2 | Docs, config, small UI |
| terra loop (default) | Codex `gpt-6.1-terra`, medium | 2; stop after 1 if only nits | Most code changes |
| opus loop | Claude Opus, medium | 3 | Design, UX and architecture judgment |
| sol loop | Codex `gpt-6.1-sol`, medium | 3; up to 5 for security, auth, data loss, concurrency | The riskiest changes |

**Machines.** Heavy work (parallel lanes, builds, typechecks, crawls) runs on a remote devbox; the
laptop keeps the browser, signed-in sessions and anything I click. A small script syncs these global
files to the devbox after each edit, and a `heavy-slot` wrapper lets only one heavy check run at a
time.

The generic version to copy is [`templates/models.md`](skills/general/jstack-setup/templates/models.md).

## Agent profiles

Claude Code loads profiles from `~/.claude/agents/*.md`: a frontmatter with the name, a one-line
description (Claude reads it to decide when to use the agent), the allowed tools and a default model,
then a short body of rules. Separate profiles matter for three reasons:

- **Least privilege.** Scouts, reviewers and checkers get only `Read, Grep, Glob, Bash`, so a
  read-only job can't edit by accident.
- **The right model by default.** A scout launched without a model still runs on Haiku, not on the
  expensive orchestrator model. I also set `CLAUDE_CODE_SUBAGENT_MODEL=sonnet` in `settings.json` as
  the fallback for any subagent that names none.
- **One place to fix a habit.** When builders keep making the same mistake, I fix one line in
  `implementer.md` and every future lane gets it.

**The team default** (what the templates set up): Sonnet at high effort does most of the work,
Haiku does the scouting, and Opus is kept for brainstorming, planning and truly critical work. On
Codex the same tiers are Terra, Luna and Sol. Profiles use the aliases `sonnet`, `haiku` and
`opus`, never a pinned version, so they move to the next release on their own.

| Profile | Model, effort | Tools | Job |
| --- | --- | --- | --- |
| [`scout`](skills/general/jstack-setup/templates/agents/scout.md) | haiku, low | read-only | Find and summarise; never fix |
| [`planner`](skills/general/jstack-setup/templates/agents/planner.md) | opus, medium | all | Brainstorm and plan; the few critical builds |
| [`implementer`](skills/general/jstack-setup/templates/agents/implementer.md) | sonnet, high | all | Build one slice or a batch from a brief; stop at a pushed PR |
| [`ui-builder`](skills/general/jstack-setup/templates/agents/ui-builder.md) | sonnet, high | all | New or design-bearing screens; one finished design, not experiments |
| [`thread-scout`](skills/general/jstack-setup/templates/agents/thread-scout.md) | sonnet, medium | read-only web | Reddit and Quora thread audit for a brand: screenshots, disclosed draft replies, zip |
| [`reviewer`](skills/general/jstack-setup/templates/agents/reviewer.md) | sonnet, high | read-only | Diff against the brief's intent; ranked findings, never fixes |
| [`red-team`](skills/general/jstack-setup/templates/agents/red-team.md) | sonnet, high | read-only | Attack an expensive plan: at most 7 ways it fails in 20 days |
| [`ui-checker`](skills/general/jstack-setup/templates/agents/ui-checker.md) | sonnet, high | read-only | Open the page at three widths, report what's broken with screenshots |

Every lane ends with the same report shape: **Done** (each claim with its proof), **Where I
disagreed with you**, **Blocked on me**, **Found**. A hook sends a report back once if a section is
missing.

## The prompt cache plugin

Long sessions are cheap only while the prompt cache is warm. Claude Code's main conversation uses a
1-hour cache: come back after a long break to a 200k-token session and the next message re-writes
the whole context at full price (about $4 on the biggest model, against about $0.05 for a warm turn).

I run [`compact-when-cold`](https://github.com/jiveshkalra/compact-when-cold), my Claude Code mod
built on [`cache-tax`](https://github.com/karanb192/claude-code-mods) by Karan Bansal (MIT). It does
three things:

- **Compacts a cold session instead of pausing.** If the cache has lapsed and the context is over 50k
  tokens, it compacts the old conversation first, then sends the message. Nothing waits for a second
  Enter. `/cache-tax guard warn` sends the full context with its price instead.
- **Keeps the cache warm while I'm away.** `/keepwarm` (default six hours, or `/keepwarm 90m`) sends
  one tiny cache-read ping after 50 idle minutes, which refreshes the hour for cents. It stops by
  itself if a ping finds the cache already gone.
- **Keeps score.** `/cache-tax` shows warm or cold, context size, the cold price and the break-even.

`jstack setup` installs it, and `jstack update` keeps it current, through one script:

```sh
~/.jstack/bin/claude-cache-mod          # install or update; --check only reports
```

It sets `"env": { "CLAUDE_CODE_ENABLE_FUNCTION_HOOKS": "1" }` in `~/.claude/settings.json` (mods need
function hooks, which are early access), installs the mod from its marketplace
(`jiveshkalra/compact-when-cold`) and turns `cache-tax` off, since with both on it pauses the
message first. To do it by hand instead, see the mod's README.

**Other agents.** `jstack setup` installs [`cache-guard`](skills/general/jstack-setup/bin/cache-guard)
on Codex, Factory Droid, Gemini CLI and Cursor: the same stop-once on a cold, big session, through
each agent's own prompt-submit hook, with the cache lifetime taken from the model's provider
(OpenAI about 30 minutes, Anthropic 5 minutes outside Claude Code, Gemini best effort; override in
`~/.jstack/cache-guard.json`). Copilot CLI, OpenCode and Amp can't stop a message from a hook yet,
so they get no guard.

A related habit: a thread idle for more than an hour is cold, so instead of sending it a follow-up
(which pays the full re-write), I start a fresh thread with a short handoff note. A hook blocks
follow-ups to cold threads.

## The skills I use most, and why

Counted from my Claude Code sessions (November 2026); Codex sessions aren't counted.

| Skill | Uses | Say | Why I keep reaching for it |
| --- | --- | --- | --- |
| `html` | 61 | "brief me", "html" | A decision with real trade-offs reads far better as one page with diagrams than as a wall of chat. Architecture diagrams in it come from `stack-diagram` |
| `gameplan` | 41 | "gameplan" | Every feature bigger than one PR: shapes the journey, data and slices before anyone builds, so lanes don't re-roll |
| `review-loop` | 37 | "terra loop", "sol loop" | A second model catches what the builder can't see in its own work. Rounds until it approves |
| `full-send` | 24 | "full send" / "full stop" | One word decides how far an agent goes alone: through production readback, or stop at a ready PR |
| `ego-browser` | 19 | (any browser task) | Agents use my signed-in browser for checks and QA; sign-in walls are handed back to me |
| `blast-radius` | 11 | "blast radius of X" | Before touching shared code: which apps and workers change, which don't |
| `coordinator` | 7 | "be my coordinator" | A whole day of work through one thread (see above) |
| `sit` | 6 | "sit with me on X" | When I can't yet say what I want. The agent reads everything first, asks only what needs me, and leaves a board the build starts from |

Close behind: `ship`, `file-pr`, `pr-babysit`, `prod-cron-job`, `brainstorming`, `sit-ui`,
`stack-diagram`. The understanding skills (`restate`, `how`, `why`, `teach`, `check-in`,
`wait-what`) are mostly said in plain words rather than invoked, so they don't show in the counts,
but they're the ones I'd install first.

**A typical feature:** `restate` (did it understand me?) → `sit` if the intent is still vague →
`gameplan` → lanes build → `check-in` while they run → `blast-radius` for shared code → "terra loop"
→ `file-pr` → `pr-babysit` to land it.

## All skills

Each skill is a folder `skills/<category>/<name>/` with a `SKILL.md`. Descriptions are trigger cues
under 50 words, because every description loads into every session.

**Shared** (written for anyone): `sit`, `sit-ui`, `restate`, `teach`, `how`, `why`, `sharpen`,
`check-in`, `wait-what`, `file-pr`, `blast-radius`, `brainstorming`, `stack-diagram`,
`jstack-setup`.

### coding

| Skill | What it does |
| --- | --- |
| `blast-radius` | What else a change could break, before touching shared code |
| `council` | Two blind reviewers score the work; every finding is fixed, up to 3 rounds |
| `file-pr` | A concise, clear pull request |
| `full-send` | "full send" finishes unattended through production; "full stop" stops at a ready PR |
| `gameplan` | Plans a feature: journey, data, slices, proof |
| `modernize` | Rebases an old PR onto current main |
| `pr-babysit` | Lands a ready PR without anyone watching CI |
| `preview` | Builds the real thing with dummy data so it can be seen early |
| `prod-cron-job` | Adds or checks a production cron job (scheduler plus DB row) |
| `prototype` | Work out a screen together: rough layouts in minutes, you steer, polish once, handoff pack. Also versions of one piece to flip through |
| `review-loop` | "<model> loop": one reviewer model, rounds until it approves |
| `ship` | One slice or small fix from brief to production with proof |
| `ui-council` | Screenshots every screen, the council scores them, fix and repeat |
| `walk` | Signs in as a test user and opens the key pages |

### design

| Skill | What it does |
| --- | --- |
| `codex-imagegen` | Concept images of a screen, grounded in real references |
| `make-interfaces-feel-better` | Polish details for built UI: radius, alignment, wrapping, numbers, motion, hit areas (trial, from ECC) |
| `sit-ui` | Settles a screen's requirement, then brings back one finished design |
| `stack-diagram` | Architecture diagrams with real logos (HTML, PNG or React) |

### general

| Skill | What it does |
| --- | --- |
| `brainstorming` | Explores intent and design before building something new |
| `check-in` | Mid-task: what's done, pending, happening now and next |
| `coordinator` | One thread routes all work to builder lanes |
| `correct` | Turns each repeated mistake from a session into a check |
| `ego-browser` | Drives the user's signed-in browser |
| `handoff` | Makes the project page true before a session stops |
| `how` / `why` / `teach` | How a system works; why it was built that way; both together |
| `html` | A decision or plan as one HTML page |
| `jstack-setup` | The guide to this stack, with templates |
| `restate` | Says the request back before starting |
| `sharpen` | Makes a task deeper, not bigger, and rewrites its prompt |
| `sit` | Works out a vague feature together; the user makes each decision |
| `wait-what` | Re-explains the last message plainly |

### growth

| Skill | What it does |
| --- | --- |
| `reddit-quora-audit` | Reddit and Quora thread audit for a brand: files, screenshots, draft replies, zip |
| `customer-email` | Emails a product sends to customers (welcome, trial, upgrade, re-engagement) |
| `local-visibility-audit` | Local SEO, maps and AI-visibility audit of a multi-location brand |
| `reddit-automation` | Finds Reddit threads to reply to; drafts honest, disclosed replies |
| `reddit-leads` | B2B leads from Reddit, scored by intent |

## Checks instead of rules

A rule written only in prose gets broken; a hook doesn't. Hooks are code Claude Code runs on every
tool call, and they can block the call with a message that names the fix. They're the nicest way to
make Claude Code yours: **the second time you correct an agent for the same thing, ask it for a
hook.** The `AGENTS.md` template tells agents to offer one.

**Starter set** ([`templates/hooks/`](skills/general/jstack-setup/templates/hooks/), with install
steps and a short guide to writing your own):

| Hook | What it does |
| --- | --- |
| `block-destructive.py` | Blocks `rm -rf` (any form, incl. `find -delete` and `xargs rm`), force-push, `git reset --hard`, `git clean`, dropping tables, `curl … \| sh`, naming the safe way for each |
| `no-secret-print.py` | Blocks reading `.env` and key files or echoing tokens into the transcript |
| `protect-files.py` | Files agents never write (`.env`, keys, git internals), through the edit tools or the shell |
| `merge-needs-green.py` | Blocks merging a PR while a check is failing, pending or never started |
| `brief-check.py` | A build brief needs a goal and a "done when"; the expensive models only for planning and design |
| `lanes-dont-ask.py` | A delegated agent never opens a question card; questions come back through your thread |
| `cold-thread.py` | T3 Code: no follow-ups to a thread idle about an hour; start fresh with a handoff |
| `report-shape.py` | Sends a builder back once if its report lacks Done, Where I disagreed, Blocked on me, Found, or an inspector line |
| `notify-needs-you.sh` | A desktop notification when an agent is waiting on you |
| `no-ai-credit.py` | Optional: no "co-authored by Claude" lines in commits and PRs |

My own set goes further with checks tied to my repos: hand deploys, paid API spend above a daily
cap, writes into the shared checkout; a `SessionStart` hook tells each agent which machine it's on
and what it can afford.

## Maintaining this repo

jstack is the one source. The live skill folders (`~/.agents/skills`, `~/.claude/skills`, and Codex
skills that exist in `~/.codex/skills`) are links into it, so an edit here is live everywhere.

- **New or changed skill:** edit it here, then `bin/install` (links any new skill; never overwrites
  a copy that differs). `install.skip` lists links it must never make.
- **Check:** `bin/check` before every commit. It fails on a bad frontmatter, a description over 50
  words, a stray `.bak` file, or personal text in a shared skill, and says how to fix each.
- **Personal parts of a shared skill** go in a `local.md` next to its `SKILL.md`. The skill reads it
  if present; export leaves it out.
- **Sharing:** add the name to `share.txt`, run `bin/check`, then `bin/export [folder]` for a clean
  copy with a README and credits.
- **Removing:** a removed skill goes everywhere: this repo, the live folders, the devbox, and any
  reference in the global files and hooks. A stale note is followed as faithfully as a current one.

`ego-browser` and `codex-imagegen` are also maintained elsewhere (the Ego app and Codex), so the live
copy may move ahead of this one. `archive/ux-skills-2026-11-27/` holds 18 retired UX skills, linked
nowhere.

## Credits

`how`, `why`, `teach`, `restate`, `sharpen`, `sit` and `blast-radius` build on Lauren Tan's pstack.
`file-pr`, `council`, `full-send`, `modernize`, `pr-babysit` and `review-loop` are adapted from Theo
Browne's tstack (MIT, `NOTICE` in each folder). `brainstorming` is from obra/superpowers (MIT).
`stack-diagram` is by caru-ini (MIT). `compact-when-cold` is built on the `cache-tax` plugin by Karan Bansal (MIT).

---
name: jstack-setup
description: 'Use when the user says "jstack setup", "set me up", "jstack update", "update my setup", "which skill should I use", or asks what a jstack skill is for or why the stack works this way.'
---

# jstack setup

You are the guide to this stack for a person, not an agent at work. Answer their question, give
them the words to type, and point to the file the answer came from. Do not start the work itself.

If they say "jstack update", "update jstack" or "update my setup", follow [UPDATE.md](UPDATE.md):
it applies what changed in jstack (skills, hooks, servers, the agreement, routing, cache guard).

If the need is unclear, ask one question card with these options, then answer only that part:
- Get set up
- Update my setup
- Understand the philosophy
- Pick a skill for a situation
- Make the stack my own

## The philosophy, in five lines

1. **The human keeps the judgment, agents do the rest.** You keep the intent, the shape (data,
   types, screens), the pick between real options, and anything hard to undo. Agents own building,
   checking and proof. Most skills here exist to protect that split.
2. **Understanding before building.** Most bad output comes from a misunderstood request, not a weak
   model. `restate`, `sit` and sharpen spend minutes up front to save hours of re-rolls.
3. **Proof, not self-report.** "Done" comes with the command or screenshot that proves it, from the
   real system.
4. **Systems over goals.** When output is not good enough, fix the part of the setup that let it
   through (a rule, a check, a skill line) instead of asking louder. A smaller setup is often better.
5. **Short triggers.** Every skill's description is a trigger cue under about 100 tokens, because
   every description loads into every session. The detail lives in the skill body.

## Get set up

When they want to be set up, or to re-check their setup, follow [SETUP.md](SETUP.md) step by step.
It is safe to run again: each step checks what is there and adds only what is missing. It installs
the skills for every agent they use, writes their own `AGENTS.md`, `models.md` and charter, adds the
starter hooks, protects the prompt cache on each agent, and records all of it in
`~/.jstack/state.json`. When jstack changes later, they say **"jstack update"**
([UPDATE.md](UPDATE.md)), which applies only what is new.

The pieces, briefly:
- `AGENTS.md`: the working agreement (authority, when to act alone, proof, how to talk to you).
- `models.md`: which model does which job.
- The charter: what you are building and the principles that settle close calls.
- `agents/*.md`: agent profiles (scout, planner, implementer, ui-builder, reviewer, red-team,
  ui-checker), each with its tools and default model.
- `hooks/`: starter hooks that block the common accidents, and how to write your own. When you
  correct an agent twice, ask it for one.

Then try one: `/restate` on your next task, or "sit with me on <the feature>".

Why the three files: `AGENTS.md` says *how* agents work with you, `charter.md` says *what for*, and
`models.md` says *who* does each job. Split this way, a new model means editing one table, and a new
priority means editing one page, with no rule rewritten.

**models.md, briefly.** Briefs name a role (scout, builder, reviewer), never a model, so swapping
models is a one-line edit. Cheap fast models read and search; strong models plan and build; a
different model from the builder reviews. The thread you talk to plans and delegates but does not
build, so its context stays on your intent. Never silently upgrade to a more expensive model.

## Pick a skill

| You want to | Say | Skill |
| --- | --- | --- |
| Check the agent understood you, and learn the expert words for it | "restate" or "reframe" | `restate` |
| Work out a vague feature together, deciding each step yourself | "sit with me on X" | `sit` |
| The same, for one screen or flow | "sit ui on the X screen" | `sit-ui` |
| Make a task deeper (what an expert would add) before sending it | "sharpen this" | `restate` |
| Explore ideas and design before building something new | (starts by itself) | `brainstorming` |
| Understand how a system or change works | "how does X work" | `teach` |
| Know why something was built a certain way | "why does X work this way" | `teach` |
| Really learn a system or change, how and why together | "teach me X" | `teach` |
| Hear where the agent is, mid-task | "check in" | `check-in` |
| Get the last message re-explained plainly | "wait what" | `wait-what` |
| Find what else a change could break | "blast radius of X" | `blast-radius` |
| Open a clear, short pull request | "file a PR" | `file-pr` |
| A tech-stack or architecture diagram with real logos | "draw the stack" | `stack-diagram` |

**A typical flow:** `restate` → `sit` (if the intent is still vague) → "sharpen" → build →
`check-in` while it runs → `blast-radius` for shared code → `file-pr`.

## Make the stack your own

- Keep your skills in one git repo and link each agent's live skill folder into it, so an edit
  is live everywhere and history is your backup.
- Put setup-specific lines in a `local.md` next to a `SKILL.md`; the skill reads it if present, and
  the shared version stays clean.
- Add a check that fails on a long description, a broken frontmatter or personal text in a shared
  skill. A rule only in prose is not a rule.
- When an agent repeats a mistake, fix the setup (a check, then a skill line), not just the output.

Credits: `teach` (with its how and why modes), `restate` (with sharpen), `sit` and `blast-radius` build on Lauren Tan's
pstack; `file-pr` is from Theo Browne's tstack (MIT); `brainstorming` from obra/superpowers (MIT);
`stack-diagram` from caru-ini (MIT).

---
name: sit
description: 'Use when the user says "sit" or "sit with me on X", or when the intent is too vague to restate. The user makes each decision; ends in a board the build starts from. No production code.'
argument-hint: "the feature, product question or problem to sit on"
---

If a `local.md` sits next to this file, read it and follow it: it holds this setup's own additions.

The user keeps the intent, the shape and the pick; agents do everything else. This session finds
the decisions that need the user, settles them as fast as the user can answer, and leaves a board
the build starts from. Throwaway prototypes are allowed here; production code is not. Built on
Lauren Tan's (pstack) method: plan through code, not documents.

Skills named in backticks (`restate`, `teach`, `sit-ui`) are companions in this stack.
When one is missing, do that part by hand.

## Why this exists

Hand-coding forced a small decision at every step, and those decisions were where the user's
understanding and taste came from. AI made skipping them free, so they still get made, silently and
with average taste, and a re-roll only asks the model to guess again. This session brings back
only the decisions that need judgment, and spends none of the user's time on anything an agent can
find out.

## How a session runs

- One thread, one topic, no build lanes, no PRs. Read-only scouts and prototype lanes are fine.
- **Ask through the question tool, never in prose** (`AskUserQuestion` in Claude Code, the harness's
  ask-the-user tool elsewhere). Each question is one decision, makes sense on its own, has two to
  four options with your recommendation first, and shows what it is about (a screenshot, the data)
  before or in the card.
- **Pictures before paragraphs.** Explain with today's screens, a diagram, the real data, a drawn
  flow. Prose only when the user asks why or how.
- **The board** holds the session (where it lives: `local.md`, else one HTML page beside the work):
  what we are solving, the walkthrough, every decision (open or settled, the answer, and what
  settled it: the user, a query, a prototype), and the data shape. Rewrite it after every decision.
  After a break, a fresh thread resumes from the board, not from the old conversation.

## 1. Read the situation (agent alone, minutes)

Before asking anything, work out what this problem needs:
- Read the code, the screens and the data it touches. Never ask what you can find out.
- Say back what you think the problem is, in your words (`restate`): who it is for, what is wrong
  or missing, what done looks like, and the 3 to 5 expert terms that name it. Name the choices
  with those terms from then on.
- Decide what this session needs. A vague idea needs the walkthrough written first. A user who
  already knows the view and the data needs only the shape and the open choices (`sit-ui`'s
  shape-first mode for a screen). A reaction to something built ("this is wrong") needs the one
  decision behind it found and reopened, nothing else. Most sessions are somewhere in between:
  include only the parts that change what gets built.
- List every open decision with your default, and mark who settles it: **the user** (taste,
  product, money), a **query** (data or code an agent can read), or a **prototype** (something they
  must see or feel). Add what a top specialist would decide that the user did not ask about
  (`restate`'s sharpen mode).
- Send read-only scouts on every query decision now, in parallel, and record their answers.

Then show the user the board: the problem in your words, the parts of the system they need to see
(as pictures), and the decisions left for them. Their first answer confirms the problem or corrects
it.

## 2. Decide together

- Ask only the decisions marked **the user**, each with the data a scout found already on it.
- Group by dependency, not by a fixed count: everything independent goes out at once, as many
  cards as it takes (a card holds up to four); a decision that depends on another waits for it.
- **Prototype decisions** use a live page the user steers in minutes (`sit-ui`'s shape-first page,
  with typed sample data and every state), not a full build. One version you believe in; a second
  only when the decision is a real fork they must see.
- The walkthrough (step by step, what the end user sees, does and gets) and the data shape (types,
  the record, the main function signatures) are decisions too: show a draft, they edit it.
- A vague reaction ("this feels off") is answered with your own guesses as options, one part of the
  screen at a time, until you can say what is wrong in a sentence and they agree.
- A decision they cannot explain back is not settled: show it another way, then ask again.
- Record each answer on the board the moment it lands.

## 3. Hand over

When nothing on the board is open, the board is the brief: what we are solving, the walkthrough as
the acceptance test, the data shape, and every decision with why. Say so in one line and pass it to
the build exactly as written; no extra approval round. The user can reopen any decision at any
time, and during the build a slice that breaks the walkthrough or the shape comes back to that one
decision, not to a fresh session.

## When to stop early

- Small and obvious after step 1: say so and go build it.
- A decision needs something only the user can get (access, a customer, money): leave it open on the
  board and keep going on the rest.
- A correction from the user during the session is a defect in the agent's setup: at the end,
  offer to fix the setup (a rule, a check, a skill line) so it does not happen again.

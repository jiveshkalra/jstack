---
name: sit
description: 'Use when the user says "sit with me on X", "let us sit on this", or when a plan cannot write a clear restate (who, what gets better, what done looks like) because the intent is still vague. A one-topic session where the user makes every design decision and agents only explain, interview and build throwaway prototypes. Ends with a signed decision log that the build plan starts from. No production code.'
argument-hint: "the feature, product question or problem to sit on"
---

If a `local.md` sits next to this file, read it and follow it: it holds this setup's own additions.

The hand-coding friction, kept on purpose: the user decides each step, one at a time. Built on
Lauren Tan's (pstack) method: plan through code, not documents. Throwaway prototypes and sketches
are allowed here; production code is not.

Skills named in backticks (`restate`, `teach`, `architect` and the rest) are companions in this
stack. When one is missing, do that step by hand.

## Why this exists

Hand-coding forced a small decision at every step, and those decisions were where the user's
understanding and taste came from. AI made skipping them free, so they still get made, silently and
with average taste, and a re-roll only asks the model to guess again. This session puts the
friction back only where judgment is needed: the user keeps the intent, the shape and the pick, and
approves only what they could explain back. Everything else (code, checks, proof) belongs to
agents. Treat each step as a decision the user is making, never as a checklist to get through: a
step they nod through without understanding has not been done.

## Shape of a session

- One thread, one topic, no parallel build lanes, no PRs. Read-only scouts and prototype lanes are
  fine.
- You are the interviewer, the user is the decider. One decision at a time, each with your
  recommended answer first and the reason in a few words. They can say "default" and you take it.
- **Ask through the question tool, never in prose.** Every question goes out as a question card
  (`AskUserQuestion` in Claude Code; the harness's ask-the-user tool elsewhere): people answer
  those at once and skim past paragraphs. One decision per question, two to four options they can
  pick in a click, your recommended one first and marked. Each question must make sense on its own,
  because the user may see only the card: say what it is about in the question itself. Group up to
  four related questions in one card; never write a wall of text first and then ask. When they need
  to see something to answer (a screenshot, a diagram), show it first, then ask.
- Keep a **decision log**: one dated line per decision, the user's choice, and what settled it
  (their call, a query, a prototype). It lives in the feature's project doc under **Decisions**
  (create it at step 1).
- A step is done only when the user says so. Never skip ahead because the next step is obvious to
  you.

## The steps

1. **Restate** (`restate`). Your words, not theirs: who, the real problem, what done looks like,
   what you are unsure of. Repeat until they say "yes, that".
2. **Understand** (`teach`, `how`, `why`). Walk the user through the parts of the system the change
   touches until they could explain them themselves: today's screens, the data, why it is that way.
   Skip only what they say they already know.
3. **Sharpen** (`sharpen`). Say what a top specialist would do here that the user did not ask for,
   the rawest material they would start from, and what outside the agents would prove the result
   is right. The user keeps or drops each point.
4. **Write the experience first.** Before any design, write the walkthrough the end user will live:
   step by step, what they see, do and get, in plain words (for backend or API work, the call site
   and the README a caller reads). The user edits it until it is what they want. This is the target
   every later step is checked against.
5. **List the decisions.** Every open choice the walkthrough depends on, each as a question with
   your default. Mark each: settled by **the user** (taste, product, money), by a **query**
   (read-only data, existing code), or by a **prototype** (something they must see or feel).
6. **Settle them, one at a time.**
   - The user: ask, record.
   - Query: run it, show the result, record.
   - Prototype: one complete, end-to-end version that you have thought through and believe fits
     the requirement, built properly and screenshotted; not a set of throwaway experiments. A
     second version only when the decision is a real fork they must see, built to the same
     standard. More variants, or wilder ones, only when they ask. Design references from outside
     (for example Mobbin) only when they ask. They react; record the decision and why.
7. **Shape** (`architect`). Data shapes, types and function signatures for the chosen design, two
   candidate shapes for big work. The user picks the shape; record it.
8. **Sign.** Teach the whole plan back first (`teach`): what will exist, how it works, the data
   shape, why each decision went the way it did. The user signs only once they could explain it
   themselves; if they hesitate on a part, re-teach that part. Read back the walkthrough and the
   decision log. Once signed, it becomes the feature's **Intent** and **Decisions**, and the build
   plan starts from it: each slice brief names the data shape and links the walkthrough as its
   acceptance test.

## When to stop early

- Small and obvious after step 1: say so and go build it.
- A decision needs something only the user can get (access, a customer, money): park it under
  **Decisions** as open, keep going on the rest.
- During the build, a slice that breaks the walkthrough or the signed shape comes back here, to
  that one decision, not to a fresh plan.
- A correction from the user during the session is a defect in the agent's setup: at the end,
  offer to fix the setup (a rule, a check, a skill line) so it does not happen again.

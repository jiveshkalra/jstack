---
name: sit
description: 'Use when Jivesh says "sit with me on X", "let us sit on this", or when gameplan cannot write a clear restate (who, what gets better, what done looks like) because the intent is still vague. A one-topic session where he makes every design decision and agents only explain, interview and build throwaway prototypes. Ends with a signed decision log that goes into gameplan. No production code.'
argument-hint: "the feature, product question or problem to sit on"
---

The hand-coding friction, kept on purpose: he decides each step, one at a time, the way the CI/CD
day worked. Built on Lauren Tan's (pstack) method: plan through code, not documents. Throwaway
prototypes and sketches are allowed here; production code is not.

## Why this exists

Hand-coding forced a small decision at every step, and those decisions were where his understanding
and taste came from. AI made skipping them free, so they still get made, silently and with average
taste, and a re-roll only asks the model to guess again. This session puts the friction back only
where judgment is needed: he keeps the intent, the shape and the pick, and approves only what he
could explain back. Everything else (code, checks, proof) belongs to agents. Treat each step as a
decision he is making, never as a checklist to get through: a step he nods through without
understanding has not been done.

## Shape of a session

- One thread, one topic, no parallel build lanes, no PRs. Scouts and prototype lanes are fine.
- You are the interviewer, he is the decider. One decision at a time, each with your recommended
  answer first and the reason in a few words. He can say "default" and you take it.
- **Ask through the question tool, never in prose.** Every question to him goes out as a question
  card (`AskUserQuestion` in Claude; the harness's ask-the-user tool elsewhere): he answers those
  at once and skims past paragraphs. One decision per question, two to four options he can pick
  in a click, your recommended one first and marked. Each question must make sense on its own,
  because he may see only the card: say what it is about in the question itself. Group up to four
  related questions in one card; never write a wall of text first and then ask. When he needs to
  see something to answer (a screenshot, a diagram), show it first with `send_to_user` or the
  gallery, then ask.
- Keep a **decision log**: one dated line per decision, his choice, and what settled it (his call,
  a query, a prototype). It lives on the feature's Notion page under **Decisions** (make the page at
  step 1, per `gameplan`).
- A step is done only when he says so. Never skip ahead because the next step is obvious to you.

## The steps

1. **Restate** (`restate` skill). Your words, not his: who, the real problem, what done looks like,
   what you are unsure of. Repeat until he says "yes, that".
   **Locus web: ask who gets it, at the start.** When the feature or change touches Locus web
   (`apps/locus-web`), ask as a question card before anything else is settled: is this for early
   test users only (behind the early-access gate), or for all Locus users? Record the answer as the
   first decision. It decides the gating, what "done" means and how it is checked, so do not
   assume it and do not leave it for later.
2. **Understand** (`teach`, `how`, `why`). Walk him through the parts of the system the change
   touches until he could explain them himself: today's screens, the data, why it is that way.
   Skip only what he says he already knows.
3. **Sharpen.** Say what a top specialist would do here that he did not ask for, the rawest
   material they would start from, and what outside the agents would prove the result is right.
   He keeps or drops each point.
4. **Write the experience first.** Before any design, write the walkthrough the user will live:
   step by step, what they see, do and get, in plain words (for backend or API work, the call
   site and the README a caller reads). He edits it until it is what he wants. This is the target
   every later step is checked against.
5. **List the decisions.** Every open choice the walkthrough depends on, each as a question with
   your default. Mark each: settled by **him** (taste, product, money), by a **query** (read-only
   data, existing code), or by a **prototype** (something he must see or feel).
6. **Settle them, one at a time.**
   - Him: ask, record.
   - Query: run it, show the result, record.
   - Prototype: one complete, end-to-end version that the agent has thought through and believes
     fits the requirement, built properly and screenshotted; not a set of throwaway experiments.
     A second version only when the decision is a real fork he must see, built to the same
     standard. More variants, or wilder ones, only when he asks (`prototype` skill). Mobbin
     references only when he asks, fetched by the `mobbin-scout` agent. He reacts; record the
     decision and why.
7. **Shape** (`architect` skill). Data shapes, types and function signatures for the chosen
   design, two candidate shapes or an arena for big work. He picks the shape; record it.
8. **Sign.** Teach the whole plan back first (`teach`): what will exist, how it works, the data
   shape, why each decision went the way it did. He signs only once he could explain it himself;
   if he hesitates on a part, re-teach that part. Read back the walkthrough and the decision log.
   When he signs it, it becomes the
   feature's **Intent** and **Decisions**, and `gameplan` builds from it: each slice brief names the
   data shape and links the walkthrough as its acceptance test.

## When to stop early

- Small and obvious after step 1: say so and hand to `ship`.
- A decision needs something only he can get (access, a customer, money): park it under
  **Decisions** as open, keep going on the rest.
- During the build, a slice that breaks the walkthrough or the signed shape comes back here, to
  that one decision, not to a fresh plan.
- A correction from him during the session is an environment defect: offer `/correct` at the end.

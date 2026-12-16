---
name: restate
description: 'Use when the user says "restate", "reframe", "in your own words" or "sharpen", or hands over a problem and asks what you think it is. Says it back with expert words, or deepens a task prompt.'
---

Adapted from pstack's `in-your-own-words` and `reframe` (Lauren Tan).

Read what the user gave you (their words, a thread, a ticket, a screen) and the code, files and data
it names. Start from those, not from a summary. Then reply in two parts.

**The problem, in your words** (at most 6 lines)

1. **Who** it is for, and what they are trying to get done.
2. **The problem underneath**: what is actually wrong or missing, not the fix they hinted at. If
   their words already contain a solution, name the problem that solution is for. If it could be
   more than one problem, list the two or three, each with the term that names it and the sign that
   tells it apart; say which you think it is and why.
3. **What done looks like** for that person, as something you could see or read back.
4. **What you are unsure of**: the one or two places you might have misread them.

**The words for it**

5. **3 to 5 expert terms**, ranked by how much each would change what gets built. For each: the
   term, its meaning in one plain sentence, the part of their description it names, and what it
   lets them ask an agent for.
6. **One or two neighbouring fields** that solved the same shape of problem under other names: what
   carries over, and where the analogy breaks.
7. **What they did not mention** but should care about.
8. **Their description, rewritten** with these words, at most 4 lines.

**Deep mode** ("reframe", "deep", or a new feature or engine): 8 to 10 terms and 2 or 3 fields, and
each term gets one real project, paper or system that uses it that way, with a link. Open every link
and confirm it uses the term that way; cut any citation you cannot confirm.

Rules:
- Do not propose a solution, plan or design yet. A term names the problem or a thing to ask for; it
  is not a plan.
- Do not repeat their phrasing back. New words prove you understood; echoed words prove nothing.
- A term earns its place only if it changes what gets built or asked for. No vocabulary for show,
  no padding.
- Outside deep mode, give no links: never cite from memory.
- If you cannot fill a line, say so plainly; that gap is the first thing to settle.
- Stop and wait for their correction. On a correction, restate again in full.

## Sharpen mode ("sharpen", "sharpen this")

Adapted from pstack's `sharpen`. The user wants a deeper version of a task, not a bigger one. Skip
the two parts above. Before rewriting the task, do four things:

1. Say what a top professional in this field would do here that they are not asking for.
2. Name the rawest material that professional would start from instead of what has already been
   digested.
3. Name the specific methods and tools they would use.
4. Say what, other than you or the user, would show the result is right.

Then rewrite their prompt to ask for exactly that. The rewritten prompt asks the agent to prototype
or measure any choice an experiment can settle and recommend from what it observed. Product and
preference choices no experiment can settle stay with the user.

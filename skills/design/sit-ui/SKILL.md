---
name: sit-ui
description: 'Use when the user says "sit ui" or "sit with me on this screen", brings a view and its data shape to make look great and work, or before UI work whose requirement is unclear.'
argument-hint: "the screen, part or flow (for example: the home page, the Competitors table)"
---

If a `local.md` sits next to this file, read it and follow it: it holds this setup's own additions.

Most weak UI comes from a weak understanding of what was wanted, not from weak design. So this
session spends its effort on the requirement, then trusts the agent with the design.

Two ways in. When the user arrives with the view already in mind and the shape of its data ("a
table of locations, each with these fields, grouped like this"), run **Shape-first** below.
Otherwise start at section 1.

## Shape-first

The user owns the view and the data shape; you make it look great and work, in rounds of
minutes.

1. **Take the brief as given.** Write the shape as types (TypeScript), then a fixture file built
   from them: the realistic case plus the worst cases (very long names, empty lists, one item, a
   large list, missing optional fields). Say back the view in three lines and show the types. Ask
   with a card only what is still open; never re-ask what the user said.
2. **Build one page that looks finished and works.** One self-contained HTML file: the fixture as
   JSON in a `<script>` block, the product's tokens copied in as CSS variables (from its global
   stylesheet), real interactions (sort, filter, expand, select, the main action). A small state
   bar at the top switches fixtures and states (realistic, empty, loading, error, worst case) and
   width (desktop, phone). Not grey boxes: this is the design, on fake data.
3. **Run it live.** `ui-live <page.html>` (in this skill's `bin/`) serves the page, opens it in the
   user's browser, and reloads it on every save. Run it in the background and keep its PID.
4. **Rounds.** Change only what the user named, save, and say back in one line what changed. Before
   each change copy the page to `v<n>.html` beside it, so any version can be opened again. One idea
   of your own per round at most, behind its own toggle in the state bar, never mixed in. Vague
   reactions go through section 3's questions.
5. **Lock.** When the user says yes: screenshot every state at desktop and phone into one folder
   and make a gallery of it; stop `ui-live` (its PID). The types, fixture and locked page are now
   the spec: build the real screen on the product's components to match it, with the types as the
   data contract. The HTML page is thrown away once the real screen ships.

## 1. Understand

Read first: the current screen, its code, its data and its real states. Never ask the user what you
can find out yourself.

Then talk with them until you could explain the screen to a stranger. What you need to know, in
whatever order the conversation goes:
- who uses it, and what they came to find out or do;
- what is wrong today, in the user's words, and what they mean by them (ask until the feeling is a
  concrete thing: "hard to comprehend" because of what?);
- what must be true when it is right, and how they would tell;
- what is fixed (data that exists, behaviour that must stay) and what is free;
- how far they want to go: a tune-up, a rework, or a rethink of what the screen is.

Ask through the question tool (`AskUserQuestion` in Claude Code), never in a paragraph: people
answer a question card at once and skim past prose. One decision per question, your best guess as
the first option, two to four options they can pick in a click, and each question clear on its
own. Up to four related questions in one card. Stop asking when further questions would not change
what you build.

Write the requirement back in a few plain lines. The user confirms or edits. That text is the
brief, and it goes with the work wherever the work goes.

## 2. Think, then build one answer

Brainstorm on your own, as widely as the problem deserves; that is your work, not something to
show the user. Weigh the options against the requirement and choose.

Bring back **one complete design you believe is right**: every part of the screen, every state,
desktop and phone, built properly on the product's own components with data shaped like the real
thing, good enough to ship. Not sketches, not a set of experiments, not a deliberately odd
direction. Build a second version only when the requirement itself has a real fork that the user
must see to decide, and build it to the same standard. More variants, or wilder ones, only when
they ask.

Show it as a gallery: screenshot every screen and state into one folder, stop the dev server, and
put the shots on one page the user can open, each labelled with a short id (A1, B3) so they can
name shots when they react. A live URL only when they ask for one. Say in a few lines why the
design is this way and what you are least sure of.

## 3. React and refine

People often know a screen is wrong before they can say why, and "this sucks" is a normal first
reaction. Getting from that to something you can act on is your job, not theirs. Never rebuild
from a vague reaction, and never ask "what don't you like?".

Ask your way there with question cards they can answer in a click. Show the screenshot first when
the question is about one:
- Offer your own diagnosis as choices. Look at the screen yourself first, name the two or three
  things most likely to be bothering them, and ask which: "Is it that the table has too much in
  every row, that it is unclear what to do first, or something else?" A wrong guess still helps;
  they will say "no, it's more that...".
- Point at specific places. Show the screenshot and ask about one region at a time: this header,
  this row, this button. "Does this part feel fine, or is it part of the problem?"
- Ask about what they did, not what they think: where their eye went first, what they expected to
  find there, what they would delete, what they looked for and could not find.
- Compare two things when words run out: the same part shown two ways, "closer to this or this?"
- Go from broad to narrow: is the problem what the screen shows, the order it shows it in, or how
  it is drawn? Then narrow inside the answer.

Keep it to a few questions. Stop when you can say back, in one or two plain sentences, what is
wrong and why, and the user says "yes, that".

Then work out what that says about the requirement, update the brief, and say what changed in
your understanding. Redo what that affects. Do not patch remarks one by one.

When the user says yes, the design is built for real (most of it already is) and ships the usual
way. Improvements made to the shared components on the way stay in the shared components.

Stop any dev server you started when the session ends.

---
name: sit-ui
description: 'Use when Jivesh says "sit with me on this screen", "sit ui", "let us sit on the UI of X", or before any UI work whose requirement is not yet clear. A short conversation that gets the requirement right, after which the agent thinks on its own and brings back one finished, end-to-end design it believes is right.'
argument-hint: "the screen, part or flow (for example: Reach Home, the Competitors table)"
---

Most weak UI comes from a weak understanding of what was wanted, not from weak design. So this
session spends its effort on the requirement, then trusts the agent with the design.

## 1. Understand

Read first: the current screen, its code, its data and its real states. Never ask him what you can
find out yourself.

Then talk with him until you could explain the screen to a stranger. What you need to know, in
whatever order the conversation goes:
- who uses it, and what they came to find out or do;
- what is wrong today, in his words, and what he means by them (ask until the feeling is a
  concrete thing: "hard to comprehend" because of what?);
- what must be true when it is right, and how he would tell;
- what is fixed (data that exists, behaviour that must stay) and what is free;
- how far he wants to go: a tune-up, a rework, or a rethink of what the screen is.
- **for Locus web (`apps/locus-web`), who gets it:** early test users only (behind the
  early-access gate) or all Locus users. Ask this first, as a question card, and record it.

Ask through the question tool (`AskUserQuestion`), never in a paragraph: he answers a question
card at once and skims past prose. One decision per question, your best guess as the first option,
two to four options he can pick in a click, and each question clear on its own. Up to four related
questions in one card. Stop asking when further questions would not change what you build.

Write the requirement back in a few plain lines. He confirms or edits. That text is the brief, and
it goes with the work wherever the work goes.

## 2. Think, then build one answer

Brainstorm on your own, as widely as the problem deserves; that is your work, not something to
show him. Weigh the options against the requirement and choose.

Bring back **one complete design you believe is right**: every part of the screen, every state,
desktop and phone, built properly on the product's kit with data shaped like the real thing, good
enough to ship. Not sketches, not a set of experiments, not a deliberately odd direction. Build a
second version only when the requirement itself has a real fork that he must see to decide, and
build it to the same standard. More variants, or wilder ones, only when he asks.

Show it as a gallery: screenshot every screen and state into one folder, stop the server, run
`~/.agents/bin/ui-gallery <folder> --title "<screen>"` and give him the page. He clicks any shot to
see it full size and names shots by their id (A1, B3) when he reacts. A live URL only when he asks
for one. Say in a few lines why the design is this way and what you are least sure of.

## 3. React and refine

He often knows a screen is wrong before he can say why, and "this sucks" is a normal first
reaction. Getting from that to something you can act on is your job, not his. Never rebuild from a
vague reaction, and never ask "what don't you like?".

Ask your way there with question cards (`AskUserQuestion`) he can answer in a click. Show the
screenshot first when the question is about one:
- Offer your own diagnosis as choices. Look at the screen yourself first, name the two or three
  things most likely to be bothering him, and ask which: "Is it that the table has too much in
  every row, that it is unclear what to do first, or something else?" A wrong guess still helps;
  he will say "no, it's more that...".
- Point at specific places. Show the screenshot and ask about one region at a time: this header,
  this row, this button. "Does this part feel fine, or is it part of the problem?"
- Ask about what he did, not what he thinks: where his eye went first, what he expected to find
  there, what he would delete, what he looked for and could not find.
- Compare two things when words run out: the same part shown two ways, "closer to this or this?"
- Go from broad to narrow: is the problem what the screen shows, the order it shows it in, or how
  it is drawn? Then narrow inside the answer.
Keep it to a few questions. Stop when you can say back, in one or two plain sentences, what is
wrong and why, and he says "yes, that".

Then work out what that says about the requirement, update the brief, and say what changed in
your understanding. Redo what that affects. Do not patch remarks one by one.

When he says yes, the design is built for real (most of it already is) and ships the usual way
(`ship` or `gameplan`). Improvements made to the kit on the way stay in the kit.

Dev servers run on the devbox under its memory rules and are stopped when the session ends.

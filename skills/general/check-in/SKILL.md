---
name: check-in
description: 'Use when the user says "check in", "checkin", "where are you", "talk me through it" or "what are you thinking" in the middle of a task. The agent stops, looks at the real state of its work, and tells them in plain spoken language what is done and what is still pending, what it is doing right now, what it is thinking, and where it is heading. Changes nothing.'
---

# check in

`sit` is how a task starts: a plain conversation where the user can follow the agent's thinking. This is
the same conversation in the middle of a task. They say "check in" and get a short, honest,
human account of where things are, so they can steer without reading a transcript.

## Before you speak

- **Stop starting things.** A check-in changes nothing: no new edits, launches or merges while you
  answer. Work already running keeps running.
- **Look, do not remember.** Read the real state first: the branch and PR, the checks, the page or
  output you last produced, and one or two recent items from each lane you started. A check-in
  from memory repeats what you hoped happened.

## What to say

Talk to them the way you would across a desk: first person, plain words, short paragraphs, no ids,
paths or model names unless they need one to find something. No bullet dump of everything you
touched. In this order, each a few lines (the done and pending list is the exception):

1. **What we set out to do.** One or two sentences in your own words. If your understanding of the
   goal has changed since the start, say how and why; that is the most useful thing they can hear.
2. **Done and pending, as a short list.** This is the one place a list helps. Two groups, a line
   each, described by what they would see (a page, a screen, a PR by number):
   - **Done:** each finished thing, and how you know it works. Mark anything that is done but not
     proven as "not proven".
   - **Pending:** everything still open: in progress, not started, waiting on something, or
     blocked, each with what it is waiting for. Nothing they asked for may be missing from the two
     groups; if something was dropped, say it was dropped and why.
3. **What I am doing right now.** The one thing in hand, and anything running in the background.
4. **What I am thinking.** The honest part: what surprised you, what turned out harder or easier
   than expected, what you are unsure about, a choice you made that they might have made
   differently, anything you now suspect is wrong. Do not smooth this over.
5. **Where this is going.** The next two or three steps, what "finished" will look like, and
   roughly how far away it is. If you would change direction, say so here and why.
6. **What I need from you.** Usually nothing. If there is a decision that is theirs, ask it as a
   question card (`AskUserQuestion`), your recommendation first. Do not invent a question to seem
   collaborative.

Keep it to what fits on one screen. Show a picture when one says it faster (a screenshot, the
gallery, a diagram). End with the usual ledger.

## After

Carry on from where you were, unless their reply changes the direction. If it does, say back what
changed in your understanding before you act on it.

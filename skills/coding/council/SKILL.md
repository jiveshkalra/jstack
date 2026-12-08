---
name: council
description: 'Use when Jivesh says "council" or "council <number>": two blind reviewers score the work and every finding is fixed, up to 3 rounds.'
---

# council

A quick, cheap second opinion that the agent can iterate against on its own. Adapted from the
`council` skill in github.com/t3dotgg/tstack.

`council <N>`: run rounds until **both** reviewers score the work **N or higher** with no open
blocker, or the round cap is reached. Bare `council` = `council 8`. Scores may use halves (8.5).

## Panel: cheap by default

- **Sonnet**: Claude `claude-sonnet-5-5`, effort high.
- **Terra**: Codex, the latest Terra from `orchestrator_capabilities`, effort medium.

These two are the council. They are cheap and good enough for a quick judgement. No other model
joins a normal round. If one is unavailable, say so and stop; never substitute a bigger model.

**A final round on Opus or Sol runs only when he asked for it** in his own words ("council with a
sol final", "finish on opus", "final round on opus and sol"). Even then:
- the rounds before it are still Sonnet and Terra;
- it runs only once Sonnet or Terra, or both, scored 8.5 or higher in the latest round; if neither
  got there by the cap, there is no final round, and you say so;
- it is one round, with the model or models he named (`claude-opus-5-5`, delegate role `design`,
  because the launch guard only lets Opus through on that role; Sol is the latest from
  `orchestrator_capabilities`), briefed blind like any other reviewer;
- its findings become actions like any other round's. It never triggers further rounds on its own.

## Rounds: capped, and no more without him

- Stop as soon as the work passes.
- At most **3 rounds** (the optional final round is not counted). Most work should pass or stall
  by round 2; do not run a third unless round 2 moved the scores.
- A fourth round, or any round after the cap, needs his yes. Ask with the scores per round, what
  is still open, and what you would change next.
- **A blocker that rests on a constraint is a decision, not a round.** If a top finding can only be
  fixed by changing something you were told or assumed (a host, a tool, a scope he set), stop after
  that round and take it to Jivesh as a question card with the reviewers' evidence. Never run the
  next round around it: it will come back and the scores will not move.

## Between rounds: rethink, then fix

Before patching, take the round's top two findings and write 2–3 genuinely different approaches
for each (including "cut it"), with what each costs and removes. Pick one, say why, then fix. A round
whose fix is only added text or extra mechanisms usually scores the same; the best fixes often
delete parts.

## Every finding becomes an action

A round is not finished when the scores arrive. For each finding, decide and write down one of:
- **fix**: what you will change (group findings on the same surface into one redesign of that
  surface; do not patch them one by one);
- **decline**: why it is wrong or out of scope, with evidence.

Keep the list (id, severity, action, state). Do the fixes, run the relevant checks, and mark each
action done with its proof. **The next round does not start until every action is done or
declined.** The list goes in the report, so he can see what each round actually changed.

## Blind reviewers

Reviewers know the goal and what the work is, and nothing else. They never see the target number,
the round, the cap, earlier scores or findings, the other reviewer's output, or that anyone is
iterating on their feedback. Each round is a fresh first look at the work as it stands. A decision
that must be respected ("webhooks are intentionally at-least-once") is stated as a plain design
fact in the brief. Keep N and the round out of the task title too.

## Keeping it cheap

- Give reviewers the smallest thing that shows the work: the diff command, the named files, the
  endpoint to call. Never "review the repo".
- Each round is one `delegate_task` per reviewer (`role: "review"`, `mode: "async"`, a fresh
  `clientRequestId`), both started together, read-only, no subagents.
- Ask for at most 7 findings, most important first, in the short reply format below.
- Fix what is already known (failing checks, open PR comments) before round 1; do not spend a
  round learning what you already knew.
- A reviewer that returns no score does not count as a round: fix the setup and relaunch that one.

## What reviewers judge

As if shipping to strangers: 10 means a careful expert would change nothing; 5 means it works but
has real flaws. "Matches the rest of the codebase" is never praise.

- **Backend, data, workers:** correctness, authorization scope (CASL, tenants), data shape and
  validation at boundaries, failure and retry behaviour, concurrency, performance, and whether
  every affected surface is hit.
- **Anything else** (a plan, a doc, a prompt): does it meet its goal, is it correct, what breaks at
  the edges, is it as simple as it can be.
- **Screens:** use `ui-council`.

## Reviewer brief (blind)

```
Review only. Do not edit, commit, push or start subagents.
Goal: make this <service / flow / plan> genuinely excellent for real users.
What it is: <what it does, who uses it>
What the owner asked for, in his words: <his words, not your fix list>
Look at: <diff command, paths, or how to call it>
Fixed design facts: <...>   Out of scope: <...>
First, before looking at the work, restate the problem in at most 4 lines: who it is for, what
they need done, what is hard about it, and what done looks like. Then judge the work against it.
Be a neutral, demanding expert. Say what is wrong or weak, with evidence (file:line).
Reply, at most 7 findings, most important first:
RESTATEMENT: <your 4 lines>
SCORE: x/10 (halves allowed)
F1 [blocker|should|nit] <where>: <what is wrong> (evidence). Fix: <suggestion>
```

Reviewers restate first so they judge the work against the job, not against taste or a fix list.
If a restatement misses the point he made, its score is not trusted: fix the brief and rerun that
reviewer; it does not count as a round.

A blocker breaks the intended use. A `should` is a real flaw a user or operator will hit. A nit is
the rest.

## Report

One line per round: Sonnet and Terra scores, then the action list with its states; then the outcome
against N and whether a final round ran. If the work ends in a PR, add this to the PR description:

```markdown
## Council review

Rounds: 2 (target 8)

| Reviewer | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Sonnet | 7/10 | 8.5/10 |
| GPT Terra | 7.5/10 | 8/10 |

Actions: 6 fixed, 1 declined (F4: out of scope, the endpoint is internal-only).
```

---
name: ci-step-audit
description: 'Use when Jivesh says "ci step audit", "where is CI time going", or asks to speed up CI/CD, a workflow, a job or a step. Goes step by step through real runs: is this step needed for this change? If not, remove or skip it safely; if yes, where do its seconds go and how is it made faster. Measures before and after; ships one small PR per finding.'
argument-hint: "a run URL, a workflow, a job/step name, or nothing for the whole CI/CD path"
---

Jivesh's method, from the 2026-11-19 CI/CD night: open every step of a real run and ask two questions.

1. **Is this step needed for this change?**
2. **If it is, where do its seconds go, and how can it be faster?**

Never optimise a step before answering the first question.

## 1. Collect real data, not one run

- Use the last 20–40 runs of the workflow on main, plus PR runs that touch the area. A single run is anecdote.
- For each run, record per job:
  - queue time (created → started);
  - run time;
  - each step's seconds;
  - conclusion and attempt number.
- Record runner pickup and the gaps between workflows: `workflow_run` hops, readiness polls, concurrency waits.
- For CD, measure merge → CI end → build end → readiness → release jobs → production verified. Use `tooling/ci/cd/cd-timeline.py` when it exists, else `~/.cache/ci-times.py`.
- Report p50 and p95 per step and per stage. Sort by total seconds × frequency, not by the single worst run.

## 2. For every step, in that order, answer "needed?"

A step is **not needed for this change** when any of these holds:
- **Its inputs did not change.** It ran for lint, typecheck, tests, a bundle or a build of packages the diff cannot reach. Common causes are a lockfile or root-file change treated as "everything", or a too-wide trigger.
- **The same work already ran on identical inputs.** Examples: the PR's tests on the same tree, a cached Turbo task, an artifact already built.
- **It duplicates another step,** such as a second install, a second checkout, or packages built twice.
- **It is leftover scaffolding:** a pilot, a shadow job, a check for something retired.

Fix by narrowing the trigger or gate, reusing the result, or deleting the step. **Without breaking things:**
- Prove the gate is still correct. List what really depends on the step's inputs, using the dependency graph (`release-plan.mjs` lockfile importer analysis, Turbo graph). Never skip a step something can still break.
- Keep security gates as they are: cache trust, OIDC, supply-chain checks. If one blocks a speedup, say so and propose a safe alternative; do not weaken it.

## 3. For needed steps, find where the seconds go

Open the step's log with timestamps and find gaps of 5 s or more. Typical causes, and their usual fixes:

| Seen in the log | Usual fix |
|---|---|
| Download or restore from GitHub or the network | Bake into the runner image, or serve from the CI host (10.77.0.1) |
| Install relinking thousands of packages | Incremental install from the image's baked workspace; image auto-refresh |
| `Remote caching disabled` / `cache miss` on unchanged inputs | Route through `run-check.mjs`; fix the cache key (no whole-file hashes) |
| Serial work on an 8-vCPU runner | Bounded concurrency. Check CPU first: flakes start when CPU-bound (#2841 → #2845) |
| Docker start, image pulls, containers | Native binaries baked into the image; Docker only as fallback |
| Fixed sleeps, long poll intervals, per-shard setup | Event-driven waits, short polls, template DB clones |
| Lazy fetches (blob:none clones), file-by-file network reads | Host git mirror with full objects |
| One long job | Shard across runners, balanced by measured per-package time; check pool capacity |

## 4. Ship it small

- One finding = one PR into main, ready within 15–20 minutes.
- In the PR body: before and after seconds from that PR's own CI runs (at least 2), the blast radius, and the rollback.
- Prefer configuration (repo variables, pool sizes, triggers) over new code. Prefer deleting code over adding layers.
- Land through `/ship` § 5 and `/pr-babysit`, then read the next main run back. A green PR is not proof; the next real run is.
- Host changes (pools, images, services) go on `locus-cloud`, with a one-command rollback written down. Respect the 20 GiB free-disk floor, the 32 GiB swapfile and the no-cron-under-6-h rule.

## 5. Report

- Per step: needed or not and why, the seconds before and after (p50 and p95), and the PR.
- Then the end-to-end CI and CD p50 and p95 against the targets: CI under 5 minutes, CD under 10 minutes at p95.
- Use the CLAUDE.md report format (Done / Where I disagreed with you / Blocked on me / Found, then a ledger).

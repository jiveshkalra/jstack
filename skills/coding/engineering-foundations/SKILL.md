---
name: engineering-foundations
description: "Standard shape of a feature in the Locus monorepo: where code lives, the path from DB schema to router, worker and page, speed budgets, and the surfaces a change must hit. Use when planning or building a backend feature, router, table, worker, cron or slow page."
---

# Engineering foundations

The default shape of a feature here, so the first design is the right one and review has less to
fix. These are defaults, not a spec: the repo's own docs win when they disagree. Point to them;
do not copy them.

Read first: `AGENTS.md` (invariants, "Hit every affected surface"), `CONTEXT-MAP.md` (which
`CONTEXT.md` owns your change), `docs/agents/WORKFLOW.md` §3 (placement), `docs/agents/CI-CD.md`
(release and proof). For calls to an external API see the "External API or platform work" section below.

## Where things live

- **Apps orchestrate, packages hold behavior, services run background work.** `apps/*` are web
  and mobile clients; `services/*` are Cloud Run workers; `packages/*` are never deployed
  (`AGENTS.md` § Repository boundaries). Never import an app from a package or service, nor one
  deployable from another.
- **Tiers.** `core/*` is pure (no DB, React, Next, SDKs, network, env). `server/*` is server
  support, never product routers. `worker/*` never imports React or app code. `web/*` never
  imports DB, server or worker code. `CONTEXT-MAP.md` § Shared packages.
- **Placement, in order** (`WORKFLOW.md` §3): external API call, background work, queue or cron →
  the product's worker. UI, routers, server actions → the app (the app only enqueues). Behavior
  two surfaces need → a package at the right tier. Product-neutral GBP behavior → a shared package
  (`@locus/core-gbp`, `@locus/worker-gbp*`), never a copy. Pure no-I/O function → `packages/core/*`.
- **Locus and Reach share foundations, not copies.** Before writing GBP behavior in one product,
  read the other's implementation (`apps/reach-web/AGENTS.md`). A Keywords table change usually
  applies to the Keywords app and Reach too.
- **Record the answer.** A placement call the code cannot settle is asked once in chat and written
  to the surface `CONTEXT.md`. A new route, table, boundary or renamed concept updates that file in
  the same PR.

## The path of a feature, end to end

1. **Data.** Edit the Drizzle schema in `packages/db/src/schema/**`, then
   `locus db generate <slug> --product <p>` and `locus db migrate` against the feature's sandbox
   branch. Never hand-write or edit the SQL; never `db:push`; the SQL and snapshot go in one
   `chore(db):` commit; one migration lane per product (`packages/db/AGENTS.md`). A typed column
   when the value needs constraints, an index, a join or a public contract; metadata only for
   small unstructured settings. Production migrates only inside `release.yml`.
2. **Queries.** Every query takes the auth context and is org-scoped. A shared query change is a
   public-contract change: find every consumer first (`packages/db/AGENTS.md`).
3. **Router.** The tRPC router lives in the app, never in `server/*`. Pick the narrowest
   procedure: in Reach, `publicProcedure` < `protectedProcedure` < `sessionProcedure` (humans
   only, refuses MCP tokens) < `businessProcedure` (resolves business and scope)
   (`apps/reach-web/lib/trpc/init.ts`). A mutation declares `pushesAfterWrite(...)` so open
   dashboards re-read. Never render `error.message` to a user; use `reachErrorMessage`.
4. **Authorization.** CASL scope on every router, query, cache and worker path
   (`AGENTS.md` invariant 1; helpers in `packages/db/src/auth/checks.ts`; Reach location access via
   `requireLocationGrant`). A cache key includes the org. A convenience path that can cross tenants
   is never acceptable. Worker routes that take an org verify it matches the claim.
5. **Background work.** The app enqueues; a worker handler in the matching `services/*-workers`
   does the work behind a Cloud Task queue. Handlers take ids, not payloads, and are idempotent.
   Wrap in `withObservedJob` so the admin Runs page shows org and reason
   (`credential-health.md`). Cloud Tasks retries every non-2xx: a terminal failure answers 200
   `{ outcome: "terminal" }`, only a transient one answers 5xx.
6. **Freshness comes from events, not crons.** No cron or Scheduler entry under 6 hours. Use
   provider postbacks, signed worker nudges, or a one-shot delayed Cloud Task raised by the first
   event that gives it work. A self-re-queuing chain per tenant is a cron. Test: with zero
   traffic, does anything wake the service? Only one ≥6h reconciliation backstop may. A real
   recurring job needs both a Scheduler job and a DB cron row: use `prod-cron-job`.
7. **Revocable credentials.** Any job on a Google, Ads, GSC or other OAuth token follows
   `.agents/resources/credential-health.md`: a health row per connection, `CredentialError` +
   `classifyCredentialFailure`, dead token terminal, every fan-out filters to healthy
   connections, reconnect resets state, the customer is told once.
8. **Env.** Read `.agents/resources/env-system.md` first; update the manifest and run
   `pnpm check:env`. Never `vercel deploy` by hand; `release.yml` is the only path to production.
9. **Land.** Draft row PRs under `feat/<slug>`, integration PR to `main`, release train, then read
   production back. Proof is five separate claims: source, CI, release, provider, runtime
   (`CI-CD.md` § Activation and runtime proof). A green build is not deployment proof.

## Frontend shape

- **Server components first.** Put `"use client"` on the smallest leaf that needs state or
  events. Keep Clerk, maps, moment and analytics off public first load (`perf(reach-web)` commits
  `d0fcfdb24`, `9a2d34e6f`).
- **No waterfalls.** The page awaits only what it cannot render without (Reach home waits on
  `scope.get`), then starts every other read in parallel as a stream promise that never rejects
  (`apps/reach-web/lib/home/start-home-streams.ts`, `CONTEXT.md` § Home). No fetch inside a child
  that could run in the parent; no sequential awaits on independent reads.
- **One `Suspense` per block, with a skeleton of its final layout.** A slow read holds back only
  its own section. One loading shape per dashboard route
  (`components/dashboard/skeletons/`), the same shape on hard load and client navigation, so a
  location switch never flashes the wrong skeleton. A wait on a backend job is never a shimmer: it
  names the step (`arrival/section-wait.tsx`).
- **Optimistic where the outcome is near-certain** (toggles, reorders, dismissals): update at
  once, reconcile on the response, roll back with one calm message. Never optimistic for GBP,
  Ads, billing or messaging writes, whose outcome the provider decides.
- **Ship each page only what it renders.** Reach pages receive message namespaces per route
  (`apps/reach-web/i18n/public-client-messages.ts`); `pnpm i18n:client-messages --sizes` prints
  bytes per route. A client component reading a namespace its providers do not ship renders the
  key path after client navigation.
- **Reach i18n.** Every user-visible Reach string is a catalog key from `@locus/core-reach-i18n`;
  add keys with `node tooling/scripts/i18n-add-keys.mjs`, run `pnpm i18n:sync` before pushing new
  strings (paid, pre-approved), read `docs/agents/i18n.md` first.
- **States and components.** Loading, empty, error, partial, narrow, reduced motion. Reuse the
  app's primitives (`docs/agents/ui-components.md`); UI craft rules are in `AGENTS.md` § UI work.

## Speed budgets

State the budget in the Shape section, build a walking skeleton, measure it before the first
review, and fail a slice that is over. **The numbers below are proposed defaults, not repo
standards:** the repo measures LCP ad hoc, and no budget is enforced in CI. Tighten them with real
numbers; a measured number goes through `benchmark-checklist` before anyone acts on it.

What the repo measures today: Lighthouse mobile, median of 3, quoted in code comments (sign-in
LCP 6.0 s, `/sign-up` 9.1 s, 398 KB compressed message catalog, 2026-10-11:
`apps/reach-web/next.config.ts`, `i18n/public-client-messages.ts`; PRs "Reach perf P1/P2",
#1603, #1610). Server-side timers exist behind flags: `TRPC_PERF_LOG=1` with `TRPC_SLOW_MS`
(`apps/reach-web/lib/trpc/init.ts`), and `DASHBOARD_PERF_LOG=1` with `measureServerStep`
(`apps/locus-web/lib/perf/server-timing.ts`, default 100 ms threshold).

| Page type | Proposed target (mobile, warm server) | Also |
| --- | --- | --- |
| Public / marketing / guide / tool | LCP ≤ 2.5 s, CLS ≤ 0.1, no auth or map SDK in first load | Header logo or hero image is the LCP element; prioritize it |
| Auth screens (sign-in, sign-up) | LCP ≤ 3 s (measured baseline 6.0 s) | One HTTP redirect, not a client redirect |
| Dashboard page, hard load | Shell + first skeleton ≤ 1 s; first real block ≤ 2 s; LCP ≤ 2.5 s | Slow block never holds back fast ones |
| Dashboard, client navigation | Skeleton on screen ≤ 100 ms; content ≤ 1 s | No skeleton flash on cached revisit |
| Interaction (click, toggle, save) | Visible response ≤ 100 ms; optimistic or progress mark | Mutation round trip p95 ≤ 500 ms |
| Read query / tRPC procedure | p95 ≤ 300 ms; log anything over `TRPC_SLOW_MS` | ≤ 5 DB queries per procedure; no N+1; paginate lists |
| Page total | ≤ 15 DB queries and ≤ 8 tRPC calls per hard load, issued in parallel | Count them in the walking skeleton |
| Anything over ~2 s of work, or any external API call | Not in the request: enqueue, return, show progress | Worker streams or settles; UI polls or listens for the push |

Cost budgets sit beside speed: no Cloud Run `min-instances`, no work that wakes the service at
zero traffic, no heavy native module in a server bundle that ships to Vercel.

## Hit every affected surface (checklist)

Answer each: done, or "n/a: reason". Silence is a defect (`AGENTS.md`).

- [ ] Route or page, and every navigation entry (sidebar, mobile nav, command palette, links)
- [ ] tRPC router and API contract (`@locus/reach-api-contracts`, MCP tools if the feature is exposed)
- [ ] DB schema, generated migration, sandbox branch dropped when done
- [ ] CASL / org scope on every new query, cache key and worker route
- [ ] Enqueue code, worker handler, queue config, Scheduler entry, DB cron row
- [ ] Reverse transitions: enable/disable, schedule/unschedule, connect/disconnect, delete/archive
- [ ] Credential health gate on every new fan-out (`credential-health.md`)
- [ ] Env manifest and `pnpm check:env`
- [ ] Sibling product when behavior is product-neutral (Locus ↔ Reach ↔ Keywords)
- [ ] Web, mobile and admin clients; admin visibility (Runs page) for new jobs
- [ ] i18n catalogs (Reach) and `pnpm i18n:sync`
- [ ] Surface `CONTEXT.md`
- [ ] `tooling/scripts/release-plan.mjs` when a deployable's build or migration chain changes
- [ ] Speed budget measured and recorded; empty, loading, error, partial states exist

## How to apply

At Shape, write one line each, in this order, and hand them back with the plan:

1. **Placement:** which app, service and package tier own each piece, and why.
2. **Data and auth:** tables touched, migration lane, and the CASL scope for each new read/write.
3. **Background and freshness:** what runs outside the request, what event triggers it, what the
   only ≥6h backstop is, and how it behaves at zero traffic.
4. **Credentials:** which connections are revocable and where health lives.
5. **Page shape:** what the page awaits, what streams, the skeleton for each block.
6. **Budget:** the numbers from the table, adjusted, and how slice 1 measures them.
7. **Surfaces:** the checklist above with every line answered.

## External API or platform work (Google Ads, GBP, GSC, GA4, Meta/WhatsApp, OAuth, billing, messaging, DataForSEO)

Every incident here came from a question nobody asked before building: a dead token fanning out to ~2,000 failing syncs, Ads and GBP sharing one credential row, a retry on a mutate that had already reached Google. No external-API slice is cut until each area below has an answer or "n/a: reason". For every platform fact (limits, access tier, policy, version), read the live docs at Shape and record the URL and date; never answer from memory or an old repo note.

Hard gates (ask Jivesh; nothing here is standing-approved):
- Real writes to GBP, Ads, messaging, calling or billing, OAuth or credential handovers, and spend above the cap need approval for that exact write.
- Ads accounts DAU and DLPL are never edited. A live write test runs on DAU (9729917786) only, after approval of that exact write. DLPL (6375539735, a paying client) is read-only sync testing.
- Ads and GBP never share a credential row; give any provider that shares a Google sign-in its own connection table and health state. Never key Ads eligibility on `connected_google_accounts.sync_status`.
- GBP writes keep hybrid-only paths, dry runs and human approval. Every cron fan-out filters to healthy connections (`.agents/resources/credential-health.md`).
- Never purge a shared or production queue, run `voip-db:seed` on production, or deploy by hand.

Areas to answer (repo anchors: `credential-health.md`, `services/locus-workers/CONTEXT.md` Google Ads section, `docs/agents/CI-CD.md`):
1. Credential health: one row per connection, dead token terminal, fan-outs skip it, reconnect resets, customer told once.
2. Scopes and consent: minimal, asked at the moment of need; a decline; scope upgrade as a re-consent flow; collisions across products.
3. Account topology: manager vs child, platform account to org to location through CASL, no cross-tenant path.
4. Access tier and approval: app review, business verification, production approval, a test account.
5. API version pinned in one place, sunset date, upgrade owner.
6. Rate limits and quotas at 10x tenants; backoff honors the server's retry delay; Scheduler spreads fan-out (no crons under 6h).
7. Policy and compliance: published policies, what we may not store or combine, retention duties; quote the clause with URL and date.
8. Idempotency: key if available, else replay-safe with a readback; an ambiguous write is `unknown_outcome`.
9. Retries: retryable codes, max attempts, jitter, timeout; writes are single-attempt unless provably not sent.
10. Partial failure: what the user sees when 3 of 10 fail; roll forward or back. Write the rule in the surface `CONTEXT.md`.
11. Validate before write: dry run for the first write per account; keep human approval where the repo requires it.
12. Webhooks or push: signature, replay protection, ordering, dedupe key, fast ack then enqueue; if polling, state cadence and the freshness promised in the UI.
13. Sync correctness: cursor and pagination (never invent `pageSize`), tombstones, time zones and currency, restated data.
14. Sandbox vs production: which environment proves each slice; test accounts allow-listed; spend cap named.
15. Audit log: who, org, location, before/after, request ids, operation state; visible on the Admin Runs page.
16. UI state per failure: not connected, partial consent, syncing, stale, token expired, quota-limited, policy-rejected, partial success, unknown outcome, disabled account, empty account. Each has copy, an action and a rendered screenshot; derive them at Shape.
17. Cost per call and at 10x tenants; free-tool spend ledgers fail closed.
18. Proof plan: live proof on a test account (screenshot, request id, DB readback) before merge; provider proof and runtime proof kept separate. Never call an integration done on CI alone.

Failures first (areas 1, 4, 7, 8, 10, 16): write the failure list before the handler, have a red-team pass attack those areas, and re-check each filled area against the diff at review. If live docs contradict a repo note, trust the docs, record URL and date, and flag the note as stale. Reuse the Ads shape for a new provider: one client, one failure adapter classifying into terminal / retry / defer / unknown-outcome, one health pair on its own connection table.

## When this conflicts

The repo's `AGENTS.md`, `CONTEXT.md` files and ratified shapes win over any default here. A
product's own best shipped surface wins over a generic frontend pattern. Real GBP, Ads, messaging,
calling or billing writes, destructive migrations and spend above the cap still stop for Jivesh.
Do not add tests by default; follow the testing rules in `AGENTS.md`.

Sources: `AGENTS.md`, `CONTEXT-MAP.md`, `docs/agents/WORKFLOW.md`, `docs/agents/CI-CD.md`,
`packages/db/AGENTS.md`, `.agents/resources/credential-health.md`, `apps/reach-web/CONTEXT.md`,
`apps/reach-web/AGENTS.md`, `services/*/CONTEXT.md`, agent memory `infra-laws`,
lifecycle audit 2026-10-12 (§2 perf budget, §4 "Perf as a requirement").

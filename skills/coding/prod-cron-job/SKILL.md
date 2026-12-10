---
name: prod-cron-job
description: 'Use when adding, enabling or checking a production cron job: it must exist in both Cloud Scheduler and the DB cron table.'
---

# Adding a cron job on prod (Scheduler + DB row)

A cron job is only real when the Cloud Scheduler job **and** the DB row both exist and agree.
A row with no Scheduler job never fires. A Scheduler job with no row is invisible to the admin
UI and to `lastRunAt`. Check both, always.

## 1. Which of the three systems you are in

**(a) Global jobs — `LOCUS_GLOBAL_CRON_CATALOG`** (`services/locus-workers/src/services/locus-global-cron.service.ts:22`).
One run for the whole Locus DB, no org fan-out. One Scheduler job + one `locus_global_cron_jobs`
row per entry. Current entries: `observability-freshness-eval`, `keywords-rank-return-sync`,
`keywords-gsc-return-sync`, `keywords-volume-return-sync`, `keywords-volume-sync`.
**This is the system to use for any new repo-managed recurring job.**

**(b) Per-org / per-location fan-out — `JOB_CONFIGS`** (`services/locus-workers/src/routes/cron.routes.ts:82`). Scheduler hits `/cron-job` with `{job_type, org_id}`; the route fans out one
Cloud Task per org/account/location. State lives in `organization_cron_jobs`, one row per
(org, jobType), created through the admin `cronJobs` tRPC router. Use only when the work is
genuinely per-org.

**(c) Keywords-worker `/cron/*` routes** (`services/locus-keywords-workers/src/routes/cron.routes.ts`).
No repo-managed catalog: `dispatch-weekly-rank`, `sweep-weekly-rank`, `dispatch-gsc-current`,
`dispatch-gsc-history`, `sweep-source-reliability`, `check-provider-spend`,
`release-healthy-gsc-history`, `group-rival-brands`, `upsert-brand-rollups`,
`sync-search-volumes`. Their Scheduler jobs are created by hand in GCP and have no DB row.
See §5 — prefer wrapping them in (a) instead of adding another hand-made job.

## 2. Adding a global job (system a)

1. **Catalog entry** in `LOCUS_GLOBAL_CRON_CATALOG` (`locus-global-cron.service.ts:22`):
   `{ jobType, displayName, schedule, timezone, endpoint }`. `jobType` is the identity — it is the
   unique key on the DB row and part of the Scheduler job name. Never rename it after prod enable.
2. **Dispatcher entry** in `KEYWORDS_GLOBAL_CRON_JOBS` (`cron.routes.ts:433`) — or the equivalent
   short-circuit above the per-org fan-out — with the `run: () => …` that actually does the work,
   plus `description`, `timezone`, `scheduleCategory`. `/cron-job` matches on `job_type` and
   writes `lastRunAt` / `lastRunStats` back to `locus_global_cron_jobs` (`cron.routes.ts:682-702`).
3. **Admin visibility comes from the catalog.** The admin app (`apps/locus-admin-web`, via
   `lib/worker.ts`) reads the worker's `GET /internal/cron/admin/catalog` and `/status`
   (`services/locus-workers/src/routes/cron-admin.routes.ts`). A catalog entry is all it needs; there is
   no separate list to edit.
4. **Deploy locus-workers to prod.** Nothing below works before the new `job_type` is deployed. Read it
   back with `~/.agents/bin/is-live <sha>`, not a release run's head sha.
5. **The DB row appears on its own.** `ensureLocusGlobalCronCatalog` (`locus-global-cron.service.ts`)
   inserts every catalog entry with `onConflictDoNothing` on `job_type`, at the start of every catalog
   call (list, apply, disable, run, delete), not at boot. Opening the cron page in locus-admin-web is
   enough. **The row is inserted `is_enabled = false` with `cloud_job_name = NULL`.** A deploy alone
   schedules nothing.
6. **Enable it (human-approved, prod).** Either:
   - the cron page in locus-admin-web (super-admin), which calls the route below; or
   - the worker route directly:
     `POST <locus-workers URL>/internal/cron/admin/types/<jobType>/apply`
     with header `X-Cron-Api-Key` (secret `locus-intelligence-cloud-workers-cron-api-key`, held in memory,
     never printed) and body `{"enable": true}`. Schedule and timezone default to the catalog entry;
     pass `schedule`/`timezone` only to override. The worker URL is the host of any existing
     `locus-cron-*` Scheduler job's `httpTarget.uri` (region asia-south1, project geoclarity).
     `tooling/scripts/keywords-night-window.mjs` (`applyChange`) is a worked example.

   `applyLocusGlobalCronJob` (`locus-global-cron.service.ts:100`) creates or updates the Scheduler
   job, resumes it, then sets `schedule`, `timezone`, `cloud_job_name`, `is_enabled = true` on the
   row. Both halves in one call — that is why this path is the one to use.
7. **What lands in Cloud Scheduler** (`services/locus-workers/src/lib/scheduler-client.ts`):
   - job name `locus-cron-<jobType>` under `projects/$GCP_PROJECT_ID/locations/$GCP_LOCATION` (`:150`, `:139`)
   - target `POST $CLOUD_RUN_WORKER_URL/cron-job`, body `{"job_type":"<jobType>"}` (`:206`, `:212`)
   - headers `X-Cron-Api-Key: $CRON_API_KEY`, plus an OIDC token for `$GCP_CLIENT_EMAIL` when set (`:186`, `:197`)

## 3. Prod URLs and secrets — names only, never values

- `CLOUD_RUN_WORKER_URL` — locus-workers base URL; Scheduler targets and admin calls use it.
- `GCP_PROJECT_ID`, `GCP_LOCATION` — Scheduler job parent. `GCP_CLIENT_EMAIL` — OIDC identity.
- `CRON_API_KEY` — header `X-Cron-Api-Key` accepted by both workers.
- `INTERNAL_SIGNING_SECRET` — HMAC for `X-Internal-Auth` into locus-workers.
- `LOCUS_KEYWORDS_WORKER_URL` + `LOCUS_KEYWORDS_INTERNAL_SIGNING_SECRET` — locus-workers → Keywords
  worker. The Keywords worker verifies with its own `INTERNAL_SIGNING_SECRET`; the two must match.

Never print, paste, or commit a value. Read names from `tooling/env/manifests.ts`.

## 4. Verify — both halves, every time

```sql
-- read-only, Locus DB
SELECT job_type, display_name, schedule, timezone, is_enabled, cloud_job_name, last_run_at
FROM locus_global_cron_jobs ORDER BY job_type;
```

```bash
# region and project come from GCP_LOCATION / GCP_PROJECT_ID for the prod deployment
gcloud scheduler jobs describe locus-cron-<jobType> \
  --location "$GCP_LOCATION" --project "$GCP_PROJECT_ID" \
  --format='yaml(name,schedule,timeZone,state,httpTarget.uri,httpTarget.body)'
gcloud scheduler jobs list --location "$GCP_LOCATION" --project "$GCP_PROJECT_ID" \
  --filter='name~locus-cron-' --format='table(name,schedule,timeZone,state)'
```

Compare the two outputs in one pass:
- row present, `is_enabled = true`, `cloud_job_name` non-null, and a Scheduler job with the same
  name in state `ENABLED` → correct.
- row `is_enabled = true` but no Scheduler job, or `cloud_job_name` NULL → **bug**: nothing fires.
- Scheduler job exists but no row (or `is_enabled = false`) → **bug**: it fires, but the admin UI
  and `last_run_at` lie. Re-run the apply call from §2.6, which fixes both.
- `schedule` / `timezone` differing between row and Scheduler → **bug**, same fix.

After a first real fire, `last_run_at` and `last_run_stats` must be populated. If they are not,
the Scheduler job is hitting the wrong URL or auth is failing — read the locus-workers logs for
`[cron-job]`.

## 5. Guardrails

- **Never schedule more often than every 6 hours without Jivesh's approval** (repo CLAUDE.md).
- **Enabling in prod is a human-approved step.** An agent writes the catalog entry and deploys; a
  human runs the apply. Do not call `apply`, `run`, or `delete` against prod on your own judgment.
- Scheduler and DB must agree. Treat a mismatch as a defect, not as something to work around.
- `delete` removes the Scheduler job and nulls `cloud_job_name`; `disable` only pauses. Prefer
  `disable` when you may want it back.
- Do not hand-edit `locus_global_cron_jobs` in prod. `applyLocusGlobalCronJob` is the only path
  that keeps both halves consistent.

## 6. Adding a keywords-worker `/cron/*` job (system c)

There is no repo-managed catalog and no DB row for these. Two options:

**Preferred** — wrap it: add a thin locus-workers route that forwards one HMAC call through
`createKeywordsPlatformClient` (`services/locus-workers/src/services/keywords-platform/client.ts`),
then register it as a global job per §2. `keywords-volume-sync` →
`/keywords-platform/volume/sync` → `POST /cron/sync-search-volumes` is the worked example.

**Only if a direct job is required**, create it by hand and record it, because nothing in the repo
will:

```bash
gcloud scheduler jobs create http locus-keywords-cron-<route> \
  --location "$GCP_LOCATION" --project "$GCP_PROJECT_ID" \
  --schedule '<cron>' --time-zone 'UTC' \
  --uri "$LOCUS_KEYWORDS_WORKER_URL/cron/<route>" \
  --http-method POST --headers "Content-Type=application/json,X-Cron-Api-Key=$CRON_API_KEY" \
  --message-body '{}'
```

The Keywords worker's `/cron/*` router requires `X-Internal-Auth` or `X-Cron-Api-Key`
(`packages/worker/core/src/auth.ts:140`, `:170-218`). A job created this way has no DB row, no admin toggle,
and no `last_run_at` — say so wherever you record it.

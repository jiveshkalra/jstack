#!/usr/bin/env node
/*
 * setup-sandbox: make the walk's test user land on real pages in a SANDBOX database. Idempotent; run it
 * before the first walk in a worktree (and again after a fresh sandbox). Needs the dev server running,
 * because the test user must sign in once so its user row exists.
 *
 *   node setup-sandbox.mjs --product reach|locus|visibility --repo <worktree> --base http://localhost:<port> [--email ..]
 *
 * Refuses to run unless the sandbox marker is "true" AND the database URL is not a production endpoint
 * (tooling/env/production-database-endpoints.json): the same two guards as packages/db/scripts/reach-demo-seed.ts.
 * Every credential row it writes is fake and can reach nothing. It never touches Clerk.
 * Each REPAIR below covers a defect in the repo and can be deleted once that defect is fixed.
 */
import { parseArgs } from "node:util";
import { spawnSync } from "node:child_process";
import { createRequire } from "node:module";
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const { values: a } = parseArgs({
  options: {
    product: { type: "string" }, repo: { type: "string", default: process.cwd() }, base: { type: "string" },
    email: { type: "string" }, role: { type: "string" }, inner: { type: "boolean", default: false },
  },
});
const products = JSON.parse(readFileSync(join(here, "products.json"), "utf8"));
const cfg = products[a.product ?? ""];
const die = (m) => { console.error(`setup-sandbox: ${m}`); process.exit(2); };
if (!cfg) die(`--product must be one of: ${Object.keys(products).join(", ")}`);
const repo = resolve(a.repo);
const email = a.email ?? cfg.email;
const APP = { reach: "reach-web", locus: "locus-web", visibility: "locus-visibility" }[a.product];
const MARKER = { reach: "REACH_FEATURE_SANDBOX", locus: "LOCUS_FEATURE_SANDBOX", visibility: "LOCUS_KEYWORDS_FEATURE_SANDBOX" }[a.product];
const log = (s) => console.log(`setup ${a.product}: ${s}`);

// ------------------------------------------------------------- outer: re-run inside the product's env
if (!a.inner) {
  if (!a.base) die("--base <url> is required (the test user signs in once through the running app)");
  const r = spawnSync("pnpm", ["exec", "tsx", "tooling/scripts/with-product-env.ts", APP, "--", "node", fileURLToPath(import.meta.url), ...process.argv.slice(2), "--inner"], { cwd: repo, stdio: "inherit", env: { ...process.env, NODE_OPTIONS: `${process.env.NODE_OPTIONS ?? ""} --dns-result-order=ipv4first --network-family-autoselection-attempt-timeout=2000`.trim() } });
  process.exit(r.status ?? 1);
}

// ------------------------------------------------------------- inner: guards first, before any query
const url = process.env.DATABASE_URL ?? "";
if (!url) die("no DATABASE_URL in the product environment");
if (process.env[MARKER] !== "true") die(`${MARKER} is not "true": this is not a sandbox database. Attach one with: locus feature db add <slug> --product ${a.product === "visibility" ? "keywords" : a.product} --env-sync`);
const prod = JSON.parse(readFileSync(join(repo, "tooling/env/production-database-endpoints.json"), "utf8"));
const hit = Object.keys(prod).find((e) => url.includes(e));
if (hit) die(`the database URL points at a production endpoint (${hit}). Refusing.`);

const postgres = createRequire(join(repo, "packages/db/package.json"))("postgres");
const sql = postgres(url, { max: 1, onnotice: () => {} });
const one = async (q) => (await q)[0] ?? null;

// The test user must have signed in once (the app creates its rows on first sign-in).
async function ensureSignedIn(userExists) {
  if (await userExists()) return;
  log(`${email} has not signed in to this sandbox yet: signing in once`);
  const r = spawnSync("node", [join(here, "walk.mjs"), "--product", a.product, "--base", a.base, "--repo", repo, "--signin-only"], { stdio: "inherit" });
  if (r.status !== 0) die("the one-time sign-in failed (is the dev server up on --base?)");
  for (let i = 0; i < 10 && !(await userExists()); i++) await new Promise((r) => setTimeout(r, 1500));
  if (!(await userExists())) die(`signed in, but no user row for ${email} appeared in the sandbox`);
}

try {
  if (a.product === "reach") {
    const userExists = async () => !!(await one(sql`select 1 from users where email = ${email}`));
    await ensureSignedIn(userExists);
    const biz = await one(sql`select b.id from reach_businesses b join users u on u.id = b.owner_user_id where u.email = ${email}`);
    if (!biz) die(`${email} has no Reach business yet: open the app signed in as it once, then re-run`);

    // Fill the business with the invented sample business (the repo's own seed; idempotent).
    let seed;
    for (let i = 0; i < 3; i++) {
      seed = spawnSync("pnpm", ["reach:demo-seed", "--email", email], { cwd: repo, encoding: "utf8" });
      if (seed.status === 0) break; // a query can fail once while the dev server is busy; try again
      await new Promise((r) => setTimeout(r, 3000));
    }
    if (seed.status !== 0) die(`demo seed failed: ${(seed.stdout + seed.stderr).trim().split("\n").slice(-3).join(" | ")}`);
    log("demo seed applied (sample business 'Nilgiri Physio & Wellness')");

    // REPAIR 1 - seed defect: reach-demo-seed.ts writes regular_hours openTime/closeTime as "09:00" strings, but the
    // competitors page contract wants {hours, minutes} objects, so Home and Local Visibility fail. Delete when the seed is fixed.
    const fixed = await sql`
      update locations l set regular_hours = jsonb_set(l.regular_hours, '{periods}', (
        select jsonb_agg(jsonb_build_object('openDay', p->>'openDay', 'closeDay', p->>'closeDay',
          'openTime', jsonb_build_object('hours', split_part(p->>'openTime', ':', 1)::int, 'minutes', split_part(p->>'openTime', ':', 2)::int),
          'closeTime', jsonb_build_object('hours', split_part(p->>'closeTime', ':', 1)::int, 'minutes', split_part(p->>'closeTime', ':', 2)::int)))
        from jsonb_array_elements(l.regular_hours->'periods') p))
      where l.id in (select r.location_id from reach_business_locations r where r.reach_business_id = ${biz.id})
        and jsonb_typeof(l.regular_hours->'periods'->0->'openTime') = 'string'`;
    log(`repair 1 (opening hours as objects): ${fixed.count} row(s) changed`);

    // REPAIR 2 - seed defect: the seed creates the location grant row but no Google link or credential row, and the
    // grant check (packages/server/reach/src/location-grant.ts) needs both, so the onboarding gate never clears.
    // The rows are fake (not a token, not an IV, an unroutable address): nothing can call Google with them. Delete when the seed is fixed.
    const rbl = await one(sql`select r.id, r.org_id, r.connected_google_account_id, l.location_id as loc_text
      from reach_business_locations r join locations l on l.id = r.location_id where r.reach_business_id = ${biz.id} limit 1`);
    if (!rbl) die("the seeded business has no location row");
    let acct = await one(sql`select id from connected_google_accounts where org_id = ${rbl.org_id} and google_account_id = 'walk-sandbox-account'`);
    if (!acct) {
      await sql`insert into accounts (org_id, account_id) values (${rbl.org_id}, 'accounts/walk-sandbox') on conflict do nothing`;
      acct = await one(sql`insert into connected_google_accounts (org_id, google_account_id, email, refresh_token_encrypted, encryption_iv, sync_status)
        values (${rbl.org_id}, 'walk-sandbox-account', 'walk-sandbox@example.invalid', 'sandbox-not-a-token', 'sandbox-not-an-iv', 'active') returning id`);
    }
    const link = await one(sql`select 1 from location_account_links where org_id = ${rbl.org_id} and location_id = ${rbl.loc_text} and connected_google_account_id = ${acct.id}`);
    if (!link) await sql`insert into location_account_links (org_id, account_id, location_id, connected_google_account_id, state)
      values (${rbl.org_id}, 'accounts/walk-sandbox', ${rbl.loc_text}, ${acct.id}, 'active')`;
    await sql`update reach_business_locations set connected_google_account_id = ${acct.id} where id = ${rbl.id} and connected_google_account_id is distinct from ${acct.id}`;
    log(`repair 2 (fake Google link + credential): ${link ? "already present" : "added"}`);
  }

  if (a.product === "locus") {
    const user = async () => one(sql`select id from users where email = ${email}`);
    await ensureSignedIn(async () => !!(await user()));
    const u = await user();
    const org = await one(sql`select id from organizations where name = 'DAU Agency'`);
    if (!org) die("no organization named 'DAU Agency' in this sandbox");
    const loc = await one(sql`select id, title from locations where org_id = ${org.id} and deleted_at is null and title = 'dau Agency' limit 1`);
    if (!loc) die("no location titled 'dau Agency' in the DAU Agency organization");
    // Sandbox-only membership for an existing test user. No Clerk user or Clerk organization is created.
    const role = a.role ?? "manager";
    if (!(await one(sql`select 1 from org_members where user_id = ${u.id} and org_id = ${org.id}`))) {
      await sql`insert into org_members (user_id, org_id, role) values (${u.id}, ${org.id}, ${role})`;
      log(`added ${role} membership in DAU Agency`);
    } else log("membership already present");
    // "Only the DAU location": a manager sees only the listings it is granted (apps/locus-web/lib/auth/clerk.ts, resource_type 'listing').
    if (!(await one(sql`select 1 from permission_grants where user_id = ${u.id} and org_id = ${org.id} and resource_type = 'listing' and resource_id = ${loc.id}::text`))) {
      await sql`insert into permission_grants (user_id, org_id, resource_type, resource_id, access_level) values (${u.id}, ${org.id}, 'listing', ${loc.id}::text, 'view')`;
      log(`granted the one location '${loc.title}'`);
    } else log("location grant already present");
    const others = await one(sql`select count(*)::int n from permission_grants where user_id = ${u.id} and org_id = ${org.id} and not (resource_type = 'listing' and resource_id = ${loc.id}::text)`);
    if (others.n) log(`WARNING: ${others.n} other grant(s) exist for this user, so more than the DAU location may show`);
  }

  if (a.product === "visibility") {
    const acct = await one(sql`select id from local_visibility_accounts where name = 'Locus Intelligence' limit 1`);
    if (!acct) die("no 'Locus Intelligence' account in this sandbox");
    const role = a.role ?? "editor";
    const has = await one(sql`select 1 from local_visibility_account_access where account_id = ${acct.id} and email = ${email}`);
    if (!has) {
      await sql`insert into local_visibility_account_access (account_id, email, role) values (${acct.id}, ${email}, ${role})`;
      log(`added ${role} access to the Locus Intelligence account for ${email}`);
    } else log("access row already present");
  }
  log("done");
} finally {
  await sql.end();
}

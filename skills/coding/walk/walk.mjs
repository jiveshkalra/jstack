#!/usr/bin/env node
/*
 * walk: sign in to a LOCAL product as a test user, open pages the way a customer does, fail if any breaks.
 * Each page is reached twice: by typing its address, and by clicking its menu link from another page
 * (client-side navigation). Read-only: it navigates and clicks menu links, nothing else.
 *
 *   node walk.mjs --product reach --base http://localhost:3001 --repo <worktree> [--email x+clerk_test@..]
 *        [--pages /a,/b] [--changed] [--out <dir>] [--mobile] [--fresh] [--var org=dau-agency]
 *
 * Exit 0 = every page passed, 1 = a page failed, 2 = refused or bad usage (rule zero, not local, no sign-in).
 * Never run it against production: a served `pk_live` key stops it before any sign-in.
 */
import { parseArgs } from "node:util";
import { createHash } from "node:crypto";
import { spawnSync } from "node:child_process";
import { chmodSync, existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, join, relative, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const { values: a } = parseArgs({
  options: {
    product: { type: "string" },
    base: { type: "string" },
    email: { type: "string" },
    pages: { type: "string" },
    out: { type: "string" },
    repo: { type: "string", default: process.cwd() },
    changed: { type: "boolean", default: false },
    mobile: { type: "boolean", default: false },
    fresh: { type: "boolean", default: false },
    var: { type: "string", multiple: true, default: [] },
    "loader-ms": { type: "string" },
    "max-changed": { type: "string", default: "12" },
    title: { type: "string" },
    parallel: { type: "string", default: "3" },
    since: { type: "string", default: "origin/main" },
    "signin-only": { type: "boolean", default: false },
  },
});

const out = (s = "") => process.stdout.write(s + "\n");
const die = (msg, code = 2) => {
  process.stderr.write(`walk: ${msg}\n`);
  process.exit(code);
};

const products = JSON.parse(readFileSync(join(here, "products.json"), "utf8"));
const cfg = products[a.product ?? ""];
if (!cfg) die(`--product must be one of: ${Object.keys(products).join(", ")}`);
if (!a.base) die("--base <url> is required, e.g. http://localhost:3001");
const base = a.base.replace(/\/$/, "");
const host = new URL(base).hostname;
if (!(["localhost", "127.0.0.1", "locus-devbox"].includes(host) || host.endsWith(".ts.net"))) {
  die(`refusing ${host}: the walk only runs against a local or devbox server, never a public site.`);
}
const email = a.email ?? cfg.email;
if (!email.includes("+clerk_test")) die(`test user must be a +clerk_test address (code 424242); got ${email}`);
const repo = resolve(a.repo);
// How long a page may show a loader or skeleton before it counts as stuck; a product can set its own in products.json ("loaderMs").
const LOADER_MS = Number(a["loader-ms"] ?? cfg.loaderMs ?? 15000);
const vars = Object.fromEntries(a.var.map((kv) => kv.split(/=(.*)/s).slice(0, 2)));
const fill = (p) => p.replace(/\{(\w+)\}/g, (m, k) => vars[k] ?? m);

// ---------------------------------------------------------------- playwright from the worktree
async function loadPlaywright() {
  const tryDirs = [join(repo, "node_modules/playwright-core")];
  const pnpm = join(repo, "node_modules/.pnpm");
  if (existsSync(pnpm)) {
    const found = readdirSync(pnpm)
      .filter((d) => d.startsWith("playwright-core@"))
      .sort((x, y) => y.localeCompare(x, undefined, { numeric: true }));
    for (const d of found) tryDirs.push(join(pnpm, d, "node_modules/playwright-core"));
  }
  for (const d of tryDirs) {
    if (existsSync(join(d, "index.mjs"))) return (await import(pathToFileURL(join(d, "index.mjs")))).chromium;
  }
  die(`playwright-core not found under ${repo}/node_modules (run pnpm install in the worktree)`);
}

// ---------------------------------------------------------------- rule zero
async function ruleZero() {
  let html = "";
  try {
    html = await (await fetch(base + cfg.signIn.path, { signal: AbortSignal.timeout(60_000) })).text();
  } catch (e) {
    die(`cannot read ${base}${cfg.signIn.path}: ${e.message}`);
  }
  if (/pk_live_/.test(html)) die("RULE ZERO: the served sign-in page carries a pk_live key (production Clerk). Stopped before sign-in.");
  if (!/pk_test_/.test(html)) die("RULE ZERO: could not find a pk_test key in the served sign-in page, so safety is not proven. Stopped.");
}

// ---------------------------------------------------------------- sign in (once, cached)
const sessionFile = join(homedir(), ".cache/walk", `${a.product}-${createHash("sha1").update(base + email).digest("hex").slice(0, 10)}.json`);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function signedIn(browser, probePath) {
  if (a.fresh || !existsSync(sessionFile)) return false;
  const ctx = await browser.newContext({ storageState: sessionFile });
  const page = await ctx.newPage();
  try {
    await page.goto(base + probePath, { waitUntil: "domcontentloaded", timeout: 90_000 });
    await sleep(2500);
    return !new URL(page.url()).pathname.startsWith(cfg.signIn.path);
  } catch {
    return false;
  } finally {
    await ctx.close();
  }
}

async function signIn(browser) {
  const s = cfg.signIn;
  const ctx = await browser.newContext();
  const page = await ctx.newPage();
  try {
    await page.goto(base + s.path, { waitUntil: "domcontentloaded", timeout: 90_000 });
    await page.locator(s.emailInput).first().fill(email, { timeout: 30_000 });
    if (s.emailSubmit === "Enter") await page.keyboard.press("Enter");
    else await page.locator(s.emailSubmit).first().click();
    // codeChoice: a selector, or a list of clicks in order, that lead from the first step to the email-code step (may be empty).
    for (const sel of [].concat(s.codeChoice || [])) {
      const choice = page.locator(sel).first();
      await choice.waitFor({ state: "visible", timeout: 8000 }).then(() => choice.click()).catch(() => {});
    }
    const code = page.locator(s.codeInput).first();
    await code.waitFor({ state: "visible", timeout: 30_000 });
    // Clerk's one-time-code box can be several inputs: type the digits instead of filling one field.
    await code.click();
    await page.keyboard.type("424242", { delay: 60 });
    await page.keyboard.press("Enter");
    await page.waitForURL((u) => !u.pathname.startsWith(s.path), { timeout: 60_000 });
    mkdirSync(dirname(sessionFile), { recursive: true });
    await ctx.storageState({ path: sessionFile });
    chmodSync(sessionFile, 0o600);
  } catch (e) {
    const shown = await page.locator("[role=alert], .cl-formFieldErrorText, [data-error]").first().innerText({ timeout: 1000 }).catch(() => "");
    die(`sign-in failed for ${email} at ${page.url()}: ${e.message.split("\n")[0]}${shown ? ` | page says: ${shown.slice(0, 120)}` : ""}`);
  } finally {
    await ctx.close();
  }
}

// ---------------------------------------------------------------- page checks
function newBucket() {
  return { errors: [], console: [], http: [], writes: [], crashed: false, own: [] };
}
function attach(page, bucket) {
  page.on("pageerror", (e) => bucket.errors.push(`${e.name}: ${e.message}`.replace(/\s+/g, " ").slice(0, 240)));
  page.on("crash", () => (bucket.crashed = true));
  page.on("console", (m) => m.type() === "error" && bucket.console.push(m.text().replace(/\s+/g, " ").slice(0, 160)));
  page.on("response", (r) => {
    if (r.status() >= 500) bucket.http.push(`${r.status()} ${r.request().method()} ${new URL(r.url()).pathname.slice(0, 90)}`);
  });
  page.on("request", (r) => {
    const m = r.method();
    const h = r.headers();
    // Next server actions and the app's own page-view beacon are not customer writes.
    if (!["GET", "HEAD", "OPTIONS"].includes(m) && new URL(r.url()).origin === new URL(base).origin && !h["next-action"] && !/\/api\/(page-views|trpc\/[\w.,]*(prewarm|touch))/.test(r.url())) {
      bucket.writes.push(`${m} ${new URL(r.url()).pathname.slice(0, 80)}`);
    }
  });
}

async function settle(page, idleMs = 4000) {
  await page.waitForLoadState("domcontentloaded").catch(() => {});
  // A dev server compiles each route on its first visit; judge the page only after that finishes.
  await page
    .waitForFunction(() => !/Compiling/i.test(document.querySelector("nextjs-portal")?.shadowRoot?.textContent ?? ""), undefined, { timeout: 180_000, polling: 500 })
    .catch(() => {});
  await page.waitForLoadState("networkidle", { timeout: idleMs }).catch(() => {});
  let stuck = false;
  try {
    await page.waitForFunction(
      (sel) => ![...document.querySelectorAll(sel)].some((e) => e.offsetParent !== null),
      cfg.loader,
      { timeout: LOADER_MS },
    );
  } catch {
    stuck = true;
  }
  // Skeletons have no text: give real content up to the same limit to arrive before the main area is called blank.
  await page
    .waitForFunction(() => {
      const m = document.querySelector("main, [role=main]") || document.body;
      return (m.innerText || "").trim().length > 0 || !!m.querySelector("img,canvas,video,table,input");
    }, undefined, { timeout: LOADER_MS })
    .catch(() => {});
  await sleep(400);
  return stuck;
}

const BOUNDARY = /This page (could not|couldn.t|didn.t|did not) load|Application error|Something went wrong|This page couldn.t load|Unhandled Runtime Error|Internal Server Error|a client-side exception has occurred/i;

async function judge(page, bucket, stuck, expectPath) {
  const fails = [];
  const warns = [];
  const info = await page
    .evaluate(() => {
      const main = document.querySelector("main, [role=main]") || document.body;
      const text = (main.innerText || "").trim();
      const portal = document.querySelector("nextjs-portal");
      return {
        path: location.pathname + location.search,
        textLen: text.length,
        media: !!main.querySelector("img,svg,canvas,video,table,input"),
        overlay: [...(portal?.shadowRoot?.querySelectorAll("[data-nextjs-dialog], [role=dialog]") ?? [])].some((e) => {
          const r = e.getBoundingClientRect();
          return r.width > 0 && r.height > 0;
        }),
      };
    })
    .catch(() => null);
  const text = await page.locator("body").innerText({ timeout: 3000 }).catch(() => "");
  const boundary = text.match(BOUNDARY)?.[0];
  if (!info) fails.push("page did not render (evaluate failed)");
  if (bucket.crashed) fails.push("page crashed");
  for (const e of bucket.own) fails.push(e);
  for (const e of bucket.errors) fails.push(`uncaught: ${e}`);
  // Calls that need a worker answer 500 in a local walk because workers are a dead address on purpose; list them, do not fail.
  const expected = (cfg.expectedHttp ?? []).map((x) => new RegExp(x));
  for (const h of bucket.http) (expected.some((re) => re.test(h)) ? warns : fails).push(expected.some((re) => re.test(h)) ? `http ${h} (needs a worker, dead on purpose)` : `http ${h}`);
  if (boundary) fails.push(`error screen: "${boundary}"`);
  if (info?.overlay) fails.push("Next error overlay is showing");
  if (info && info.textLen === 0 && !info.media) fails.push("main area is blank");
  if (stuck) fails.push(`loader still showing after ${LOADER_MS / 1000}s`);
  if (info) {
    const p = new URL(info.path, base).pathname;
    for (const bad of cfg.badRedirects) if (p.startsWith(bad) && !expectPath.startsWith(bad)) fails.push(`bounced to ${p}`);
  }
  const alertText = await page.locator("[role=alert]:visible:not(#__next-route-announcer__)").first().innerText({ timeout: 800 }).catch(() => "");
  if (alertText.trim()) warns.push(`alert on page: "${alertText.replace(/\s+/g, " ").slice(0, 80)}"`);
  if (bucket.dismissed) warns.push(`closed a dialog before clicking (${bucket.dismissed})`);
  const dlg = await page.locator("[role=dialog]:visible, [aria-modal=true]:visible").first().innerText({ timeout: 800 }).catch(() => "");
  if (dlg) warns.push(`dialog open: "${dlg.replace(/\s+/g, " ").slice(0, 60)}"`);
  for (const c of bucket.console.slice(0, 5)) warns.push(`console: ${c}`);
  for (const w of bucket.writes.slice(0, 5)) warns.push(`non-GET request: ${w}`);
  return { fails: [...new Set(fails)], warns, landed: info?.path ?? null };
}

const slug = (p) => (p === "/" ? "root" : p.replace(/^\//, "").replace(/[^\w]+/g, "-").replace(/-+$/, "")).slice(0, 80);
const shot = async (page, file) => page.screenshot({ path: file, fullPage: true, animations: "disabled" }).catch(() => {});

async function ctxFor(browser, mobile) {
  return browser.newContext({
    storageState: sessionFile,
    viewport: mobile ? { width: 390, height: 844 } : { width: 1440, height: 900 },
    isMobile: !!mobile,
    reducedMotion: "reduce",
    colorScheme: "light",
  });
}

async function byAddress(browser, path, outDir, mobile) {
  const ctx = await ctxFor(browser, mobile);
  const page = await ctx.newPage();
  const bucket = newBucket();
  attach(page, bucket);
  let navFail = null;
  try {
    await page.goto(base + path, { waitUntil: "domcontentloaded", timeout: 90_000 });
  } catch (e) {
    navFail = `navigation: ${e.message.split("\n")[0].slice(0, 160)}`;
  }
  const stuck = navFail ? false : await settle(page);
  const r = await judge(page, bucket, stuck, new URL(path, base).pathname);
  if (navFail) r.fails.unshift(navFail);
  await shot(page, join(outDir, `${slug(path)}__by-${mobile ? "address-phone" : "address"}__${mobile ? 390 : 1440}.png`));
  await ctx.close();
  return { status: r.fails.length ? "FAIL" : "ok", ...r };
}

async function byClick(browser, from, to, outDir) {
  const ctx = await ctxFor(browser, false);
  const page = await ctx.newPage();
  const bucket = newBucket();
  attach(page, bucket);
  const toUrl = new URL(to, base);
  try {
    await page.goto(base + from, { waitUntil: "domcontentloaded", timeout: 90_000 });
  } catch (e) {
    await ctx.close();
    return { status: "n/a", fails: [], warns: [], note: `start page ${from} did not load` };
  }
  await settle(page, 2000);
  // Tag the menu link that points at the target (exact path and query, else the same path).
  // The menu can fill in after the page (permissions, cold compile): poll up to 20 s before saying there is no link.
  let found = null;
  for (let waited = 0; waited < 20_000 && !found; waited += 1000) {
    if (waited) await sleep(1000);
    found = await findLink();
  }
  async function findLink() {
    return page.evaluate(
    ({ sel, pathname, search }) => {
      const links = [...document.querySelectorAll(sel)].map((el) => ({ el, u: new URL(el.href, location.href) }));
      const hit = links.find((l) => l.u.pathname === pathname && l.u.search === search) ?? links.find((l) => l.u.pathname === pathname);
      if (!hit) return null;
      hit.el.setAttribute("data-walk-target", "1");
      window.__walkMark = 1;
      return hit.u.pathname + hit.u.search;
    },
    { sel: cfg.menu, pathname: toUrl.pathname, search: toUrl.search },
    );
  }
  if (!found) {
    await ctx.close();
    return { status: "n/a", fails: [], warns: [], note: "no menu link points here" };
  }
  // A nag dialog (passkey, first-visit tour) covers the menu. Products.json "dismiss" names a skip button to press when one is
  // showing (a tour is not always marked as a dialog); otherwise Escape, a key press, never a write.
  for (const sel of cfg.dismiss ?? []) {
    const b = page.locator(sel).first();
    if (await b.isVisible().catch(() => false)) {
      await b.click({ timeout: 3000 }).catch(() => {});
      bucket.dismissed = sel;
      await sleep(500);
    }
  }
  for (let i = 0; i < 2; i++) {
    if (!(await page.locator("[role=dialog]:visible, [aria-modal=true]:visible").first().isVisible().catch(() => false))) break;
    await page.keyboard.press("Escape");
    await sleep(500);
  }
  const link = page.locator("[data-walk-target]").first();
  await link.scrollIntoViewIfNeeded({ timeout: 3000 }).catch(() => {});
  if (!(await link.isVisible().catch(() => false))) {
    await ctx.close();
    return { status: "n/a", fails: [], warns: [], note: "menu link is hidden (collapsed section)" };
  }
  Object.assign(bucket, newBucket()); // count only what happens from the click on
  const fromPath = new URL(from, base).pathname;
  await link.click({ timeout: 20_000 }).catch(async () => {
    const cover = await page.locator("[role=dialog]:visible, [aria-modal=true]:visible").first().innerText({ timeout: 1000 }).catch(() => "");
    bucket.own.push(`menu link could not be clicked in 20s${cover ? ` (a dialog covers it: "${cover.replace(/\s+/g, " ").slice(0, 50)}")` : ""}`);
  });
  await page.waitForURL((u) => u.pathname !== fromPath || u.search !== new URL(from, base).search, { timeout: 20_000 }).catch(() => {});
  const stuck = await settle(page);
  const r = await judge(page, bucket, stuck, toUrl.pathname);
  const marker = await page.evaluate(() => window.__walkMark === 1).catch(() => false);
  if (!marker && !r.fails.length) r.warns.unshift("click caused a full page reload (not a client-side navigation)");
  await shot(page, join(outDir, `${slug(to)}__by-click__1440.png`));
  await ctx.close();
  return { status: r.fails.length ? "FAIL" : "ok", ...r };
}

// ---------------------------------------------------------------- --changed: pages a branch touched
function changedPages() {
  const git = (...args) => spawnSync("git", ["-C", repo, ...args], { encoding: "utf8" });
  const diff = git("diff", "--name-only", `${a.since}...HEAD`);
  if (diff.status !== 0) die(`git diff ${a.since}...HEAD failed in ${repo}: ${diff.stderr.trim().split("\n")[0]}`);
  const changed = new Set(diff.stdout.split("\n").filter(Boolean).map((f) => join(repo, f)));
  const appRoot = join(repo, cfg.appDir);
  const appDir = join(appRoot, "app");
  const skipped = [];

  const listFiles = (d) =>
    existsSync(d)
      ? readdirSync(d, { withFileTypes: true }).flatMap((e) =>
          e.isDirectory() ? (e.name === "node_modules" || e.name === ".next" ? [] : listFiles(join(d, e.name))) : [join(d, e.name)],
        )
      : [];

  // workspace packages: name -> dir, plus their workspace dependencies
  const pkgs = {};
  for (const top of ["packages"]) {
    for (const f of listFiles(join(repo, top)).filter((f) => f.endsWith("/package.json") && !f.includes("/node_modules/"))) {
      try {
        const j = JSON.parse(readFileSync(f, "utf8"));
        if (j.name) pkgs[j.name] = { dir: dirname(f), deps: Object.keys({ ...j.dependencies, ...j.peerDependencies }) };
      } catch {}
    }
  }
  const pkgOf = (file) => Object.entries(pkgs).find(([, v]) => file.startsWith(v.dir + "/"))?.[0];
  const changedPkgs = new Set([...changed].map(pkgOf).filter(Boolean));
  const pkgClosure = (name, seen = new Set()) => {
    if (seen.has(name) || !pkgs[name]) return seen;
    seen.add(name);
    for (const d of pkgs[name].deps) pkgClosure(d, seen);
    return seen;
  };

  const exts = ["", ".ts", ".tsx", ".js", ".jsx", ".mjs", "/index.ts", "/index.tsx", "/index.js"];
  const resolveFile = (p) => exts.map((e) => p + e).find((c) => existsSync(c) && !readdirSafe(c));
  const readdirSafe = (c) => {
    try {
      return readdirSync(c), true;
    } catch {
      return false;
    }
  };
  const importRe = /(?:import|export)\s[^'"`;]*?from\s*['"]([^'"]+)['"]|import\s*\(\s*['"]([^'"]+)['"]\s*\)|import\s+['"]([^'"]+)['"]/g;
  const cache = new Map();
  const importsOf = (file) => {
    if (cache.has(file)) return cache.get(file);
    const res = { files: [], pkgs: [] };
    cache.set(file, res);
    let src = "";
    try {
      src = readFileSync(file, "utf8");
    } catch {
      return res;
    }
    for (const m of src.matchAll(importRe)) {
      const spec = m[1] ?? m[2] ?? m[3];
      if (!spec) continue;
      let target = null;
      if (spec.startsWith(".")) target = resolveFile(resolve(dirname(file), spec));
      else if (spec.startsWith("@/")) target = resolveFile(join(appRoot, spec.slice(2)));
      else {
        const name = Object.keys(pkgs).find((n) => spec === n || spec.startsWith(n + "/"));
        if (name) res.pkgs.push(name);
      }
      if (target) res.files.push(target);
    }
    return res;
  };
  const closure = (entry) => {
    const files = new Set();
    const used = new Set();
    const stack = [entry];
    while (stack.length) {
      const f = stack.pop();
      if (files.has(f)) continue;
      files.add(f);
      const i = importsOf(f);
      for (const p of i.pkgs) pkgClosure(p, used);
      stack.push(...i.files);
    }
    return { files, used };
  };

  const pages = listFiles(appDir).filter((f) => /\/page\.(tsx|ts|jsx|js|mdx)$/.test(f));
  const frame = ["layout", "template", "loading", "error", "global-error", "not-found"];
  const hit = [];
  for (const page of pages) {
    const dir = dirname(page);
    const segs = relative(appDir, dir).split("/").filter(Boolean);
    // route path from the folder: drop (groups), map [params]; skip slots, intercepts and catch-alls
    const parts = [];
    let skip = null;
    for (const s of segs) {
      if (/^\(.*\)$/.test(s) && !s.startsWith("(.")) continue;
      if (s.startsWith("@") || s.startsWith("(.")) skip = "parallel or intercepting route";
      else if (/^\[\[?\.\.\./.test(s)) skip = "catch-all route";
      else if (/^\[.+\]$/.test(s)) {
        const v = vars[s.slice(1, -1)] ?? cfg.params?.[s.slice(1, -1)];
        if (v) parts.push(v);
        else skip = `needs --var ${s.slice(1, -1)}=…`;
      } else parts.push(s);
    }
    const route = "/" + parts.join("/");
    // Only the signed-in area: public pages need no sign-in and are not what this walk is for.
    if (cfg.appRoutes && !cfg.appRoutes.some((pre) => route === pre || route.startsWith(pre + "/"))) continue;
    // the page, its layouts above it up to app/, and everything they import
    const entries = [page];
    let d = dir;
    for (;;) {
      for (const f of frame) for (const e of [".tsx", ".ts", ".jsx", ".js"]) if (existsSync(join(d, f + e))) entries.push(join(d, f + e));
      if (d === appDir) break;
      d = dirname(d);
    }
    const files = new Set();
    const used = new Set();
    for (const e of entries) {
      const c = closure(e);
      c.files.forEach((x) => files.add(x));
      c.used.forEach((x) => used.add(x));
    }
    const touched = [...changed].some((c) => files.has(c)) || [...changedPkgs].some((p) => used.has(p));
    if (!touched) continue;
    if (skip) skipped.push(`${route} (${skip})`);
    else hit.push(route);
  }
  return { hit: [...new Set(hit)].sort((x, y) => x.length - y.length), skipped, changedFiles: changed.size };
}

// ---------------------------------------------------------------- main
const t0 = Date.now();
await ruleZero();

let pageList = [];
const notes = [];
if (a.pages) pageList.push(...a.pages.split(",").map((p) => fill(p.trim())).filter(Boolean));
let changedCount = 0;
if (a.changed) {
  const c = changedPages();
  const cap = Number(a["max-changed"]);
  const picked = c.hit.slice(0, cap);
  changedCount = picked.length;
  pageList.push(...picked);
  notes.push(`--changed: ${c.changedFiles} files differ from ${a.since}, ${c.hit.length} walkable pages touched${c.hit.length > cap ? `, first ${cap} kept` : ""}${c.skipped.length ? `, ${c.skipped.length} skipped (${c.skipped.slice(0, 3).join("; ")})` : ""}`);
}
const must = cfg.mustNeverBreak.map(fill);
if (!a.pages || a.changed) pageList.push(...must);
pageList = [...new Set(pageList)];
if (pageList.some((p) => /\{\w+\}/.test(p))) die(`a page path still has a {placeholder}; pass --var name=value (${pageList.filter((p) => /\{\w+\}/.test(p)).join(", ")})`);
if (!pageList.length) die("no pages to walk (empty must-never-break list and no --pages)");

const outDir = resolve(a.out ?? join(homedir(), ".cache/walk-out", `${a.product}-${new Date().toISOString().replace(/[:.]/g, "-").slice(0, 19)}`));
mkdirSync(outDir, { recursive: true });

const chromium = await loadPlaywright();
const browser = await chromium.launch();
let session = "cached";
if (!(await signedIn(browser, cfg.mustNeverBreak.map(fill)[0] ?? pageList[0]))) {
  session = "new sign-in";
  await signIn(browser);
}
if (a["signin-only"]) {
  // Used by setup-sandbox.mjs: sign in once and open the landing page so the app creates this user's rows.
  const ctx = await ctxFor(browser, false);
  const pg = await ctx.newPage();
  await pg.goto(base + (cfg.mustNeverBreak.map(fill)[0] ?? "/"), { waitUntil: "domcontentloaded", timeout: 90_000 }).catch(() => {});
  await settle(pg, 2000);
  out(`signed in as ${email} (${session}); landed on ${new URL(pg.url()).pathname}`);
  await browser.close();
  process.exit(0);
}

// A dev server recompiles under the walk and can blank a page once; a real crash repeats. Fail only on two fails in a row.
async function twice(run) {
  const first = await run();
  if (first.status !== "FAIL") return first;
  const second = await run();
  if (second.status === "FAIL") return { ...second, warns: [`failed twice (first: ${first.fails[0]})`, ...second.warns] };
  second.warns.unshift(`flaky: failed once (${first.fails[0]}), passed on retry`);
  return second;
}
const results = new Array(pageList.length);
let next = 0;
async function worker() {
  while (next < pageList.length) {
    const i = next++;
    const path = pageList[i];
    // Some menu links only exist inside their own section; products.json "clickFrom" names the page to start from.
    const from = fill(cfg.clickFrom?.[path] ?? pageList[(i + pageList.length - 1) % pageList.length]);
    const t1 = Date.now();
    const addr = await twice(() => byAddress(browser, path, outDir, false));
    addr.ms = Date.now() - t1;
    const t2 = Date.now();
    const click = from === path ? { status: "n/a", fails: [], warns: [], note: "only one page, nothing to click from" } : await twice(() => byClick(browser, from, path, outDir));
    click.ms = Date.now() - t2;
    const phone = a.mobile ? await byAddress(browser, path, outDir, true) : null;
    results[i] = { path, from, changed: i < changedCount, address: addr, click, phone };
  }
}
await Promise.all(Array.from({ length: Math.max(1, Number(a.parallel)) }, worker));
await browser.close();

// ---------------------------------------------------------------- report
const failed = results.filter((r) => [r.address, r.click, r.phone].some((x) => x?.status === "FAIL"));
const warnCount = results.reduce((n, r) => n + [r.address, r.click, r.phone].reduce((m, x) => m + (x?.warns?.length ?? 0), 0), 0);
const secs = ((Date.now() - t0) / 1000).toFixed(1);
const first = (r) => [r.address, r.click, r.phone].find((x) => x?.status === "FAIL")?.fails[0] ?? r.click.note ?? "";
const w = Math.min(46, Math.max(...results.map((r) => r.path.length)) + 2);

out(`walk ${a.product} ${base} as ${email} (${session})`);
for (const n of notes) out(n);
out(`${"PAGE".padEnd(w)}${"ADDRESS".padEnd(9)}${"CLICK".padEnd(7)}${a.mobile ? "PHONE  " : ""}NOTE`);
for (const r of results) {
  const note = (first(r) || "").slice(0, 100);
  out(`${r.path.padEnd(w)}${r.address.status.padEnd(9)}${r.click.status.padEnd(7)}${a.mobile ? (r.phone.status.padEnd(7)) : ""}${note}`);
}
const summary = {
  product: a.product, base, email, session, seconds: Number(secs), passed: failed.length === 0,
  failedPages: failed.map((r) => r.path), warnings: warnCount, outDir, results,
};
writeFileSync(join(outDir, "result.json"), JSON.stringify(summary, null, 2));
const gal = spawnSync(join(homedir(), ".agents/bin/ui-gallery"), [outDir, "--title", a.title ?? `Walk: ${a.product}${failed.length ? " (FAILED)" : ""}`], { encoding: "utf8" });
out(`${failed.length ? "FAIL" : "PASS"}: ${results.length - failed.length}/${results.length} pages ok, ${warnCount} warnings, ${secs}s`);
if (failed.length) out(`failed: ${failed.map((r) => r.path).join(", ")}`);
out(`result: ${join(outDir, "result.json")}`);
out(gal.status === 0 ? `gallery: ${join(outDir, "index.html")}` : `gallery: not built (${(gal.stderr || "").split("\n")[0]})`);
process.exit(failed.length ? 1 : 0);

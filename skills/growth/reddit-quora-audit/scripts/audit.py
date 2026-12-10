#!/usr/bin/env python3
"""Reddit and Quora audit runner. Google is the primary source; Reddit and Quora pages are read
only by direct URL, one at a time, at human pace, read-only.

Every step is a terminal command on one work folder (default ~/audits/<slug>), resumable:

  python3 audit.py init  DIR --brand "Brand" --site https://brand.example \
          --topics "topic one" "topic two" --cities "City A" "City B" --competitors "Rival A" "Rival B"
  python3 audit.py google DIR          # paced Google SERPs; writes google/serp.csv; stops on a CAPTCHA
  python3 audit.py pick   DIR          # scores ranked threads; writes picks.json, qpicks.json, ranked.csv
  python3 audit.py read   DIR reddit   # reads picked threads; a CAPTCHA skips that thread (logged)
  python3 audit.py read   DIR quora
  python3 audit.py drafts DIR          # writes drafts-todo.json: what you must fill in drafts.json
  python3 audit.py shots  DIR          # screenshots the threads listed in shots.json (default: top picks)
  python3 audit.py build  DIR          # checks drafts, writes reddit_/quora_<brand>.md, zips

Nothing here signs in, posts, votes or comments. Scripts write only inside DIR (and the final zip
copy in ~/Downloads).
"""
import argparse, csv, json, os, random, re, shutil, subprocess, sys, time, zipfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
BLOCK_RE = re.compile(r"unusual traffic|not a robot|prove your humanity|are you a human|captcha|whoa there|"
                      r"blocked by network security|request has been blocked", re.I)


ALIAS = {}  # name -> other names for it, taken from its own site (filled from brand.json in main)


def parse_aliases(brand, items):
    """'Full Name' is an alias of the brand; 'Name=a|b' gives aliases of another in-scope name."""
    out = {}
    for it in items or []:
        n, al = it.split("=", 1) if "=" in it else (brand, it)
        out.setdefault(n.strip(), []).extend(x.strip() for x in al.split("|") if x.strip())
    return out


PLACE = {}  # --also name -> place regex it must appear with (a shared name elsewhere in the world never counts)


def in_scope(cfg): return [cfg["brand"]] + cfg.get("also", [])
def all_names(cfg): return in_scope(cfg) + cfg.get("competitors", [])


def npat(n):
    """Regex alternation for a name and its aliases (whole names only)."""
    return "|".join(re.escape(x) for x in [n] + ALIAS.get(n, []))


def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:80]
def now(): return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def load(p, default):
    try: return json.loads(Path(p).read_text())
    except (OSError, ValueError): return default
def save(p, obj): Path(p).write_text(json.dumps(obj, indent=1, ensure_ascii=False))
def log(d, msg):
    line = f"{datetime.now().strftime('%H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(Path(d) / "run.log", "a") as f: f.write(line + "\n")


CONTROL_RE = re.compile(r"user.?control|delegated to (the )?user|takeOverTaskSpace|claimTaskSpace|not in (your|agent) control", re.I)


def space(d, kind):
    """A task-space name unique to this job, so a space an earlier job handed to a person never blocks this one."""
    return f"audit-{kind}-{Path(d).name}"


def ego(template, job, timeout):
    """Run one ego-browser script built from a template with __JOB__ replaced. Returns stdout."""
    src = (HERE / template).read_text().replace("__JOB__", json.dumps(job))
    try:
        r = subprocess.run(["ego-browser", "nodejs"], input=src, capture_output=True, text=True, timeout=timeout)
        return r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def canon(url):
    u = url.split("#")[0].split("?")[0]
    m = re.match(r"https?://(?:[a-z]+\.)?reddit\.com(/r/[^/]+/comments/[a-z0-9]+(?:/[^/]*)?)", u, re.I)
    if m: return "reddit", "https://www.reddit.com" + m.group(1).rstrip("/") + "/"
    m = re.match(r"https?://(?:[a-z]+\.)?quora\.com(/[^?#]+)", u, re.I)
    if m:
        p = re.sub(r"/(answers?|answer|share|log)/.*$", "", m.group(1))
        if re.match(r"^/[A-Za-z0-9-]{15,}$", p): return "quora", "https://www.quora.com" + p
    return None, None


# ---------------------------------------------------------------- init
def cmd_init(a):
    d = Path(a.dir).expanduser(); (d / "google" / "raw").mkdir(parents=True, exist_ok=True)
    (d / "out" / "screenshots").mkdir(parents=True, exist_ok=True)
    cfg = dict(brand=a.brand, site=a.site, topics=a.topics, cities=a.cities or [], competitors=a.competitors or [],
               also=a.also or [], place=a.place or [], aliases=parse_aliases(a.brand, a.aliases), focus=a.focus, created=now())
    save(d / "brand.json", cfg)
    # Brand-led first: the threads worth a reply are the ones that name the brand or its rivals.
    # Topic x city queries only fill what is left (they mostly find "where to buy X in <city>" threads
    # that name no brand; the 9 Dec tiles audit kept 3 brand threads of 22 when these went first).
    b = cfg["brand"]; rivals = cfg["competitors"][:5]
    at = f" {cfg['place'][0]}" if cfg["place"] else ""  # --also names are searched with the place
    rank_q = [f"{b} reddit", f"{b} quora", f"{b} reviews reddit", f"{b} reviews quora"]
    rank_q += [q for al in cfg["aliases"].get(b, []) for q in (f"{al} reddit", f"{al} quora", f"{al} reviews reddit")]
    if cfg["focus"] == "negative":
        # Negative focus: what doubters and unhappy customers search, ahead of everything else.
        rank_q = [q for x in (f"{b} complaints", f"is {b} legit", f"{b} scam", f"{b} bad experience",
                              f"{b} worth it", f"{b} problems") for q in (f"{x} reddit", f"{x} quora")] \
            + [q for al in cfg["aliases"].get(b, []) for x in (f"{al} complaints", f"is {al} legit") for q in (f"{x} reddit", f"{x} quora")] \
            + [q for n in cfg["also"] for q in (f"{n}{at} complaints reddit", f"{n}{at} complaints quora")] \
            + rank_q
    if cfg["focus"] != "negative":  # in negative focus the --also names get only their complaints searches (weight stays on the brand)
        rank_q += [q for n in cfg["also"] for q in (f"{n}{at} reddit", f"{n}{at} quora")]
    rank_q += [q for x in rivals for q in (f"{b} vs {x} reddit", f"{b} vs {x} quora")]
    rank_q += [q for t in cfg["topics"] for q in (f"best {t} brand reddit", f"best {t} brand quora")]
    disc_q = [f'site:reddit.com "{b}"', f'site:quora.com "{b}"']
    disc_q += [q for t in cfg["topics"] for q in (f'site:reddit.com "{b}" {t}', f'site:quora.com "{b}" {t}')]
    places = cfg["cities"] or [""]
    for t in cfg["topics"]:
        for c in places:
            base = f"{t} {c}".strip()
            rank_q += [f"{base} reddit", f"{base} quora"]
            disc_q += [f"site:reddit.com {base}", f"site:quora.com {base}"]
    queue = [f"{q}\trank" for q in rank_q[: a.max_rank]] + [f"{q}\tdiscovery" for q in disc_q[: a.max_discovery]]
    (d / "google" / "queue.txt").write_text("\n".join(queue) + "\n")
    print(f"init {d}: {len(queue)} Google queries queued (about {len(queue) * 75 // 60} min at human pace).")
    print("Edit google/queue.txt to add or drop queries (format: query<TAB>rank|discovery), then run: audit.py google DIR")


# ---------------------------------------------------------------- google
def cmd_google(a):
    d = Path(a.dir).expanduser(); g = d / "google"; serp = g / "serp.csv"
    if not serp.exists():
        with open(serp, "w", newline="") as f:
            csv.writer(f).writerow(["query", "kind", "block", "rank", "url", "platform", "title", "seen_at"])
    done = set((g / "done.txt").read_text().splitlines()) if (g / "done.txt").exists() else set()
    fails = 0
    for line in (g / "queue.txt").read_text().splitlines():
        if not line.strip(): continue
        q, _, kind = line.partition("\t"); kind = kind or "rank"
        if q in done: continue
        if (g / "BLOCKED.txt").exists() or (d / "STOP").exists():
            log(d, "stop: BLOCKED.txt or STOP present"); return
        out = g / "raw" / f"{slug(q)}.json"
        res = ego("google_serp.mjs", {"query": q, "out": str(out), "hl": a.hl, "gl": a.gl, "space": space(d, "google")}, 150)
        if not out.exists():
            fails += 1; log(d, f"google FAIL {q!r}: {res.strip()[-160:]}")
            if fails >= 3: log(d, "3 Google failures in a row; stopping. Check the browser, then rerun."); return
            continue
        fails = 0
        r = json.loads(out.read_text())
        if r["blocked"]:
            (g / "BLOCKED.txt").write_text(f"{now()} Google CAPTCHA/block at {q!r}\n")
            log(d, "Google showed a CAPTCHA or block page. Stopped. Do not solve it; wait 30+ min or hand off."); return
        with open(serp, "a", newline="") as f:
            w = csv.writer(f)
            for row in r["rows"]:
                w.writerow([q, kind, row["block"], row["rank"] or "", row["url"], row["platform"], row["title"], r["seen_at"]])
        with open(g / "done.txt", "a") as f: f.write(q + "\n")
        log(d, f"google ok {q!r}: {len(r['rows'])} reddit/quora results")
        time.sleep(random.uniform(a.min_gap, a.min_gap + 25))
    log(d, "google queue finished")


# ---------------------------------------------------------------- pick
NEG = re.compile(r"\b(scam|fraud|fake|legit|genuine|complain\w*|worst|bad|avoid|refund|worth|regret|problem\w*|issue\w*|disappoint\w*|cheat\w*|waste)\b", re.I)


def cmd_pick(a):
    d = Path(a.dir).expanduser(); cfg = load(d / "brand.json", {})
    if a.add:
        # A reviewer-checked thread joins the picks as is; earlier picks and reads are kept.
        for u in a.add:
            plat, url = canon(u)
            if plat not in ("reddit", "quora"): sys.exit(f"not a Reddit or Quora thread URL: {u}")
            f = d / ("picks.json" if plat == "reddit" else "qpicks.json"); cur = load(f, [])
            if url not in cur: save(f, cur + [url]); print(f"added to {f.name}: {url}")
            else: print(f"already picked: {url}")
        return
    names = all_names(cfg)
    agg = {}
    with open(d / "google" / "serp.csv") as f:
        for row in csv.DictReader(f):
            plat, url = canon(row["url"])
            if not url: continue
            e = agg.setdefault(url, dict(url=url, platform=plat, title="", best=None, best_query="", queries=set(),
                                         aio=False, forum=False))
            if len(row["title"]) > len(e["title"]): e["title"] = row["title"]
            e["queries"].add(row["query"])
            if row["block"] == "aio": e["aio"] = True
            if row["block"] == "forum-box": e["forum"] = True
            # Rank counts only from plain buyer queries; site: queries are discovery, not a ranking.
            if row["kind"] == "rank" and row["block"] == "organic" and row["rank"].isdigit():
                n = int(row["rank"])
                if e["best"] is None or n < e["best"]: e["best"], e["best_query"] = n, row["query"]
    for e in agg.values():
        # Google sometimes titles a thread with only its subreddit ("r/Bengaluru"); the URL slug carries the real title.
        slug = re.sub(r"[_-]+", " ", e["url"].rstrip("/").rsplit("/", 1)[-1])
        named = brands_named(e["title"] + " " + slug, names)
        e["score"] = ((11 - min(e["best"], 10)) * 5 if e["best"] else 0) + 6 * min(len(e["queries"]), 5) \
            + (10 if e["aio"] else 0) + (6 if e["forum"] else 0) + (15 if cfg.get("brand") in named else 0) \
            + (6 if named and cfg.get("brand") not in named else 0)
        if cfg.get("focus") == "negative" and NEG.search(e["title"]): e["score"] += 12
        e["named_in_title"] = named
    rows = sorted(agg.values(), key=lambda e: -e["score"])
    with open(d / "ranked.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["score", "platform", "google_rank", "rank_query", "queries_seen", "ai_overview", "forum_box", "title", "url"])
        for e in rows:
            w.writerow([e["score"], e["platform"], e["best"] or "", e["best_query"], len(e["queries"]), "y" if e["aio"] else "",
                        "y" if e["forum"] else "", e["title"], e["url"]])
    meta = {e["url"]: {k: (sorted(v) if isinstance(v, set) else v) for k, v in e.items()} for e in rows}
    save(d / "google-meta.json", meta)
    # Brand-first: every thread whose title or URL names the brand is read, even past the cap.
    ours = lambda e: cfg.get("brand") in e["named_in_title"]
    rp = [e["url"] for e in rows if e["platform"] == "reddit"][: a.reddit]
    qp = [e["url"] for e in rows if e["platform"] == "quora"][: a.quora]
    rp += [e["url"] for e in rows if e["platform"] == "reddit" and ours(e) and e["url"] not in rp]
    qp += [e["url"] for e in rows if e["platform"] == "quora" and ours(e) and e["url"] not in qp]
    save(d / "picks.json", rp); save(d / "qpicks.json", qp)
    print(f"{len(agg)} unique threads seen on Google; picked {len(rp)} Reddit and {len(qp)} Quora. See ranked.csv.")


def cmd_scope(a):
    """Add own-site aliases or places to an existing job without re-running init (queue and reads are kept)."""
    d = Path(a.dir).expanduser(); cfg = load(d / "brand.json", None)
    if cfg is None: sys.exit(f"no brand.json in {d}: run init first")
    for n, al in parse_aliases(cfg["brand"], a.aliases).items():
        if n not in in_scope(cfg): sys.exit(f"{n} is not the brand or an --also name: {', '.join(in_scope(cfg))}")
        cur = cfg.setdefault("aliases", {}).setdefault(n, [])
        cur += [x for x in al if x not in cur]
    cfg["place"] = cfg.get("place", []) + [x for x in (a.place or []) if x not in cfg.get("place", [])]
    save(d / "brand.json", cfg)
    print(f"aliases: {cfg['aliases']}\nplace: {cfg['place']}\nRerun drafts/build to apply; picks and reads are kept.")


# ---------------------------------------------------------------- read
def cmd_read(a):
    d = Path(a.dir).expanduser()
    reddit = a.site == "reddit"
    picks = load(d / ("picks.json" if reddit else "qpicks.json"), [])
    store = d / ("threads.json" if reddit else "qthreads.json")
    done = load(store, {}); blocked_in_row = 0
    for u in picks:
        if u in done: continue
        if (d / "STOP").exists(): log(d, "STOP present"); return
        tmp = d / f"read-tmp-{a.site}.json"  # per site, so the Reddit and Quora reads can run at the same time
        if tmp.exists(): tmp.unlink()
        res = ego("reddit_read.mjs" if reddit else "quora_read.mjs", {"url": u, "out": str(tmp), "space": space(d, a.site)}, 120)
        r = load(tmp, None)
        if r is None and CONTROL_RE.search(res):
            save(store, done)
            log(d, f"STOP: a person has control of the browser task space {space(d, a.site)!r}. Ask them to hand it back "
                   "(Ego: Return to agent) or close it, then rerun this command. Nothing was skipped.")
            return
        if r is None:
            log(d, f"read FAIL {u}: {res.strip()[-160:]}"); done[u] = {"error": "read failed"}
        elif r.get("blocked"):
            blocked_in_row += 1; done[u] = {"blocked": True, "seen_at": now()}
            log(d, f"CAPTCHA/block on {u}: skipped (never solve it)")
            if blocked_in_row >= 2:
                save(store, done)
                log(d, f"2 blocks in a row on {a.site}: stopping this site. Wait 30+ min, then rerun to retry skipped threads.")
                return
        else:
            blocked_in_row = 0; done[u] = r
            log(d, f"read ok {u}")
        save(store, done)
        time.sleep(random.uniform(a.min_gap, a.min_gap + 40))
    ok = sum(1 for v in done.values() if "title" in v)
    log(d, f"{a.site}: {ok} threads read, {sum(1 for v in done.values() if v.get('blocked'))} skipped on a block")


def retry_blocked(a):
    d = Path(a.dir).expanduser()
    for name in ("threads.json", "qthreads.json"):
        t = load(d / name, {})
        save(d / name, {k: v for k, v in t.items() if "title" in v})
    print("cleared skipped and failed reads; rerun `read` to retry them")


# ---------------------------------------------------------------- normalise threads
QDATE = re.compile(r"^(\d+\s?(y|mo|w|d|h|m)|\d+ years?|[A-Z][a-z]{2} \d{1,2}(, \d{4})?|Yesterday)$")


def quora_answers(txt):
    L = [l.strip() for l in txt.split("\n")]; ans = []; i = 0; promoted = False
    while i < len(L):
        l = L[i]
        if l.startswith(("Promoted by", "Sponsored by")): promoted = True
        if l == "Follow" and i >= 2 and L[i - 1] == "·" and i + 1 < len(L):
            author = L[i - 2]; j = i + 1; date = ""
            # Quora shows answers to other questions inline ("Related", then that question): not this thread.
            if "Related" in L[max(0, i - 6):i - 2]: promoted = True
            while j < len(L) and j < i + 8:
                x = L[j]
                if x in ("·", ""): j += 1; continue
                if QDATE.match(x): date = x; j += 1; break
                j += 1
            body = []
            while j < len(L) and L[j] not in ("Upvote", "(more)") and not L[j].startswith("… (more)"):
                if L[j] and not L[j].startswith("Originally Answered"): body.append(L[j])
                j += 1
            ups = next((L[k + 1] for k in range(j, min(j + 4, len(L) - 1)) if L[k] == "Upvote" and L[k + 1].isdigit()), "")
            ans.append(dict(author=author, date=date, text=" ".join(body), score=ups, promoted=promoted))
            promoted = False; i = j
        i += 1
    ans = [x for x in ans if not x["promoted"] and not BOT(x["author"]) and len(x["text"]) > 40]
    return ans or quora_answers_signed_out(L)


def BOT(author): return author.strip().lower() in ("bot", "assistant", "quora bot")  # Quora's AI answer is not a person


AD_RE = re.compile(r"^(Sponsored by|Promoted by|Related questions|Related|Advertisement|Learn More|Sign Up|Apply Now)", re.I)


def quora_answers_signed_out(L):
    """Signed-out Quora: each answer is author, optional credential, age, body, 'Continue Reading', then 'Upvote · N'.
    Split on the Upvote lines and read each block backwards from its age line."""
    blocks, cur = [], []
    for l in L:
        if l.startswith("Upvote"):
            blocks.append((cur, l)); cur = []
        else:
            cur.append(l)
    out = []
    for lines, up in blocks:
        lines = [x for x in lines if x and x not in ("·", "Continue Reading", "(more)") and not x.startswith("… (more)") and not re.fullmatch(r"[\d.,]+K?", x)]
        if any(AD_RE.match(x) for x in lines[:3]): continue
        di = next((i for i, x in enumerate(lines) if QDATE.match(x) or re.match(r"^\d+y$|^(Updated )?[A-Z][a-z]{2} \d{1,2}", x)), None)
        if di is None or di == 0: continue
        body = " ".join(x for x in lines[di + 1:] if len(x) > 2)
        if len(body) < 40: continue
        name = lambda x: bool(re.fullmatch(r"(Dr\.? )?([A-Z][\w.'-]*)( [A-Z][\w.'-]*){0,3}", x))
        author = lines[di - 1] if name(lines[di - 1]) else (lines[di - 2] if di >= 2 and name(lines[di - 2]) else lines[di - 1])
        m = re.search(r"(\d[\d.]*K?)", up)
        if BOT(author) or "Bot" in lines[max(0, di - 2):di]: continue
        out.append(dict(author=author, date=lines[di], text=body, score=m.group(1) if m else "", promoted=False))
    return out


REDDIT_BOTS = {"automoderator", "[deleted]", "[removed]"}  # a mod bot's notice is not a top comment


def threads(d):
    out = []
    for u, v in load(d / "threads.json", {}).items():
        if "title" not in v: continue
        date = (v.get("ts") or "")[:10]
        cs = [c for c in v.get("cs", []) if (c.get("t") or "").strip() and c.get("depth") in ("0", 0, None)
              and (c.get("a") or "").lower() not in REDDIT_BOTS and c["t"].strip() not in ("[deleted]", "[removed]")]
        cs.sort(key=lambda c: -int(c.get("s") or 0) if str(c.get("s") or "0").lstrip("-").isdigit() else 0)
        out.append(dict(site="reddit", url=u, title=v["title"], where=v.get("sub", ""), date=date,
                        votes=v.get("score", ""), comments=v.get("cc", ""), body=v.get("body", ""),
                        top=[dict(author=c.get("a"), score=c.get("s"), text=c["t"]) for c in cs[:3]],
                        every=[dict(author=c.get("a"), score=c.get("s"), text=c.get("t") or "") for c in v.get("cs", [])],
                        alltext=v["title"] + " " + v.get("body", "") + " " + " ".join(c.get("t") or "" for c in v.get("cs", []))))
    for u, v in load(d / "qthreads.json", {}).items():
        if "title" not in v: continue
        ans = quora_answers(v.get("txt", ""))
        out.append(dict(site="quora", url=u, title=v["title"], where="Quora", date=ans[0]["date"] if ans else "",
                        votes=ans[0]["score"] if ans else "", comments=str(len(ans)), body="",
                        top=[dict(author=x["author"], score=x["score"], text=x["text"]) for x in ans[:3]],
                        every=[dict(author=x["author"], score=x["score"], text=x["text"]) for x in ans],
                        alltext=v["title"] + " " + (" ".join(x["text"] for x in ans) if ans else v.get("txt", ""))))
    return out


def brands_named(text, names):
    return [n for n in names if n and re.search(rf"\b(?:{npat(n)})\b", text, re.I)
            and (n not in PLACE or re.search(PLACE[n], text, re.I))]


# ---------------------------------------------------------------- drafts
def cmd_drafts(a):
    d = Path(a.dir).expanduser(); cfg = load(d / "brand.json", {}); drafts = load(d / "drafts.json", {})
    names = all_names(cfg)
    todo = {}
    for t in threads(d):
        if t["url"] in drafts: continue
        todo[t["url"]] = dict(title=t["title"], where=t["where"], date=t["date"], brands=brands_named(t["alltext"], names),
                              post=t["body"][:600], top=[x["text"][:300] for x in t["top"]],
                              fill={"topic": "", "intent": "", "why": "", "draft": "", "skip": "",
                                    **({"sentiment": "", "issue": ""} if cfg.get("focus") == "negative" else {}),
                                    **({"about": "one of " + ", ".join(in_scope(cfg))} if cfg.get("also") else {})})
    save(d / "drafts-todo.json", todo)
    print(f"{len(todo)} threads need a drafts.json entry: {{url: {{topic, intent, why, draft}}}} or {{url: {{skip: reason}}}}."
          " Read each thread's text (drafts-todo.json) before writing; the draft must answer what was asked.")


def cmd_draft(a):
    """Write one drafts.json entry from flags, so drafting needs no inline script."""
    d = Path(a.dir).expanduser(); drafts = load(d / "drafts.json", {})
    known = {t["url"] for t in threads(d)}
    if a.url not in known: sys.exit(f"unknown thread {a.url}: copy the URL from drafts-todo.json")
    cfg = load(d / "brand.json", {}); b = cfg["brand"]; about = a.about or b
    if about not in in_scope(cfg): sys.exit(f"draft not saved: --about must be one of {in_scope(cfg)}")
    drafts[a.url] = {"skip": a.skip} if a.skip else {"topic": a.topic, "intent": a.intent, "why": a.why, "draft": a.draft,
                                                     "sentiment": a.sentiment, "issue": a.issue, "about": about}
    if not a.skip and cfg.get("focus") == "negative":
        if not a.sentiment: sys.exit("draft not saved: negative focus needs --sentiment negative|doubt|neutral|positive")
        if a.sentiment in ("negative", "doubt") and not a.issue:
            sys.exit("draft not saved: a negative or doubtful thread needs --issue: what is actually wrong, in one plain sentence")
    if not a.skip and (a.draft.strip() or about == b):  # a thread about another in-scope name may be listed with no draft
        bad = [label for rule, label in DRAFT_RULES if not rule(a.draft.strip(), b)]
        if bad: sys.exit("draft not saved: " + "; ".join(bad))
    save(d / "drafts.json", drafts)
    left = len([u for u in known if u not in drafts])
    print(f"saved; {left} threads still need a draft or a skip")


DRAFT_RULES = [
    (lambda s, b: s.startswith(f"(I work with the {b} team.)"), 'starts "(I work with the <Brand> team.)"'),
    (lambda s, b: "—" not in s and "–" not in s, "no em or en dash"),
    (lambda s, b: "shortlist" not in s.lower(), 'no word "shortlist"'),
    (lambda s, b: 2 <= len(re.findall(r"[.!?](\s|$)", s.split(")", 1)[-1])) <= 4, "2 to 4 sentences after the disclosure"),
]


# ---------------------------------------------------------------- shots
def cmd_shots(a):
    d = Path(a.dir).expanduser(); cfg = load(d / "brand.json", {})
    shots = load(d / "shots.json", None)
    if shots is None:
        names = all_names(cfg)
        ts = threads(d); ts.sort(key=lambda t: (cfg["brand"] not in brands_named(t["alltext"], names)))
        shots = []
        for site in ("reddit", "quora"):
            for i, t in enumerate([t for t in ts if t["site"] == site][: a.per_site], 1):
                keep = "|".join(npat(n) for n in brands_named(t["alltext"], names)) or None
                shots.append(dict(file=f"{site}_{i:02d}_{slug(t['title'])[:40]}.png", url=t["url"], site=site, keep=keep))
        save(d / "shots.json", shots)
    for s in shots:
        p = d / "out" / "screenshots" / s["file"]
        if p.exists(): continue
        res = ego("shot.mjs", dict(s, out=str(p), space=space(d, s["site"])), 120)
        log(d, f"shot {'ok' if p.exists() else 'FAIL'} {s['file']} {'' if p.exists() else res.strip()[-120:]}")
        time.sleep(random.uniform(55, 80))
    print("Open every brand-naming PNG and look at it before you report (signed-in chrome, body below the fold).")


# ---------------------------------------------------------------- build
def cmd_build(a):
    d = Path(a.dir).expanduser(); cfg = load(d / "brand.json", {}); b = cfg["brand"]
    names = all_names(cfg); scope = in_scope(cfg)
    drafts = load(d / "drafts.json", {}); meta = load(d / "google-meta.json", {})
    ts = threads(d); neg = cfg.get("focus") == "negative"; text_of = {t["url"]: t["where"] + " " + t["alltext"] for t in ts}  # a subreddit can name the institution (an own-subreddit alias); counts stay text-only
    isneg = lambda t: drafts.get(t["url"], {}).get("sentiment") in ("negative", "doubt")
    about = lambda t: drafts.get(t["url"], {}).get("about") or b
    old = lambda t: t["site"] == "reddit" and bool(t["date"]) and t["date"] < "2024-01-01"
    old_urls = {t["url"] for t in ts if old(t)}  # too old to reply to: an empty draft is right
    missing = [t["url"] for t in ts if t["url"] not in drafts]
    bad = []
    for u, v in drafts.items():
        if v.get("skip"): continue
        ab = v.get("about") or b
        for rule, label in DRAFT_RULES:
            if (v.get("draft", "").strip() or (ab == b and u not in old_urls)) and not rule(v.get("draft", "").strip(), b): bad.append(f"{u}: {label}")
        for k in ("topic", "intent", "why"):
            if not v.get(k): bad.append(f"{u}: missing {k}")
        if neg and not v.get("sentiment"): bad.append(f"{u}: missing sentiment (negative focus)")
        if neg and v.get("sentiment") in ("negative", "doubt") and not v.get("issue"): bad.append(f"{u}: missing issue")
        # A negative about the brand must name the brand or an alias; a rival with a similar name never counts.
        # A negative is tagged with the institution it is about, and the thread must name that one (or its aliases).
        if neg and v.get("sentiment") in ("negative", "doubt") and not brands_named(text_of.get(u, ""), [ab]):
            bad.append(f"{u}: marked {v['sentiment']} about {ab}, but the thread never names {ab} or its aliases"
                       + (" together with its place" if ab in PLACE else "") + " (a similarly named one is not the same): fix --about, or set --sentiment neutral, or --skip")
    # Drafts are written to each poster: a 5-word phrase in more than 3 drafts is a template, not a reply.
    grams = {}
    for u, v in drafts.items():
        w = re.findall(r"[a-z0-9]+", (v.get("draft") or "").split(")", 1)[-1].lower())
        for g in {" ".join(w[i:i + 5]) for i in range(len(w) - 4)}: grams.setdefault(g, []).append(u)
    for g, us in sorted(grams.items(), key=lambda x: -len(x[1])):
        if len(us) > 3 and not any(g in x for x in bad):
            bad.append(f'"{g}" repeats in {len(us)} drafts: rewrite them to the poster\'s own detail ({", ".join(us[:4])}...)')
    if missing or bad:
        print("BUILD STOPPED. Fix drafts.json:"); [print("  missing:", u) for u in missing]; [print("  ", x) for x in bad]
        sys.exit(1)
    today = datetime.now().strftime("%d %b %Y"); out = d / "out"; files = []
    for site in ("reddit", "quora"):
        allr = [t for t in ts if t["site"] == site]
        kept = [t for t in allr if not drafts[t["url"]].get("skip")]
        skipped = [(t, drafts[t["url"]]["skip"]) for t in allr if drafts[t["url"]].get("skip")]
        # Reddit threads before 2024 are too old to reply to, but one that still ranks is still read by buyers:
        # never drop it silently. A negative one stays in the file as watch-only; the rest go to Left out with their rank.
        for t in [t for t in kept if old(t)]:
            if neg and isneg(t): continue
            m = meta.get(t["url"], {})
            kept.remove(t); skipped.append((t, f"posted {t['date']}, before 2024: too old to reply to"
                                            + (f"; still rank {m['best']} for \"{m['best_query']}\"" if m.get("best") else "")))
        kept.sort(key=lambda t: (not (neg and isneg(t)), scope.index(about(t)) if neg and isneg(t) and about(t) in scope else 0,
                                 b not in brands_named(t["alltext"], names),
                                 (meta.get(t["url"], {}).get("best") or 99)))
        # At most 3 threads that name no brand at all (ours or a rival's): the rest are noise for a brand audit.
        nobrand = [t for t in kept if not brands_named(t["alltext"], names)]
        for t in nobrand[3:]:
            kept.remove(t); skipped.append((t, "names no brand (only the 3 best-ranked of these are kept)"))
        counts = {n: sum(1 for t in kept if brands_named(t["alltext"], [n])) for n in names}
        L = [f"# {site.capitalize()} scan for {b}, {today}", "",
             f"Threads reviewed in total: {len(allr)}", f"Threads in this file: {len(kept)}",
             f"Threads naming {b}: {counts[b]}",
             "Brand counts: " + ", ".join(f"{n} {c}" for n, c in counts.items()), ""]
        if neg:
            for n in scope:
                nn = sum(1 for t in kept if isneg(t) and about(t) == n)
                L += [f"Threads speaking badly or doubtfully of {n}: {nn}" + ("" if nn else
                      f" (none found: no thread we read complains about or doubts {n}; nothing was padded)")]
            L += [""]
        L += [
             "Source: Google results for buyer phrases per topic and city (rank = organic position on a plain query; "
             "site: queries were used only to discover threads). Threads were then read by direct URL, read-only.", ""]
        for i, t in enumerate(kept, 1):
            m = meta.get(t["url"], {}); dr = drafts[t["url"]]
            g = (f"rank {m['best']} for \"{m['best_query']}\"" if m.get("best") else "seen on Google, no organic rank on a buyer query")
            if m.get("aio"): g += "; cited in Google's AI Overview"
            L += [f"## {i}. {t['title']}", "", f"- URL: {t['url']}", f"- Where: {t['where']}", f"- Date: {t['date'] or 'not shown'}",
                  f"- Upvotes and comments: {t['votes'] or '?'} / {t['comments'] or '?'}", f"- Google: {g}",
                  f"- Topic: {dr['topic']}", f"- Intent: {dr['intent']}",
                  f"- Brands named: {', '.join(brands_named(t['alltext'], names)) or 'none'}",
                  f"- {b} named: {'yes' if b in brands_named(t['alltext'], names) else 'no'}"]
            if len(scope) > 1: L += [f"- About: {about(t)}"]
            if neg: L += [f"- Sentiment about {about(t)}: {dr.get('sentiment')}"] + ([f"- What is actually wrong: {dr['issue']}"] if dr.get("issue") else [])
            L += [""]
            if t["body"]: L += ["Post:", "", "> " + t["body"][:400].replace("\n", " "), ""]
            if t["top"]:
                L += ["Top " + ("comments" if site == "reddit" else "answers") + ":", ""]
                L += [f"> {x['author']} ({x['score'] or '?'}): {x['text'][:300].replace(chr(10), ' ')}" for x in t["top"]] + [""]
            # A "named: yes" must show its proof: if the quotes above don't contain the brand, quote where it is.
            shown = t["title"] + " " + t["body"][:400] + " " + " ".join(x["text"][:300] for x in t["top"])
            if brands_named(t["alltext"], [b]) and not brands_named(shown, [b]):
                hit = next((x for x in t.get("every", []) if brands_named(x["text"], [b])), None)
                if hit:
                    k = re.search(rf"\b(?:{npat(b)})\b", hit["text"], re.I).start()
                    L += [f"Where {b} is named:", "", f"> {hit['author']} ({hit['score'] or '?'}): …{hit['text'][max(0, k - 150):k + 150].replace(chr(10), ' ')}…", ""]
            if old(t):
                L += [f"Why it matters: {dr['why']}", "", f"Draft reply: none. Posted {t['date']}, too old to reply to; listed because it still shows on Google.", ""]
            elif dr["draft"].strip():
                L += [f"Why {b} should reply: {dr['why']}", "", "Draft reply:", "", dr["draft"].strip(), ""]
            else:
                L += [f"Why it matters: {dr['why']}", "", f"Draft reply: none. This thread is about {about(t)}, not {b}; listed to watch.", ""]
        if skipped:
            L += ["## Left out", ""] + [f"- {t['title']} ({t['url']}): {why}" for t, why in skipped] + [""]
        raw = load(d / ("threads.json" if site == "reddit" else "qthreads.json"), {})
        notread = [(u, "the site showed a CAPTCHA; skipped, never solved" if v.get("blocked") else "the read failed")
                   for u, v in raw.items() if "title" not in v]
        if notread:
            L += ["## Not read", ""] + [f"- {u}: {why}" for u, why in notread] + [""]
        # Every picked thread is accounted for: in the file, left out with a reason, or not read.
        shown_urls = {t["url"] for t in kept} | {t["url"] for t, _ in skipped} | {u for u, _ in notread}
        lost = [u for u in load(d / ("picks.json" if site == "reddit" else "qpicks.json"), []) if u not in shown_urls]
        if lost:
            print(f"BUILD STOPPED. {len(lost)} picked {site} threads were never read: run audit.py read {d} {site} first.")
            [print("  ", u) for u in lost]; sys.exit(1)
        p = out / f"{site}_{slug(b)}.md"; p.write_text("\n".join(L)); files.append(p)
    z = out / f"{slug(b)}_reddit_quora.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in files: zf.write(p, p.name)
        for p in sorted((out / "screenshots").glob("*.png")): zf.write(p, "screenshots/" + p.name)
        if (d / "ranked.csv").exists(): zf.write(d / "ranked.csv", "google_ranked_threads.csv")
    with zipfile.ZipFile(z) as zf: assert zf.testzip() is None
    dl = Path.home() / "Downloads"
    if dl.is_dir(): shutil.copy2(z, dl / z.name)
    print(f"built {', '.join(p.name for p in files)}; zip {z} (copy in ~/Downloads)")


def main():
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("init"); x.add_argument("dir"); x.add_argument("--brand", required=True); x.add_argument("--site", default="")
    x.add_argument("--topics", nargs="+", required=True); x.add_argument("--cities", nargs="*"); x.add_argument("--competitors", nargs="*")
    x.add_argument("--max-rank", type=int, default=30)
    x.add_argument("--focus", choices=["brand", "negative"], default="brand")
    x.add_argument("--aliases", nargs="*", help="other names from the brand's own site; 'Name=a|b' for an --also name")
    x.add_argument("--also", nargs="*", help="more names in scope (sister brands or institutions), searched and tagged like the brand")
    x.add_argument("--place", nargs="*", help="place names (e.g. a city and its other spelling); an --also name counts only with one"); x.add_argument("--max-discovery", type=int, default=12)
    x = s.add_parser("google"); x.add_argument("dir"); x.add_argument("--hl", default="en"); x.add_argument("--gl", default="in")
    x.add_argument("--min-gap", type=float, default=60)
    x = s.add_parser("pick"); x.add_argument("dir"); x.add_argument("--reddit", type=int, default=20); x.add_argument("--quora", type=int, default=12)
    x.add_argument("--add", nargs="*", help="thread URLs a reviewer checked: appended to the picks, nothing re-scored")
    x = s.add_parser("scope"); x.add_argument("dir"); x.add_argument("--aliases", nargs="*", help="as in init: 'Full Name' or 'Name=a|b'")
    x.add_argument("--place", nargs="*", help="more place names, e.g. a campus locality printed on the institution's own site")
    x = s.add_parser("read"); x.add_argument("dir"); x.add_argument("site", choices=["reddit", "quora"]); x.add_argument("--min-gap", type=float, default=40)
    x = s.add_parser("retry"); x.add_argument("dir")
    x = s.add_parser("drafts"); x.add_argument("dir")
    x = s.add_parser("draft"); x.add_argument("dir"); x.add_argument("url"); x.add_argument("--topic", default="")
    x.add_argument("--intent", default=""); x.add_argument("--why", default=""); x.add_argument("--draft", default=""); x.add_argument("--skip", default="")
    x.add_argument("--sentiment", choices=["", "negative", "doubt", "neutral", "positive"], default="")
    x.add_argument("--about", default="", help="which in-scope name the thread is about (default: the brand)")
    x.add_argument("--issue", default="")
    x = s.add_parser("shots"); x.add_argument("dir"); x.add_argument("--per-site", type=int, default=5)
    x = s.add_parser("build"); x.add_argument("dir")
    a = p.parse_args()
    cfg = load(Path(a.dir).expanduser() / "brand.json", {})
    al = cfg.get("aliases") or {}
    ALIAS.update({cfg["brand"]: al} if isinstance(al, list) else al)  # list = older brand.json
    if cfg.get("place"):
        PLACE.update({n: "|".join(rf"\b{re.escape(p)}\b" for p in cfg["place"]) for n in cfg.get("also", [])})
    {"init": cmd_init, "google": cmd_google, "pick": cmd_pick, "scope": cmd_scope, "read": cmd_read, "retry": retry_blocked,
     "drafts": cmd_drafts, "draft": cmd_draft, "shots": cmd_shots, "build": cmd_build}[a.cmd](a)


if __name__ == "__main__":
    main()

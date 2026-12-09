#!/usr/bin/env python3
"""Google listing details via DataForSEO. Usage: gbp_dfs.py <input.jsonl> <mode> [limit]

Input rows: {"id", "cid", "city"} (or {"id", "keyword": "place_id:<id>"} to resolve a place ID the locator shares).
Modes: probe (1 info call + 1 review task; read the real cost first), info (my_business_info for every row),
post (review tasks, newest 10), collect (poll and fetch, free), build (write data/gbp-dfs.jsonl, merged by id).
Env: AUDIT_DIR, DFS_CAP (default 0.85, shared with dfs.py through the same spend ledger), DFS_LOGIN/DFS_PASSWORD,
DFS_LOCATION (default India), AUDIT_DATE (YYYY-MM-DD, the day review ages are measured from; default today).
Every billed call is appended to data/dfs-spend.jsonl."""
import os, sys, json, time, base64, urllib.request, csv, datetime, statistics
BASE = "https://api.dataforseo.com"
D = os.path.join(os.path.expanduser(os.environ.get("AUDIT_DIR") or sys.exit("STOP: set AUDIT_DIR")), "data")
AUTH = "Basic " + base64.b64encode(f"{os.environ['DFS_LOGIN']}:{os.environ['DFS_PASSWORD']}".encode()).decode()
LOC = {"location_name": os.environ.get("DFS_LOCATION", "India"), "language_name": "English"}

CAP = float(os.environ.get("DFS_CAP", "0.85"))  # shared with dfs.py; the whole audit is usually capped at $1

def spent():
    f = f"{D}/dfs-spend.jsonl"
    return sum((json.loads(l).get("cost") or 0) for l in open(f) if l.strip()) if os.path.exists(f) else 0.0

def call(path, payload=None):
    # billed endpoints only (task_get and tasks_ready are free); refuse before passing the cap
    if payload is not None and spent() + 0.02 > CAP:
        sys.exit(f"STOP: spend {spent():.4f} + 0.02 would pass cap {CAP}")
    req = urllib.request.Request(BASE + path, data=json.dumps(payload).encode() if payload is not None else None,
                                 headers={"Authorization": AUTH, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)

def spend(endpoint, keyword, resp):
    with open(f"{D}/dfs-spend.jsonl", "a") as f:
        f.write(json.dumps({"endpoint": endpoint, "keyword": keyword, "cost": resp.get("cost"), "status": resp.get("status_code")}) + "\n")

def rows(p): return [json.loads(l) for l in open(p) if l.strip()]
def rawp(kind, id_): return f"{D}/gbp-dfs-raw/{kind}-{id_}.json"

def info(r):
    ep = "/v3/business_data/google/my_business_info/live"
    kw = r.get("keyword") or f"cid:{r['cid']}"  # place_id:... lookups for shared locator IDs
    resp = call(ep, [{"keyword": kw, **LOC}])
    spend(ep, f"{kw} ({r['id']})", resp)
    json.dump(resp, open(rawp("info", r["id"]), "w"))
    return resp

def post(rs):
    ep = "/v3/business_data/google/reviews/task_post"
    resp = call(ep, [{"keyword": f"cid:{r['cid']}", "sort_by": "newest", "depth": 10, "tag": r["id"], **LOC} for r in rs])
    spend(ep, f"batch of {len(rs)}", resp)
    json.dump(resp, open(f"{D}/gbp-dfs-raw/post-{rs[0]['id']}.json", "w"))
    return resp

if __name__ == "__main__":
    inp, mode = sys.argv[1], sys.argv[2]
    rs = rows(inp)
    os.makedirs(f"{D}/gbp-dfs-raw", exist_ok=True)
    if mode == "probe":
        r = info(rs[0]); print("info cost", r.get("cost"), r["tasks"][0]["status_code"], r["tasks"][0]["status_message"])
        p = post(rs[:1]); print("post cost", p.get("cost"), p["tasks"][0]["status_code"], p["tasks"][0]["status_message"])
    elif mode == "info":
        for r in rs[:int(sys.argv[3]) if len(sys.argv) > 3 else None]:
            if os.path.exists(rawp("info", r["id"])): continue
            x = info(r); it = (x["tasks"][0].get("result") or [{}])[0].get("items") or [{}]
            print(r["id"], x.get("cost"), x["tasks"][0]["status_code"], it[0].get("title"), it[0].get("category"), it[0].get("rating"), flush=True)
    elif mode == "post":
        p = post(rs); print(p.get("cost"), len(p["tasks"]), set(t["status_code"] for t in p["tasks"]))
    elif mode == "collect":
        # map our id -> task id from the post responses
        ids = {}
        for fn in os.listdir(f"{D}/gbp-dfs-raw"):
            if fn.startswith("post-"):
                for t in json.load(open(f"{D}/gbp-dfs-raw/{fn}"))["tasks"]:
                    if t["status_code"] == 20100: ids[(t["data"].get("tag"))] = t["id"]
        deadline = time.time() + 20 * 60
        while time.time() < deadline:
            todo = {k: v for k, v in ids.items() if not os.path.exists(rawp("rev", k))}
            if not todo: break
            ready = call("/v3/business_data/google/reviews/tasks_ready")
            rdy = {x["id"] for t in ready["tasks"] for x in (t.get("result") or [])}
            for k, tid in todo.items():
                if tid in rdy:
                    json.dump(call(f"/v3/business_data/google/reviews/task_get/{tid}"), open(rawp("rev", k), "w"))
            print(time.strftime("%H:%M:%S"), "fetched", sum(os.path.exists(rawp("rev", k)) for k in ids), "/", len(ids), flush=True)
            if any(not os.path.exists(rawp("rev", k)) for k in ids): time.sleep(60)
    elif mode == "build":
        today = datetime.date.fromisoformat(os.environ["AUDIT_DATE"]) if os.environ.get("AUDIT_DATE") else datetime.date.today()
        out = []
        for r in rs:
            o = {"id": r["id"], "cid": r["cid"], "city": r["city"]}
            try:
                it = json.load(open(rawp("info", r["id"])))["tasks"][0]["result"][0]["items"][0]
                if not it.get("address") and not it.get("rating") and not it.get("phone"):
                    o["error"] = "info call returned an empty/mis-parsed listing"; o["info_raw_title"] = it.get("title")
                else:
                    rt = it.get("rating") or {}
                    wt = it.get("work_time")
                    o.update(title=it.get("title"), category=it.get("category"), additional_categories=it.get("additional_categories"),
                             rating=rt.get("value"), votes_count=rt.get("votes_count"), total_photos=it.get("total_photos"),
                             is_claimed=it.get("is_claimed"), attributes=(it.get("attributes") or {}).get("available_attributes"),
                             work_time_present=bool(wt), work_time=wt, place_id=it.get("place_id"), address=it.get("address"), phone=it.get("phone"), website=it.get("url"), domain=it.get("domain"),
                             people_also_search=[p.get("title") for p in (it.get("people_also_search") or [])] or None,
                             place_topics=it.get("place_topics"))
            except Exception as e:
                o["error"] = f"info: {e!r}"
            try:
                rv = json.load(open(rawp("rev", r["id"])))["tasks"][0]
                items = (rv.get("result") or [{}])[0].get("items") or []
                if rv["status_code"] != 20000 or not items:
                    o["reviews_error"] = f"{rv['status_code']} {rv['status_message']}; {len(items)} items"
                else:
                    ts = [datetime.datetime.fromisoformat(i["timestamp"].replace(" +00:00", "+00:00")).date() for i in items if i.get("timestamp")]
                    newest = max(ts)
                    low = [i for i in items if (i.get("rating") or {}).get("value") in (1, 2)]
                    o.update(newest_review_date=newest.isoformat(), newest_review_age_days=(today - newest).days,
                             reviews_fetched=len(items), reviews_with_owner_reply=sum(bool(i.get("owner_answer")) for i in items),
                             reviews_low_star=len(low), reviews_low_star_with_reply=sum(bool(i.get("owner_answer")) for i in low))
            except Exception as e:
                o["reviews_error"] = f"{e!r}"
            out.append(o)
        # merge by id: rows built now replace the same id, every other old row is kept (a plain overwrite once lost rows)
        old = {o["id"]: o for o in rows(f"{D}/gbp-dfs.jsonl")} if os.path.exists(f"{D}/gbp-dfs.jsonl") else {}
        for o in out: old[o["id"]] = o
        with open(f"{D}/gbp-dfs.jsonl", "w") as f:
            for o in old.values(): f.write(json.dumps(o) + "\n")
        print(len(out), "built;", len(old), "lines total")

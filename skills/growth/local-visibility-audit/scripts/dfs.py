#!/usr/bin/env python3
"""DataForSEO calls with a hard spend cap. Import it from the audit's own SERP and AI scripts:

    import dfs
    d = dfs.call("/v3/serp/google/maps/live/advanced", {...}, dfs.raw("serp", "maps-<city>-<kw>.json"), label, est=0.002)

Env: AUDIT_DIR (the audit folder), DFS_CAP (US$ for this lane, default 0.85), DFS_LOGIN / DFS_PASSWORD (passed
process to process from the secret store; never printed or written). Every billed call is appended to
<AUDIT_DIR>/data/dfs-spend.jsonl with its real `cost`; a call that would pass the cap is refused. A result already
saved at rawpath is reused, so a rerun never pays twice; only successful results are saved (errors are unbilled).
"""
import base64
import json
import os
import sys
import urllib.error
import urllib.request

ROOT = os.path.join(os.path.expanduser(os.environ.get("AUDIT_DIR") or sys.exit("STOP: set AUDIT_DIR")), "data")
LEDGER = os.path.join(ROOT, "dfs-spend.jsonl")
CAP = float(os.environ.get("DFS_CAP", "0.85"))
if not os.environ.get("DFS_LOGIN") or not os.environ.get("DFS_PASSWORD"):
    sys.exit("STOP: DFS_LOGIN / DFS_PASSWORD not set; no call made")
AUTH = base64.b64encode(f"{os.environ['DFS_LOGIN']}:{os.environ['DFS_PASSWORD']}".encode()).decode()
LAST_COST = {}


def total():
    if not os.path.exists(LEDGER):
        return 0.0
    return sum(json.loads(l).get("cost") or 0 for l in open(LEDGER) if l.strip())


def raw(*parts):
    path = os.path.join(ROOT, *parts)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    return path


def call(endpoint, payload, rawpath, label, est):
    """One billed call at most per rawpath. Refuses if total + estimate would pass the cap."""
    if os.path.exists(rawpath):
        return json.load(open(rawpath))
    est = max(est, LAST_COST.get(endpoint, 0))
    if total() + est > CAP + 1e-9:
        print(f"STOP: total {total():.4f} + est {est} would pass cap {CAP}; skipping {label}")
        return None
    req = urllib.request.Request("https://api.dataforseo.com" + endpoint, data=json.dumps([payload]).encode(),
                                 headers={"Authorization": "Basic " + AUTH, "Content-Type": "application/json"})
    try:
        body = urllib.request.urlopen(req, timeout=180).read()
    except urllib.error.HTTPError as e:
        body = e.read()
    d = json.loads(body)
    cost = d.get("cost", 0) or 0
    with open(LEDGER, "a") as f:
        f.write(json.dumps({"endpoint": endpoint, "keyword": label, "cost": cost, "status": d.get("status_code")}) + "\n")
    LAST_COST[endpoint] = cost
    t = (d.get("tasks") or [{}])[0]
    if d.get("status_code") == 20000 and t.get("status_code") == 20000:
        json.dump(d, open(rawpath, "w"))
    print(f"{label}: cost={cost} task_status={t.get('status_code')} {t.get('status_message')} total={total():.4f}")
    return d

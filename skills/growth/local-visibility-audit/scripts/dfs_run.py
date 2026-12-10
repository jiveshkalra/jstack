#!/usr/bin/env python3
"""The one way an agent runs a DataForSEO step. It loads the login from a private env file into the child process
only, so the values never enter the agent's shell, chat or files, and it enforces the per-audit cap.

    python3 dfs_run.py check <audit-dir>                 # free: proves the login works, prints balance and spend
    python3 dfs_run.py <audit-dir> <script.py> [args]    # runs one billed step under the cap

Env file: $DFS_ENV_FILE or ~/.config/dataforseo/audit.env, mode 600, plain KEY=value lines (no quotes needed):
    DFS_LOGIN=...
    DFS_PASSWORD=...
    DFS_CAP=1.00
A step may be gbp_dfs.py, or an audit script that does `import dfs` and holds no DataForSEO URL or login of its own,
so every billed call goes through dfs.py's ledger (<audit-dir>/data/dfs-spend.jsonl) and its cap check."""
import base64
import json
import os
import stat
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.expanduser(os.environ.get("DFS_ENV_FILE", "~/.config/dataforseo/audit.env"))
CAP_MAX = 1.00  # US$ per audit; the env file can lower it, never raise it


def stop(msg):
    sys.exit(f"STOP: {msg}")


def load_env():
    if not os.path.isfile(ENV_FILE):
        stop(f"{ENV_FILE} is missing. The account owner creates it on this machine; never paste a login in chat.")
    if stat.S_IMODE(os.stat(ENV_FILE).st_mode) & 0o077:
        stop(f"{ENV_FILE} is readable by others; run: chmod 600 {ENV_FILE}")
    env = {}
    for line in open(ENV_FILE):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    missing = [k for k in ("DFS_LOGIN", "DFS_PASSWORD", "DFS_CAP") if not env.get(k)]
    if missing:
        stop(f"{ENV_FILE} lacks {', '.join(missing)}")
    try:
        cap = float(env["DFS_CAP"])
    except ValueError:
        stop("DFS_CAP must be a number of US dollars, like 1.00")
    if not 0 < cap <= CAP_MAX:
        stop(f"DFS_CAP {cap} is outside (0, {CAP_MAX}]; the per-audit cap is ${CAP_MAX:.2f}")
    return env


def spent(audit_dir):
    led = os.path.join(audit_dir, "data", "dfs-spend.jsonl")
    if not os.path.exists(led):
        return 0.0
    return sum(json.loads(l).get("cost") or 0 for l in open(led) if l.strip())


def check(audit_dir):
    env = load_env()
    auth = base64.b64encode(f"{env['DFS_LOGIN']}:{env['DFS_PASSWORD']}".encode()).decode()
    req = urllib.request.Request("https://api.dataforseo.com/v3/appendix/user_data",
                                 headers={"Authorization": "Basic " + auth})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        stop(f"DataForSEO refused the login (HTTP {e.code}); fix the env file, don't retry in a loop")
    t = (d.get("tasks") or [{}])[0]
    if d.get("status_code") != 20000 or t.get("status_code") != 20000:
        stop(f"DataForSEO said {t.get('status_code') or d.get('status_code')}: {t.get('status_message') or d.get('status_message')}")
    money = ((t.get("result") or [{}])[0].get("money") or {})
    print(f"OK: DataForSEO login works. Account balance ${money.get('balance', '?')}. "
          f"Cap per audit ${float(env['DFS_CAP']):.2f}; spent in this audit ${spent(audit_dir):.4f}.")


def allowed(script):
    name = os.path.basename(script)
    if os.path.abspath(script) == os.path.join(HERE, "gbp_dfs.py"):
        return True
    if name in ("gbp_dfs.py", "dfs.py") or not name.endswith(".py") or not os.path.isfile(script):
        return False
    src = open(script).read()
    return "import dfs" in src and not any(s in src for s in ("dataforseo.com", "DFS_LOGIN", "DFS_PASSWORD"))


def main(argv):
    if len(argv) == 2 and argv[0] == "check":
        return check(os.path.abspath(os.path.expanduser(argv[1])))
    if len(argv) < 2:
        stop(__doc__.split("\n\n")[1])
    audit_dir = os.path.abspath(os.path.expanduser(argv[0]))
    script = os.path.abspath(argv[1])
    if not os.path.isdir(audit_dir):
        stop(f"audit folder {audit_dir} does not exist")
    if not allowed(script):
        stop(f"{argv[1]} is not a capped step. Use {HERE}/gbp_dfs.py, or a script that does `import dfs` "
             "and calls dfs.call(...) with no DataForSEO URL or login of its own.")
    env = load_env()
    if spent(audit_dir) >= float(env["DFS_CAP"]):
        stop(f"this audit has spent ${spent(audit_dir):.4f}, at its ${float(env['DFS_CAP']):.2f} cap")
    child = {**os.environ, **env, "AUDIT_DIR": audit_dir,
             "PYTHONPATH": HERE + os.pathsep + os.environ.get("PYTHONPATH", "")}
    os.execve(sys.executable, [sys.executable, script, *argv[2:]], child)


if __name__ == "__main__":
    main(sys.argv[1:])

#!/usr/bin/env python3
"""PreToolUse (T3 Code thread send): no follow-ups to a cold thread. T3 Code only.

A thread idle for about an hour has lost its prompt cache, so a normal follow-up re-reads its whole
history at full price. This reads the thread's real state with the `t3` CLI and, when it has been
idle longer than COLD_MINUTES, blocks a send that keeps the old context. A running thread, a
`freshContext: true` send, or a thread whose state cannot be read is allowed.

Threads on another machine: set T3_SSH_HOSTS to a JSON map of T3 environment id to ssh host, for
example {"<environment-id>": "my-server"}. Without it, only threads on this machine are checked.
"""
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

COLD_MINUTES = 55  # the prompt cache lives about 60 minutes
T3 = next((p for p in map(os.path.expanduser, ("~/.t3/bin/t3", "~/.local/bin/t3")) if os.path.exists(p)), "t3")
SSH_HOSTS = json.loads(os.environ.get("T3_SSH_HOSTS") or "{}")


def local_env_id():
    try:
        with open(os.path.expanduser("~/.t3/userdata/environment-id")) as f:
            return f.read().strip()
    except OSError:
        return ""


def thread_state(thread_id, env_id):
    show = ["thread", "show", thread_id, "--json", "--messages", "1"]
    if env_id and env_id != local_env_id():
        host = SSH_HOSTS.get(env_id)
        if not host:
            return None
        argv = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=4", host,
                "$HOME/.local/bin/t3 " + " ".join(f"'{a}'" for a in show)]
    else:
        argv = [T3] + show
    out = subprocess.run(argv, capture_output=True, text=True, timeout=8).stdout
    start = out.find('{"thread"')  # the CLI may print a warning before the JSON
    return json.loads(out[start:]).get("thread") if start >= 0 else None


def idle_minutes(thread):
    if thread.get("status") == "running" or thread.get("activeRunId"):
        return 0.0
    stamp = thread.get("updatedAt")
    if not stamp:
        return None
    then = datetime.strptime(stamp[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
    return (time.time() - then.timestamp()) / 60


def main():
    data = json.load(sys.stdin)
    inp = data.get("tool_input") or {}
    if not data.get("tool_name", "").endswith("t3_thread_send") or inp.get("freshContext"):
        return
    thread = thread_state(inp.get("threadId", ""), inp.get("environmentId", ""))
    idle = idle_minutes(thread) if thread else None
    if idle is None or idle <= COLD_MINUTES:
        return
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": (
            f"'{thread.get('title', 'This thread')}' has been idle {idle:.0f} min, so its prompt cache is "
            "gone and a normal send re-reads its whole history at full price. Resend with "
            "`freshContext: true` and a short handoff in the message: the goal, what is done (PRs, "
            "files, report paths), decisions made, and the next step."),
    }}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.exit(0)  # a broken hook must never break the session

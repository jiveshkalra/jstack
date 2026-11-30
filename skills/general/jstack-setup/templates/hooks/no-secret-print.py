#!/usr/bin/env python3
"""PreToolUse (Bash): stop commands that would print a secret into the agent's context.

Once a key is in a transcript it is in logs and caches you don't control. The agent can still use
secrets (a script that reads .env is fine); it just shouldn't read them.
"""
import json
import re
import sys

SECRET_NAME = r"[A-Z0-9_]*(KEY|TOKEN|SECRET|PASSWORD|PASSWD|CREDENTIAL)[A-Z0-9_]*"
CHECKS = [
    (re.compile(r"\b(cat|less|more|head|tail|bat|sed|awk)\b[^|;&]*\.env(\.[\w.-]+)?\b"
                r"|\b(grep|rg)\b(?![^|;&]*\s-[a-zA-Z]*[cql]\b)[^|;&]*\.env(\.[\w.-]+)?\b"),
     "Reading .env files prints secrets into the transcript. Check a key exists without its value: "
     "`grep -c '^NAME=' .env`."),
    (re.compile(r"(^|[|;&]\s*)(printenv|env|export\s+-p|set)\s*($|[|;&])"),
     "Printing the whole environment exposes secrets. Check one name: `[ -n \"$NAME\" ] && echo set`."),
    (re.compile(r"\becho\b[^|;&]*\$\{?" + SECRET_NAME),
     "Echoing a secret prints it. Check it is set instead: `[ -n \"$NAME\" ] && echo set`."),
    (re.compile(r"\b(cat|less|head|tail)\b[^|;&]*(\.pem|id_rsa|id_ed25519|credentials\.json|\.npmrc|\.netrc)\b"),
     "That file holds credentials. Don't read it; ask the user if you need to know what it contains."),
]


def main():
    cmd = (json.load(sys.stdin).get("tool_input") or {}).get("command", "")
    for pattern, reason in CHECKS:
        if pattern.search(cmd):
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                                     "permissionDecision": "deny",
                                                     "permissionDecisionReason": reason}}))
            return


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.exit(0)

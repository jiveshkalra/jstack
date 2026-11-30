#!/usr/bin/env python3
"""PreToolUse (Write|Edit|MultiEdit): files only a human edits.

Edit PROTECTED for your setup. Your charter is the classic one: agents read it and propose changes
in chat, never edit it.
"""
import fnmatch
import json
import os
import sys

PROTECTED = [
    "~/.claude/charter.md",
    "*/.env", "*/.env.*",
    "*.pem", "*/id_rsa*", "*/id_ed25519*",
    "*/.git/*",
]


def main():
    data = json.load(sys.stdin)
    path = (data.get("tool_input") or {}).get("file_path", "")
    full = os.path.realpath(os.path.expanduser(path))
    for pattern in PROTECTED:
        pat = os.path.expanduser(pattern)
        if fnmatch.fnmatch(full, pat) or fnmatch.fnmatch(path, pat):
            reason = (f"{path} is protected: only the user edits it. Propose the change in chat instead.")
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                                     "permissionDecision": "deny",
                                                     "permissionDecisionReason": reason}}))
            return


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.exit(0)

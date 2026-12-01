#!/usr/bin/env python3
"""PreToolUse (Bash): no AI credit lines in commits or pull requests. Optional.

Turn this on only if you want commits and PRs to show you as the only author. Setting
`"attribution": {"commit": "", "pr": ""}` in settings.json stops Claude Code adding the lines; this
hook catches an agent typing them by hand. Checks the command text and any message or body file it
passes.
"""
import json
import re
import shlex
import sys
from pathlib import Path

REASON = ("Remove the AI credit: no co-author trailer naming Claude and no \"Generated with Claude "
          "Code\" line in commit messages, PR titles, bodies or comments. Rerun the same command without them.")
CREDIT = re.compile(r"co-authored-by:\s*claude|generated with \[?claude code|created with claude[^\n]*claude code"
                    r"|claude\.com/claude-code|noreply@anthropic\.com", re.I)
WRITES_TEXT = re.compile(r"\bgit\b[^|;&\n]*\b(commit|merge|tag|notes)\b"
                         r"|\bgh\s+(pr|issue)\s+(create|edit|comment|merge|review)\b|\bgh\s+api\b")
FILE_FLAGS = {"-F", "--file", "--body-file", "-t", "--template"}


def deny():
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": "deny",
                                             "permissionDecisionReason": REASON}}))
    sys.exit(0)


def message_files(words):
    for i, w in enumerate(words):
        if w in FILE_FLAGS and i + 1 < len(words):
            yield words[i + 1]
        elif "=" in w and w.split("=", 1)[0] in FILE_FLAGS:
            yield w.split("=", 1)[1]


def main():
    data = json.load(sys.stdin)
    cmd = (data.get("tool_input") or {}).get("command") or ""
    if not WRITES_TEXT.search(cmd):
        return
    if CREDIT.search(cmd):
        deny()
    try:
        words = shlex.split(cmd)
    except ValueError:
        return
    cwd = Path(data.get("cwd") or ".")
    for raw in message_files(words):
        if raw == "-":
            continue
        p = Path(raw).expanduser()
        p = p if p.is_absolute() else cwd / p
        if p.is_file() and p.stat().st_size < 1_000_000 and CREDIT.search(p.read_text(errors="ignore")):
            deny()


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        sys.exit(0)  # a broken hook must never break the session

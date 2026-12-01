#!/usr/bin/env python3
"""PreToolUse (Write|Edit|MultiEdit and Bash): files only a human edits.

Edit PROTECTED for your setup. Your charter is the classic one: agents read it and propose changes
in chat, never edit it. Shell commands count too when they write to a protected file: a redirect
(`>`, `>>`), `tee`, `sed -i`, or `mv`, `cp`, `rm`, `trash`, `truncate`, `chmod` naming it. Reading
(`cat`, `grep`, copying it elsewhere) stays allowed. An accident guard, not a sandbox.
"""
import fnmatch
import json
import os
import re
import shlex
import sys

PROTECTED = [
    "~/.claude/charter.md",
    "*/.env", "*/.env.*",
    "*.pem", "*/id_rsa*", "*/id_ed25519*",
    "*/.git/*",
]
WRITERS = {"tee", "mv", "rm", "trash", "truncate", "chmod", "chown", "touch", "ln", "unlink", "shred"}
DEST_ONLY = {"cp", "install", "rsync", "scp"}  # only the last argument is written


def protected(path, cwd):
    if not path or path.startswith("-"):
        return False
    full = os.path.realpath(os.path.join(cwd, os.path.expanduser(path)))
    return any(fnmatch.fnmatch(full, os.path.expanduser(p)) or fnmatch.fnmatch(path, os.path.expanduser(p))
               for p in PROTECTED)


def deny(path):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": "deny",
                                             "permissionDecisionReason":
                                                 f"{path} is protected: only the user edits it. Propose the change in chat instead."}}))
    sys.exit(0)


def written_paths(cmd):
    """Paths a shell command writes to: redirect targets, plus the file arguments of writing tools."""
    for target in re.findall(r"(?<![0-9&<])>>?\s*([^\s;&|]+)", cmd):
        yield target.strip("'\"")
    for part in re.split(r"&&|\|\||;|\||\n", cmd):
        try:
            words = shlex.split(part)
        except ValueError:
            continue
        while words and (words[0] in {"sudo", "env", "command"} or "=" in words[0]):
            words = words[1:]
        if not words:
            continue
        head, args = os.path.basename(words[0]), [a for a in words[1:] if not a.startswith("-")]
        if head in WRITERS:
            yield from args
        elif head in DEST_ONLY and args:
            yield args[-1]
        elif head in ("sed", "perl") and any(a.startswith("-i") or a == "--in-place" for a in words[1:]):
            yield from args[1:]  # args[0] is the script


def main():
    data = json.load(sys.stdin)
    inp, cwd = data.get("tool_input") or {}, data.get("cwd") or os.getcwd()
    if data.get("tool_name") == "Bash":
        for path in written_paths(inp.get("command", "")):
            if protected(path, cwd):
                deny(path)
        return
    path = inp.get("file_path") or inp.get("notebook_path") or ""
    if protected(path, cwd):
        deny(path)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        sys.exit(0)  # a broken hook must never break the session

#!/usr/bin/env python3
"""PreToolUse (Bash): block commands that destroy work for good. Each block says what to do instead.

Checks each simple command (split on ; && || |), not the raw text, so a commit message that merely
mentions `rm -rf` passes. Not a sandbox: it catches the common accidents, nothing more.
"""
import json
import os
import re
import shlex
import sys

TRASH = ("Deleting for good is blocked. Move it to the trash instead (macOS: `trash <path>`, Linux: "
         "`gio trash <path>`), after looking at it.")
RULES = [
    # (test on the word list, message naming the fix)
    (lambda w: w[0] == "rm" and any(re.fullmatch(r"-[a-zA-Z]*[rR][a-zA-Z]*", a) or a == "--recursive" for a in w[1:]),
     TRASH),
    (lambda w: w[0] == "rm" and any(a in {"/", "~", "*", ".", ".."} or a.startswith(("/*", "~/")) and a.endswith("*") for a in w[1:]),
     TRASH),
    (lambda w: w[0] == "find" and ("-delete" in w or any(a in {"-exec", "-execdir", "-ok"} and i + 1 < len(w) and os.path.basename(w[i + 1]) in {"rm", "shred"} for i, a in enumerate(w))),
     "`find … -delete` / `-exec rm` is blocked. Run the find without it, look at the list, then trash those paths."),
    (lambda w: w[0] == "xargs" and any(os.path.basename(a) in {"rm", "shred"} for a in w[1:]),
     "`xargs rm` is blocked. Look at the list first, then `xargs trash` (or `gio trash`)."),
    (lambda w: w[:2] == ["git", "push"] and any(a.startswith("--force") or re.fullmatch(r"-[a-zA-Z]*f[a-zA-Z]*", a) or a.startswith("+") for a in w[2:]),
     "Force-push is blocked: it can overwrite other people's commits. Push a new commit or `git revert`."),
    (lambda w: w[:2] == ["git", "reset"] and "--hard" in w,
     "`git reset --hard` is blocked: it deletes uncommitted work. Use `git stash` or `git restore <file>`."),
    (lambda w: w[:2] == ["git", "clean"],
     "`git clean` is blocked. Check `git status` and trash the specific files instead."),
    (lambda w: w[:2] == ["git", "branch"] and "-D" in w,
     "Force-deleting a branch is blocked. Use `git branch -d` (it refuses an unmerged branch)."),
    (lambda w: w[0] in {"mkfs", "dd", "diskutil", "shred"},
     "Disk-level commands are blocked. Ask the user to run this themselves."),
]
SQL = re.compile(r"\b(drop\s+(table|database|schema)|truncate\s+table)\b", re.I)
PIPE_TO_SHELL = re.compile(r"\b(curl|wget)\b[^|]*\|\s*(sudo\s+)?(ba|z)?sh\b")


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": "deny",
                                             "permissionDecisionReason": reason}}))
    sys.exit(0)


def simple_commands(cmd):
    for part in re.split(r"&&|\|\||;|\||\n", cmd):
        try:
            words = shlex.split(part)
        except ValueError:
            words = part.split()
        while words and (words[0] in {"sudo", "env", "command", "exec", "nohup", "time", "nice"} or "=" in words[0]):
            words = words[1:]
        if not words:
            continue
        words[0] = os.path.basename(words[0])  # /bin/rm is still rm
        if words[0] in {"sh", "bash", "zsh"} and "-c" in words:  # bash -c "rm -rf x"
            i = words.index("-c")
            if i + 1 < len(words):
                yield from simple_commands(words[i + 1])
            continue
        yield words


def main():
    data = json.load(sys.stdin)
    cmd = (data.get("tool_input") or {}).get("command", "")
    if PIPE_TO_SHELL.search(cmd):
        deny("Piping a download into a shell is blocked. Save it, read it, then run it.")
    if SQL.search(cmd):
        deny("Dropping or truncating tables is blocked. Ask the user; take a backup first.")
    for words in simple_commands(cmd):
        for test, reason in RULES:
            if test(words):
                deny(reason)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.exit(0)  # a broken hook must never break the session

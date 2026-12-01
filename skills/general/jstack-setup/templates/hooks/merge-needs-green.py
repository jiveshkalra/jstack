#!/usr/bin/env python3
"""PreToolUse (Bash): a pull request merges only when its checks are green.

Runs `gh pr checks` for the PR a `gh pr merge` names and blocks the merge while any check is failing
or still running. `--admin` is always blocked: it skips required checks. A repository with no checks
at all is allowed. If you have your own merge script, change REASON to name it and block
`gh pr merge` outright.

A check that never started does not appear at all, so a PR whose CI never ran can look green. Put
the checks that must have run in REQUIRED_CHECKS (for example ["ci"]) and a missing one blocks too.
"""
import json
import os
import re
import shlex
import subprocess
import sys

REASON = ("Merging is blocked until every check on the PR is green. Fix or wait for the failing or "
          "pending checks (`gh pr checks <PR>`), then merge. Never use `--admin` to skip them.")
REQUIRED_CHECKS = []  # check names that must be present and passing, e.g. ["ci"]
VALUE_FLAGS = {"-R", "--repo", "-t", "--subject", "-b", "--body", "-F", "--body-file",
               "-A", "--author-email", "--match-head-commit"}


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
        while words and (words[0] in {"sudo", "env", "command", "exec", "nohup", "time"} or "=" in words[0]):
            words = words[1:]
        if words:
            words[0] = os.path.basename(words[0])
            yield words


def merge_args(words):
    """The arguments of `gh pr merge ...`, or None if this is not a merge."""
    if words[0] != "gh":
        return None
    for i in range(1, len(words) - 1):
        if words[i:i + 2] == ["pr", "merge"]:
            return words[1:i] + words[i + 2:]
    return None


def checks_command(args):
    """`gh pr checks [<pr>] [--repo X]` for the same PR the merge names."""
    cmd, pr, i = ["gh", "pr", "checks"], None, 0
    while i < len(args):
        a = args[i]
        if a in ("-R", "--repo") and i + 1 < len(args):
            cmd += [a, args[i + 1]]
        elif a.startswith("--repo="):
            cmd.append(a)
        elif a in VALUE_FLAGS:
            i += 1  # skip the flag's value
        elif not a.startswith("-") and pr is None:
            pr = a  # the PR number, URL or branch
        i += 1 if a not in ("-R", "--repo") else 2
    return cmd + ([pr] if pr else [])


def main():
    data = json.load(sys.stdin)
    cmd = (data.get("tool_input") or {}).get("command", "")
    if "merge" not in cmd:
        return
    for words in simple_commands(cmd):
        args = merge_args(words)
        if args is None:
            continue
        if "--admin" in args:
            deny(REASON)
        out = subprocess.run(checks_command(args), capture_output=True, text=True, timeout=30,
                             cwd=data.get("cwd") or None)
        if out.returncode != 0 and "no checks reported" not in (out.stdout + out.stderr).lower():
            deny(REASON + "\n\n" + (out.stdout or out.stderr).strip()[:600])
        if REQUIRED_CHECKS:
            got = subprocess.run(checks_command(args) + ["--json", "name,bucket"], capture_output=True,
                                 text=True, timeout=30, cwd=data.get("cwd") or None)
            passed = {c["name"] for c in json.loads(got.stdout or "[]") if c.get("bucket") == "pass"}
            missing = [n for n in REQUIRED_CHECKS if n not in passed]
            if missing:
                deny(REASON + f" Required check(s) not passed or never started: {', '.join(missing)}.")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        sys.exit(0)  # a broken hook must never break the session

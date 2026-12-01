#!/usr/bin/env python3
"""PreToolUse (agent launches): a build brief states its goal and its proof, and runs on the right model.

Covers Claude Code's Agent tool and T3 Code's delegate tool. A build brief (400+ characters, not a
read-only role) needs a `Goal:` line and a `Done when:` line; a T3 brief also needs a named model
and must open with `Role: read and follow <role file>.` The strong tier (Opus, Sol) is only for the
planner and design roles (see models.md). Edit the sets below to match your roles.
"""
import json
import re
import sys

READ_ONLY_ROLES = {"scout", "explore", "research", "review", "reviewer", "red-team", "ui-checker",
                   "web-fetch", "claude-code-guide", "statusline-setup", "plan"}
STRONG_ROLES = {"planner", "design", "ui-builder"}
STRONG_MODEL = re.compile(r"opus|-sol\b", re.I)
T3_DELEGATE = re.compile(r"__delegate[_]task$")
MIN_CHARS = 400
GOAL = re.compile(r"\b(goal|outcome)\s*:", re.I)
DONE = re.compile(r"\bdone[\s-]+when\b", re.I)


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": "deny",
                                             "permissionDecisionReason": reason}}))
    sys.exit(0)


def main():
    data = json.load(sys.stdin)
    tool, inp = data.get("tool_name", ""), data.get("tool_input") or {}
    if tool in ("Agent", "Task"):
        brief, role, model = inp.get("prompt") or "", inp.get("subagent_type") or "", inp.get("model") or ""
    elif T3_DELEGATE.search(tool):
        brief, role = inp.get("task") or "", inp.get("role") or ""
        model = (inp.get("target") or {}).get("model") or ""
        if not model:
            deny("Name target.model: an omitted model inherits this thread's (often the most expensive) "
                 "model. Pick it from models.md by role.")
    else:
        return
    role = role.lower()
    if STRONG_MODEL.search(model) and role not in STRONG_ROLES:
        deny(f"{model} is the strong tier, kept for planning and design (models.md). Use the workhorse "
             "tier for this role, or pass role planner if this truly is planning work.")
    if role in READ_ONLY_ROLES or len(brief) < MIN_CHARS:
        return
    missing = [name for name, rx in (("a Goal: line", GOAL), ("a Done when: line", DONE)) if not rx.search(brief)]
    if T3_DELEGATE.search(tool) and not brief.lstrip().startswith("Role: read and follow"):
        missing.append("a first line `Role: read and follow <role file>.`")
    if missing:
        deny("This brief needs " + ", ".join(missing) + ". Done when says what is true at the end and "
             "how it is proved. Add them and launch again.")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        sys.exit(0)  # a broken hook must never break the session

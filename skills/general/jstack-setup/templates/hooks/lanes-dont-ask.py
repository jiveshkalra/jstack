#!/usr/bin/env python3
"""PreToolUse (AskUserQuestion): a delegated agent never asks the user directly.

You watch one thread, the one you talk to. A question card opened inside a background agent sits
unseen for hours. A delegated agent is one whose first prompt starts with LANE_MARKER (the first
line of every brief, see models.md); any other session may ask.
"""
import json
import sys

LANE_MARKER = "Role: read and follow"
REASON = (
    "Delegated agents never ask the user directly: nobody is watching this thread. If the choice is "
    "easy to undo, take your recommended default, keep going, and report it as a decision with how to "
    "undo it. If it truly needs the user, finish what you can and end your turn with the question, why "
    "it matters, and the options with your default first. The thread that launched you will ask."
)


def first_prompt(path):
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if entry.get("type") != "user" or entry.get("isMeta"):
                continue
            content = (entry.get("message") or {}).get("content")
            if isinstance(content, str):
                return content
            if isinstance(content, list):
                texts = [c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text"]
                if texts:
                    return "\n".join(texts)
    return ""


def main():
    data = json.load(sys.stdin)
    if first_prompt(data.get("transcript_path") or "").lstrip().startswith(LANE_MARKER):
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                                 "permissionDecision": "deny",
                                                 "permissionDecisionReason": REASON}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.exit(0)  # a broken hook must never break the session

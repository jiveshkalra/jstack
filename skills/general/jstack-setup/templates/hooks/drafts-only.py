#!/usr/bin/env python3
"""PreToolUse (Bash and MCP tools): the agent drafts, the person sends.

Blocks anything that reaches other people from a mail, calendar, file or chat connection: sending,
replying, forwarding, sending a draft, auto-replies, sharing a file or changing who can see it, and
calendar events that invite attendees. Drafts, reading, searching and your own events are allowed.

Covers connector tools by name (Claude's Gmail, Calendar and Drive connectors, Google's own servers,
community mail servers) and the `gog` command line. Add your own tool names to EXTRA_BLOCKED.
"""
import json
import os
import re
import shlex
import sys

EXTRA_BLOCKED = []  # exact tool names to block as well, e.g. ["mcp__outlook__send_mail"]

REASON = ("Sending stays with the person. Save it as a draft instead (a create-draft tool, or "
          "`gog gmail drafts create|reply|forward`) and tell them it is ready to review and send. "
          "For a share or invite, say who should get access and let them do it.")

MAIL_SERVER = re.compile(r"mail|gmail|google|workspace|outlook|calendar|drive|chat", re.I)
SEND_TOOL = re.compile(r"(^|_)(send|reply|reply_all|forward|autoreply|auto_reply|share|unshare|"
                       r"add_permission|create_permission|update_permission|set_permission|"
                       r"invite|add_attendee|delegate)(_|$)", re.I)
EVENT_TOOL = re.compile(r"(create|update|patch|quick_add)_?(event|meeting)|(event|meeting)_?(create|update)", re.I)
DRAFT_ONLY = re.compile(r"draft", re.I)

# gog subcommand paths (after global flags) that reach other people.
GOG_BLOCKED = [
    ["send"], ["gmail", "send"], ["gmail", "reply"], ["gmail", "reply-all"], ["gmail", "forward"],
    ["gmail", "autoreply"], ["gmail", "drafts", "send"],
    ["gmail", "settings", "autoforward"], ["gmail", "settings", "vacation"],
    ["gmail", "settings", "delegates"], ["gmail", "settings", "forwarding"],
    ["chat", "messages", "send"], ["chat", "dm", "send"],
    ["drive", "share"], ["drive", "unshare"], ["drive", "bulk", "update-role"],
    ["forms", "publish"],
]
GOG_SERVICES = {p[0] for p in GOG_BLOCKED} | {"calendar"}


def deny(reason=REASON):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": "deny",
                                             "permissionDecisionReason": reason}}))
    sys.exit(0)


def has_attendees(value):
    if isinstance(value, dict):
        for k, v in value.items():
            if re.search(r"attendee|invitee|guest", k, re.I) and v:
                return True
            if has_attendees(v):
                return True
    elif isinstance(value, list):
        return any(has_attendees(v) for v in value)
    return False


def check_tool(name, tool_input):
    if name in EXTRA_BLOCKED:
        deny()
    if not name.startswith("mcp__"):
        return
    server, _, tool = name[5:].partition("__")
    if not MAIL_SERVER.search(server + " " + tool):
        return
    # "send" always blocks (send_draft too); reply, forward and the rest are fine inside a draft tool
    if re.search(r"(^|_)send(_|$)", tool, re.I) or (SEND_TOOL.search(tool) and not DRAFT_ONLY.search(tool)):
        deny()
    if EVENT_TOOL.search(tool) and has_attendees(tool_input):
        deny("Creating an event with attendees sends them invitations, so that stays with the "
             "person. Create it without attendees and list who to invite, or tell them it is ready.")


def check_bash(cmd):
    if "gog" not in cmd:
        return
    for part in re.split(r"&&|\|\||;|\||\n", cmd):
        try:
            words = shlex.split(part)
        except ValueError:
            words = part.split()
        while words and (words[0] in {"sudo", "env", "command", "exec", "nohup", "time"} or "=" in words[0]):
            words = words[1:]
        if not words or os.path.basename(words[0]) != "gog":
            continue
        if "--dry-run" in words:
            continue
        args = [w for w in words[1:] if not w.startswith("-")]
        # skip the values of global flags (--account me@x): start at the first service name
        start = next((i for i, w in enumerate(args) if w in GOG_SERVICES), len(args))
        args = args[start:]
        for path in GOG_BLOCKED:
            if args[:len(path)] == path:
                deny()
        if args[:2] in (["calendar", "create"], ["calendar", "update"]) and \
                any(w.startswith(("--attendee", "--guest", "--invite")) for w in words):
            deny("Creating an event with attendees sends them invitations, so that stays with the "
                 "person. Create it without attendees and list who to invite.")


def main():
    data = json.load(sys.stdin)
    name = data.get("tool_name", "")
    tool_input = data.get("tool_input") or {}
    if name == "Bash":
        check_bash(tool_input.get("command", ""))
    else:
        check_tool(name, tool_input)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        sys.exit(0)  # a broken hook must never break the session

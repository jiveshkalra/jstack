#!/bin/sh
# Notification / PermissionRequest: a desktop notification when an agent is waiting on you,
# so you can work elsewhere instead of watching the terminal.
msg="Claude needs you"
if command -v osascript >/dev/null 2>&1; then
  osascript -e "display notification \"$msg\" with title \"Claude Code\" sound name \"Glass\"" >/dev/null 2>&1
elif command -v notify-send >/dev/null 2>&1; then
  notify-send "Claude Code" "$msg"
fi
exit 0

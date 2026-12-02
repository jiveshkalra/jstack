# Starter hooks

Hooks are the best way to make Claude Code yours. A line in `CLAUDE.md` is a request the model may
forget; a hook is code that runs every time, before or after a tool call, and can block it with a
message that tells the agent what to do instead. When you notice yourself correcting the same thing
twice, that's a hook.

## The starter set

| Hook | Event | What it does |
| --- | --- | --- |
| `block-destructive.py` | PreToolUse, Bash | Blocks deleting for good: `rm -rf` (also `/bin/rm`, `sudo`, inside `bash -c`), `rm *`, `find -delete`, `xargs rm`; plus force-push, `git reset --hard`, `git clean`, `branch -D`, dropping tables, `curl … \| sh`. Each block names the safe way |
| `no-secret-print.py` | PreToolUse, Bash | Blocks reading `.env` and key files, `printenv`, `echo $SOME_TOKEN`. `grep -c '^NAME=' .env` still works |
| `protect-files.py` | PreToolUse, Write/Edit and Bash | Files only you edit: your charter, `.env`, keys. Also blocks shell writes to them (`>`, `tee`, `sed -i`, `cp` onto, `mv`, `rm`). Edit the list at the top |
| `merge-needs-green.py` | PreToolUse, Bash | Blocks `gh pr merge` while a check is failing or pending, and always blocks `--admin`. Set `REQUIRED_CHECKS` so a CI run that never started blocks too |
| `brief-check.py` | PreToolUse, agent launches | A build brief needs `Goal:` and `Done when:` lines; the strong tier (Opus, Sol) only for planning and design roles; a T3 Code brief must name its model and open with `Role: read and follow` |
| `lanes-dont-ask.py` | PreToolUse, AskUserQuestion | A delegated agent (brief opens with `Role: read and follow`) never opens a question card; it takes the reversible default or ends with the question for your thread |
| `cold-thread.py` | PreToolUse, T3 Code thread send | T3 Code only. Blocks a follow-up to a thread idle about an hour (its cache is gone); resend with a fresh context and a handoff |
| `report-shape.py` | SubagentStop | Sends a builder back once if its final report lacks Done, Where I disagreed, Blocked on me, Found, or (when it did work) an `Inspector:` line |
| `drafts-only.py` | PreToolUse, Bash and mail, calendar, drive and chat connectors | The agent drafts, the person sends: blocks sending, replying, forwarding, sharing files and inviting attendees, through connectors or `gog`; drafts are allowed |
| `notify-needs-you.sh` | Notification | A desktop notification when an agent is waiting on you |
| `no-ai-credit.py` | PreToolUse, Bash | Optional, not in the snippet. Blocks co-author and "Generated with" lines naming Claude in commits and PRs, for when you want to be the only author |

Install: copy the files to `~/.claude/hooks/`, then merge `settings-snippet.json` into the `hooks`
key of `~/.claude/settings.json` (keep any hooks already there). They need only `python3` (and `gh`
for the merge hook). Every hook allows the call if it crashes, so a bug never breaks a session.
Restart Claude Code, then try `rm -rf /tmp/nothing` and watch it get blocked.

These are copies, not links: they are yours to change.

## Writing your own

A hook reads one JSON object on stdin (`tool_name`, `tool_input`, `cwd`, …) and answers on stdout.

- **Block a tool call** (PreToolUse): print
  `{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "<what to do instead>"}}`.
  The reason goes to the agent, so make it the fix, not just "no".
- **Send an agent back** (Stop, SubagentStop): print `{"decision": "block", "reason": "<what is missing>"}`.
  Check `stop_hook_active` and let it go on the retry, or it loops.
- **Add context** (SessionStart, UserPromptSubmit): whatever you print is added to the agent's
  context. Good for "today's date, which machine, which branch".
- **Matchers** pick the tool: `Bash`, `Write|Edit`, or an MCP tool such as `mcp__gmail__send_email`.

Ask your agent to write one: *"make a hook that blocks X and tells the agent to do Y instead"*. Test
it by piping sample JSON into it before you turn it on. Docs:
https://code.claude.com/docs/en/hooks

## Ideas by role

- **Developer:** block merging a PR by hand when you have a merge script; block `vercel deploy` or
  other hand deploys; block running a dev server when one is already up; allow only one heavy
  build at a time.
- **Growth, SEO, marketing:** block send or publish tools (email, social posts, ad changes, live
  listing edits) unless the prompt contained your approval word; block a draft that contains a
  placeholder like `[NUMBER]` or `TODO`; add the brand voice file to every session at start.
- **Everyone:** a SessionStart hook that prints today's date and your current priorities; a
  notification when the agent needs you; a block on the agent editing your charter.

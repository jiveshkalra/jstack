#!/usr/bin/env python3
"""SubagentStop: a builder's final report must say what it did, where it disagreed, what blocks it,
what it found, and who checked it.

Sections: Done, Where I disagreed, Blocked on me, Found ("None" under an empty one). When Done is
not None, it also needs an `Inspector:` line: a different model re-ran some of the evidence and got
a result, or `Inspector: pending (<why>)`. Sends the subagent back once with everything missing
named; on the retry `stop_hook_active` is true and the hook lets it go, so it never loops.
Read-only lookup agents are exempt.
"""
import json
import re
import sys

EXEMPT = {"explore", "scout", "claude-code-guide", "statusline-setup", "web-fetch"}
LEAD = r"^[\s#*_>\-\d.)]*"
REQUIRED = {
    "Done": re.compile(LEAD + r"done\b", re.I | re.M),
    "Where I disagreed": re.compile(LEAD + r"where\s+i\s+disagreed\b", re.I | re.M),
    "Blocked on me": re.compile(LEAD + r"blocked\s+on\s+me\b", re.I | re.M),
    "Found": re.compile(LEAD + r"found\b", re.I | re.M),
}
DONE_NONE = re.compile(LEAD + r"done\b[*_:\s]*none\b", re.I | re.M)
INSPECTOR = re.compile(LEAD + r"inspector\s*[*_]*:", re.I | re.M)


def last_assistant_text(path):
    text = ""
    with open(path) as f:
        for line in f:
            try:
                msg = json.loads(line).get("message") or {}
            except ValueError:
                continue
            if msg.get("role") != "assistant":
                continue
            content = msg.get("content")
            parts = [content] if isinstance(content, str) else [
                c.get("text", "") for c in content or [] if isinstance(c, dict) and c.get("type") == "text"]
            joined = "\n".join(p for p in parts if p)
            if joined.strip():
                text = joined
    return text


def main():
    data = json.load(sys.stdin)
    if data.get("stop_hook_active") or (data.get("agent_type") or "").lower() in EXEMPT:
        return
    path = data.get("agent_transcript_path") or data.get("transcript_path")
    if not path:
        return
    report = last_assistant_text(path)
    problems = []
    missing = [name for name, rx in REQUIRED.items() if not rx.search(report)]
    if missing:
        problems.append("End with the report sections " + ", ".join(missing) + ". Done lists each claim "
                        "with the command or read that proves it. Write None under an empty heading.")
    if not DONE_NONE.search(report) and not INSPECTOR.search(report):
        problems.append("Done claims work, so add 'Inspector: <model> re-ran <what> and got <result>', or "
                        "'Inspector: pending (<why>)' if no other model has checked it yet.")
    if problems:
        print(json.dumps({"decision": "block", "reason": " ".join(problems)}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.exit(0)  # a broken hook must never break the session

#!/usr/bin/env python3
"""Find Claude Code / Codex transcripts for one workspace and print the human turns.

  transcripts.py list  [--cwd DIR] [--codex] [--days N]   newest first, one path per line
  transcripts.py current [--cwd DIR] [--codex]             the active session's transcript
  transcripts.py human FILE [--max-chars N]                numbered human turns only

Claude:  ~/.claude/projects/<cwd with every "/" -> "-">/<session>.jsonl
         (subagents under <session>/subagents/*.jsonl are agent-written, never human turns)
Codex:   ~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl, matched on session_meta.payload.cwd
Only the given workspace is read; other projects' transcripts stay closed.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

HOME = Path.home()
# Injected context that arrives as a "user" message but was not typed by the human.
NOISE_PREFIXES = (
    "<system-reminder>", "<local-command-stdout>", "<local-command-caveat>",
    "# AGENTS.md instructions", "<environment_context>", "<user_instructions>",
    "[Request interrupted", "Caveat:",
)


def claude_dir(cwd: str) -> Path:
    return HOME / ".claude" / "projects" / cwd.replace("/", "-")


def codex_files(cwd: str, days: int) -> list[Path]:
    root = HOME / ".codex" / "sessions"
    cutoff = time.time() - days * 86400
    hits = []
    for f in root.glob("*/*/*/*.jsonl"):
        if f.stat().st_mtime < cutoff:
            continue
        try:
            with f.open() as fh:
                first = json.loads(fh.readline())
        except (OSError, json.JSONDecodeError):
            continue
        if first.get("type") == "session_meta" and first.get("payload", {}).get("cwd") == cwd:
            hits.append(f)
    return hits


def list_files(cwd: str, codex: bool, days: int) -> list[Path]:
    if codex:
        files = codex_files(cwd, days)
    else:
        cutoff = time.time() - days * 86400
        files = [f for f in claude_dir(cwd).glob("*.jsonl") if f.stat().st_mtime >= cutoff]
    return sorted(files, key=lambda f: f.stat().st_mtime, reverse=True)


def current(cwd: str, codex: bool) -> Path | None:
    if not codex:
        sid = os.environ.get("CLAUDE_CODE_SESSION_ID")
        if sid and (claude_dir(cwd) / f"{sid}.jsonl").exists():
            return claude_dir(cwd) / f"{sid}.jsonl"
    files = list_files(cwd, codex, days=2)
    return files[0] if files else None


def text_of(content) -> str:
    if isinstance(content, str):
        return content
    parts = []
    for block in content or []:
        if isinstance(block, dict) and block.get("type") in ("text", "input_text"):
            parts.append(block.get("text", ""))
    return "\n".join(parts)


def human_turns(path: Path):
    for line in path.open():
        try:
            o = json.loads(line)
        except json.JSONDecodeError:
            continue
        text, ts = "", o.get("timestamp", "")
        if o.get("type") == "user" and not o.get("isMeta") and not o.get("isSidechain"):
            content = o.get("message", {}).get("content")
            if isinstance(content, list) and any(
                isinstance(b, dict) and b.get("type") == "tool_result" for b in content
            ):
                continue
            text = text_of(content)
        elif o.get("type") == "event_msg":
            p = o.get("payload", {})
            item = p.get("item", {}) if p.get("type") == "item_completed" else {}
            if item.get("type") == "UserMessage":
                text = text_of(item.get("content"))
        text = text.strip()
        if text and not text.startswith(NOISE_PREFIXES):
            yield ts, text


def turns_with_context(path: Path, ctx_chars: int):
    """Yield (ts, agent_before, human) so a scout sees what the agent did just before each correction."""
    last_agent = ""
    for line in path.open():
        try:
            o = json.loads(line)
        except json.JSONDecodeError:
            continue
        if o.get("type") == "assistant" and not o.get("isSidechain"):
            t = text_of(o.get("message", {}).get("content")).strip()
            if t:
                last_agent = t
        elif o.get("type") == "event_msg":
            item = o.get("payload", {}).get("item", {})
            if isinstance(item, dict) and item.get("type") == "AgentMessage":
                t = text_of(item.get("content")).strip()
                if t:
                    last_agent = t
        for ts, text in human_turns_of_record(o):
            yield ts, last_agent[-ctx_chars:], text
            last_agent = ""


def human_turns_of_record(o):
    text, ts = "", o.get("timestamp", "")
    if o.get("type") == "user" and not o.get("isMeta") and not o.get("isSidechain"):
        content = o.get("message", {}).get("content")
        if isinstance(content, list) and any(
            isinstance(b, dict) and b.get("type") == "tool_result" for b in content
        ):
            return
        text = text_of(content)
    elif o.get("type") == "event_msg":
        p = o.get("payload", {})
        item = p.get("item", {}) if p.get("type") == "item_completed" else {}
        if item.get("type") == "UserMessage":
            text = text_of(item.get("content"))
    text = text.strip()
    if text and not text.startswith(NOISE_PREFIXES):
        yield ts, text


def write_slices(path: Path, out: Path, per_slice: int, max_chars: int, ctx_chars: int) -> list[Path]:
    # Writes slice files and returns only their paths: the caller (an orchestrator) must never
    # print slice contents into its own context; Luna scouts read them.
    out.mkdir(parents=True, exist_ok=True)
    turns = list(turns_with_context(path, ctx_chars))
    files = []
    for n, start in enumerate(range(0, len(turns), per_slice), 1):
        f = out / f"slice-{n:02d}.md"
        with f.open("w") as fh:
            for i, (ts, agent, human) in enumerate(turns[start : start + per_slice], start + 1):
                body = human if len(human) <= max_chars else human[:max_chars] + " [...]"
                fh.write(f"--- turn #{i} {ts}\n[agent before, last {ctx_chars} chars]\n{agent}\n[human]\n{body}\n\n")
        files.append(f)
    return files


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["list", "current", "human", "slices"])
    ap.add_argument("file", nargs="?")
    ap.add_argument("--cwd", default=os.getcwd())
    ap.add_argument("--codex", action="store_true")
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--max-chars", type=int, default=600)
    ap.add_argument("--out", help="slices: directory for slice files")
    ap.add_argument("--per-slice", type=int, default=15, help="slices: human turns per slice")
    ap.add_argument("--ctx-chars", type=int, default=400, help="slices: agent text kept before each human turn")
    a = ap.parse_args()
    cwd = str(Path(a.cwd).resolve())
    if a.cmd == "list":
        for f in list_files(cwd, a.codex, a.days):
            print(f)
    elif a.cmd == "current":
        f = current(cwd, a.codex)
        if not f:
            print(f"no transcript for {cwd}", file=sys.stderr)
            return 1
        print(f)
    elif a.cmd == "slices":
        if not a.file or not a.out:
            ap.error("slices needs FILE and --out")
        for f in write_slices(Path(a.file), Path(a.out), a.per_slice, a.max_chars, a.ctx_chars):
            print(f)
    else:
        if not a.file:
            ap.error("human needs FILE")
        for i, (ts, text) in enumerate(human_turns(Path(a.file)), 1):
            body = text if len(text) <= a.max_chars else text[: a.max_chars] + " [...]"
            print(f"--- #{i} {ts}\n{body}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

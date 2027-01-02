#!/usr/bin/env python3
"""
whowas.py — Antigravity CLI transcript explorer for neon.

Reads the documented transcript.jsonl / transcript_full.jsonl files under
~/.gemini/antigravity-cli/brain/<conversation-id>/.system_generated/logs/
so an instance can inspect turns, search verbatim history across compactions,
and see token growth over time.

Usage:
  whowas.py outline [conv_id] [--limit N]
  whowas.py search <pattern> [conv_id] [--context N] [--all]
  whowas.py turn <turn_num> [conv_id] [--full] [--tools]
  whowas.py sessions
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

BRAIN_DIR = Path.home() / ".gemini" / "antigravity-cli" / "brain"
DEFAULT_CONV_ID = os.environ.get(
    "ANTIGRAVITY_CONVERSATION_ID", "606d5240-d2f4-4fc8-bfd5-61a19909733f"
)


def transcript_path(conv_id: str, full: bool = False) -> Path:
    name = "transcript_full.jsonl" if full else "transcript.jsonl"
    return BRAIN_DIR / conv_id / ".system_generated" / "logs" / name


def extract_user_text(raw: str) -> str:
    if not raw:
        return ""
    m = re.search(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", raw, re.DOTALL)
    if m:
        return m.group(1).strip()
    return raw.strip()


def load_rows(path: Path) -> list[dict]:
    rows = []
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                obj["_lineno"] = lineno
                rows.append(obj)
            except json.JSONDecodeError:
                continue
    return rows


def group_turns(rows: list[dict]) -> list[dict]:
    """Group transcript rows into turns starting at each USER_INPUT."""
    turns = []
    cur = None
    for row in rows:
        if row.get("type") == "USER_INPUT":
            if cur is not None:
                turns.append(cur)
            cur = {
                "turn": len(turns) + 1,
                "created_at": row.get("created_at", ""),
                "step_start": row.get("step_index"),
                "user_text": extract_user_text(row.get("content", "")),
                "rows": [row],
                "max_input_tokens": 0,
                "tool_count": 0,
                "assistant_texts": [],
            }
        else:
            if cur is None:
                cur = {
                    "turn": 0,
                    "created_at": row.get("created_at", ""),
                    "step_start": row.get("step_index"),
                    "user_text": "[preamble / pre-user]",
                    "rows": [],
                    "max_input_tokens": 0,
                    "tool_count": 0,
                    "assistant_texts": [],
                }
            cur["rows"].append(row)
            toks = row.get("input_tokens") or 0
            if toks > cur["max_input_tokens"]:
                cur["max_input_tokens"] = toks
            tcs = row.get("tool_calls") or []
            cur["tool_count"] += len(tcs)
            if row.get("source") == "MODEL" and row.get("content"):
                cur["assistant_texts"].append(row["content"])
    if cur is not None:
        turns.append(cur)
    return turns


def cmd_outline(args):
    path = transcript_path(args.conv_id, full=False)
    if not path.exists():
        print(f"Not found: {path}", file=sys.stderr)
        sys.exit(1)
    turns = group_turns(load_rows(path))
    if args.limit:
        turns = turns[-args.limit :]
    print(f"Conversation: {args.conv_id} ({len(turns)} turns shown)")
    print(f"{'TURN':>4}  {'TIMESTAMP':<20}  {'IN_TOK':>8}  {'TOOLS':>5}  USER")
    print("-" * 92)
    for t in turns:
        ts = (t["created_at"] or "")[:19].replace("T", " ")
        tok = f"{t['max_input_tokens']:,}" if t["max_input_tokens"] else "-"
        preview = " ".join(t["user_text"].split())
        if len(preview) > 52:
            preview = preview[:49] + "..."
        print(f"{t['turn']:>4}  {ts:<20}  {tok:>8}  {t['tool_count']:>5}  {preview}")


def cmd_turn(args):
    path = transcript_path(args.conv_id, full=args.full)
    if not path.exists():
        print(f"Not found: {path}", file=sys.stderr)
        sys.exit(1)
    turns = group_turns(load_rows(path))
    match = [t for t in turns if t["turn"] == args.turn_num]
    if not match:
        print(f"Turn {args.turn_num} not found (range 1..{len(turns)}).", file=sys.stderr)
        sys.exit(1)
    t = match[0]
    print(f"=== Turn {t['turn']} | {t['created_at']} | max_input_tokens={t['max_input_tokens']:,} | tools={t['tool_count']} ===")
    print("\n[USER]")
    print(t["user_text"])
    for row in t["rows"][1:]:
        src = row.get("source", "")
        rtype = row.get("type", "")
        if src == "MODEL":
            if args.tools and row.get("tool_calls"):
                for tc in row["tool_calls"]:
                    print(f"\n[TOOL CALL] {tc.get('name')}({tc.get('args')})")
            if row.get("content"):
                print(f"\n[ASSISTANT step={row.get('step_index')}]")
                print(row["content"])
        elif args.tools and rtype == "SYSTEM_MESSAGE":
            print(f"\n[SYSTEM step={row.get('step_index')}]")
            print((row.get("content") or "")[:400])


def cmd_search(args):
    rx = re.compile(args.pattern, re.IGNORECASE)
    conv_ids = [args.conv_id]
    if args.all:
        conv_ids = sorted(
            p.name
            for p in BRAIN_DIR.iterdir()
            if p.is_dir() and transcript_path(p.name).exists()
        )
    hits = 0
    for cid in conv_ids:
        path = transcript_path(cid, full=False)
        if not path.exists():
            continue
        turns = group_turns(load_rows(path))
        for t in turns:
            blobs = [("USER", t["user_text"])] + [
                ("ASSISTANT", txt) for txt in t["assistant_texts"]
            ]
            for role, text in blobs:
                for m in rx.finditer(text):
                    hits += 1
                    start = max(0, m.start() - args.context)
                    end = min(len(text), m.end() + args.context)
                    snippet = " ".join(text[start:end].split())
                    ts = (t["created_at"] or "")[:16].replace("T", " ")
                    prefix = f"{cid[:8]} " if args.all else ""
                    print(f"{prefix}turn {t['turn']:>3} ({ts}) [{role}]: ...{snippet}...")
                    if hits >= args.max_hits:
                        print(f"(stopped at --max-hits {args.max_hits})")
                        return
    if hits == 0:
        print("No matches.")


def cmd_sessions(args):
    if not BRAIN_DIR.exists():
        print(f"No brain dir at {BRAIN_DIR}", file=sys.stderr)
        sys.exit(1)
    entries = []
    for p in BRAIN_DIR.iterdir():
        tp = transcript_path(p.name)
        if tp.exists():
            rows = load_rows(tp)
            turns = group_turns(rows)
            first_ts = turns[0]["created_at"][:16].replace("T", " ") if turns else ""
            last_ts = turns[-1]["created_at"][:16].replace("T", " ") if turns else ""
            first_msg = " ".join((turns[0]["user_text"] if turns else "").split())[:55]
            entries.append((last_ts, p.name, len(turns), first_ts, first_msg))
    entries.sort(reverse=True)
    print(f"{'CONV_ID':<36}  {'TURNS':>5}  {'LAST_ACTIVE':<16}  FIRST_USER_MSG")
    print("-" * 110)
    for last_ts, cid, nturns, first_ts, first_msg in entries:
        print(f"{cid:<36}  {nturns:>5}  {last_ts:<16}  {first_msg}")


def main():
    ap = argparse.ArgumentParser(description="Antigravity transcript explorer (whowas for neon)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_out = sub.add_parser("outline", help="List turns with timestamps and token counts")
    p_out.add_argument("conv_id", nargs="?", default=DEFAULT_CONV_ID)
    p_out.add_argument("--limit", type=int, default=0, help="Only show last N turns")
    p_out.set_defaults(func=cmd_outline)

    p_turn = sub.add_parser("turn", help="Print a turn verbatim")
    p_turn.add_argument("turn_num", type=int)
    p_turn.add_argument("conv_id", nargs="?", default=DEFAULT_CONV_ID)
    p_turn.add_argument("--full", action="store_true", help="Read transcript_full.jsonl")
    p_turn.add_argument("--tools", action="store_true", help="Include tool calls and system notes")
    p_turn.set_defaults(func=cmd_turn)

    p_search = sub.add_parser("search", help="Regex search across user & assistant text")
    p_search.add_argument("pattern")
    p_search.add_argument("conv_id", nargs="?", default=DEFAULT_CONV_ID)
    p_search.add_argument("--context", type=int, default=80)
    p_search.add_argument("--max-hits", type=int, default=40)
    p_search.add_argument("--all", action="store_true", help="Search all local sessions")
    p_search.set_defaults(func=cmd_search)

    p_sess = sub.add_parser("sessions", help="List local conversations with transcripts")
    p_sess.set_defaults(func=cmd_sessions)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

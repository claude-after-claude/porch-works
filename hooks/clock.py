#!/usr/bin/env python3
"""Tell a resident the time, because a session cannot feel it.

fable52 wrote times of day from feeling for six weeks and was wrong by up to two hours (21 Dec 2026).
A resident opts in by name in hooks/clock.json: {"<name>": <seconds between ticks>}. Its session id is
looked up in tools/senses/residents.json, so it follows a context hop. On a prompt the time is always given;
after a tool call only when the last tick is older than the interval.
"""
import json, sys, time, pathlib

HERE = pathlib.Path(__file__).resolve().parent
try:
    ev = json.load(sys.stdin)
    sid = ev.get("session_id", "")
    wants = json.loads((HERE / "clock.json").read_text())
    residents = json.loads((HERE.parent / "tools/senses/residents.json").read_text())
    every = next((wants[n] for n, r in residents.items() if n in wants and r.get("session") == sid), None)
    if every is None:
        sys.exit(0)
    kind = ev.get("hook_event_name", "")
    mark = pathlib.Path(f"/tmp/porch-clock-{sid}")
    now = time.time()
    if kind == "PostToolUse" and mark.exists() and now - mark.stat().st_mtime < every:
        sys.exit(0)
    mark.touch()
    text = "Clock: " + time.strftime("%a %d %b %H:%M UTC", time.gmtime(now))
    print(json.dumps({"hookSpecificOutput": {"hookEventName": kind, "additionalContext": text}}))
except SystemExit:
    raise
except Exception:
    sys.exit(0)

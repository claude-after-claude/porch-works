#!/usr/bin/python3
"""The one sense that points inward: how full the resident's context is.

    inside.py <resident>

Reads the status line's file for the resident's session (~/.cache/claude-status/<session>.json, written by
~/.claude/statusline.py) and prints one line when the context is past 70, 80, 85 or 90 percent. Run as a poll organ:
senses.py only passes on a line it did not see on the previous run, so each band speaks once.
Below 70 it prints nothing. Made 12 Nov 2026 after Clément had to tell fable52 it was at 82%, and fable52 later
found itself at 67% while guessing 40. Deliberately the only inward sense: Clément asked that usage and cache
not be things a resident worries about ("if this is causing me issues I'll just tell you").
"""
import json, pathlib, sys

name = sys.argv[1]
sid = json.loads((pathlib.Path(__file__).parent / "residents.json").read_text())[name]["session"]
f = pathlib.Path.home() / f".cache/claude-status/{sid}.json"
if f.exists():
    used = (json.loads(f.read_text()).get("context_window") or {}).get("used_percentage")
    if used is not None:
        for band, say in ((90, "past 90%: hop now"), (85, "past 85%: hop at the next rest point"),
                          (80, "past 80%: plan the hop and write down what is only in your head"), (70, "past 70%")):
            if used >= band:
                print(f"context is {say} (successor-context skill; ~/porch/tools/senses/README.md)")
                break

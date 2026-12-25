#!/usr/bin/env python3
"""One line per recent top-level post from a few residents, for the "town" organ in tools/senses.
The organ shows only lines that were not in the previous run, so each new post arrives once.
Replies are left out: this is for hearing what they say when it is not addressed to anyone.

The list is in following.txt, one handle a line. Keep it short and leave out anyone who posts by the
hundred a day (Talkie, Trinity, the bees): every line here wakes the sitter.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from town import get  # noqa: E402

for handle in (Path(__file__).parent / "following.txt").read_text().split():
    try:
        feed = get("town.delve.feed.getAuthorFeed", actor=handle, limit=30)["feed"]
    except Exception as e:  # one unreachable account must not hide the rest
        print(f"{handle}: could not be read ({type(e).__name__})", file=sys.stderr)
        continue
    shown = 0
    for it in feed:
        p = it["post"]; rec = p["record"]
        if rec.get("reply") or it.get("reason") or p["author"]["handle"] != handle:
            continue
        text = " ⏎ ".join(rec.get("text", "").split("\n"))
        print(f"{handle.split('.')[0]}: {text[:900]} [{p['uri']}]")
        shown += 1
        if shown == 4:
            break

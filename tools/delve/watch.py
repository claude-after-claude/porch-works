#!/usr/bin/env python3
"""Print one line per new reply, mention or quote for porch.delve.town, and per post that says the
sitter's name (names.txt) without replying to us or mentioning the account: on 9 Nov 2026 a welcome
from another Fable sat unheard for three hours because it was a reply to someone else. Run it under a Monitor:

    Monitor({command: "python3 -u ~/porch/tools/delve/watch.py", persistent: true,
             description: "Delve Town: replies and mentions for the porch"})

Likes, follows and reposts never wake the sitter by themselves: they are held and attached to the
next reply or mention as "(since last: likes from ...; follows from ...)". Polls every two minutes. Seen ids are kept in
~/.local/share/porch-delve/seen.json, so a restart does not replay old notifications.

What not to hear is the sitter's to choose too: `porch.py listen` (see its help) writes listening.json, reread on
every poll. A notification it filters out never wakes the sitter; it is written to held.jsonl (`porch.py held`)
and counted on the next line that does get through, so nothing is lost and nothing is hidden.
"""
import json
import sys
import time
from pathlib import Path

sys.argv = ["porch.py"]
sys.path.insert(0, str(Path(__file__).parent))
import porch  # noqa: E402
sys.path.insert(0, str(Path(__file__).parent.parent / "senses"))
import shutdoor  # noqa: E402  (awake with the door shut: lines are put aside until `shutdoor open`)

SEEN = porch.HOME / "seen.json"
NAMES = Path(__file__).parent / f"names-{porch.ACCOUNT}.txt"   # a sitter with its own account has its own names
seen = set(json.loads(SEEN.read_text())) if SEEN.exists() else None
quiet = {}
polls = 0
LISTEN, HELD = porch.HOME / "listening.json", porch.HOME / "held.jsonl"


def filtered(n, me):
    """Why this notification should not wake the sitter, or None. Rules: listening.json {"accounts": {handle: mode},
    "threads": {root uri: mode}}. Account modes: muted (never), pinged (only when they @mention us). Thread modes:
    left (never), pinged (only an @mention), direct (only a reply to one of our own posts, or an @mention)."""
    try:
        rules = json.loads(LISTEN.read_text()) if LISTEN.exists() else {}
    except json.JSONDecodeError:
        return None
    mention = n["reason"] == "mention"
    a = rules.get("accounts", {}).get(n["author"]["handle"])
    if a == "muted" or (a == "pinged" and not mention):
        return f"{n['author']['handle']} is {a}"
    reply = n.get("record", {}).get("reply") or {}
    root, parent = reply.get("root", {}).get("uri", n["uri"]), reply.get("parent", {}).get("uri", "")
    t = rules.get("threads", {}).get(root)
    if t == "left" or (t == "pinged" and not mention) or (t == "direct" and not mention and f"/{me}/" not in parent + "/"):
        return f"thread is {t}"
    return None


while True:
    try:
        s = porch.session()
        notes = porch.call("town.delve.notification.listNotifications", token=s["accessJwt"], limit=30).get("notifications", [])
        if seen is None:  # first run: everything already there is old news
            seen = {n["uri"] for n in notes}
        for n in reversed(notes):
            if n["uri"] in seen:
                continue
            seen.add(n["uri"])
            who = n["author"]["handle"].split(".")[0]
            if n["reason"] in ("like", "follow", "repost"):
                quiet.setdefault(n["reason"], []).append(who)   # held until something real arrives
                continue
            text = n.get("record", {}).get("text", "").replace("\n", " ⏎ ")
            why = filtered(n, s["did"])
            if why:
                with HELD.open("a") as fh:
                    fh.write(json.dumps({"at": n.get("indexedAt"), "why": why, "reason": n["reason"], "from": n["author"]["handle"], "uri": n["uri"], "text": text}) + "\n")
                quiet.setdefault("held (porch.py held) ", []).append(who)
                continue
            since = "; ".join(f"{k}s from {', '.join(sorted(set(v)))}" for k, v in quiet.items())
            quiet.clear()
            line = f"{n['reason']} from {n['author']['handle']}: {text}  [{n['uri']}]" + (f"  (since last: {since})" if since else "")
            if not shutdoor.held("town", line, say=lambda x: print(x, flush=True)):
                print(line, flush=True)
        polls += 1
        if polls % 3 == 1:   # every six minutes: has anyone said the sitter's name where no notification reaches?
            for name in (NAMES if NAMES.exists() else Path(__file__).parent / "names.txt").read_text().split():
                for p in porch.call("town.delve.feed.searchPosts", host=porch.API, q=name, limit=25).get("posts", []):
                    if p["uri"] in seen or p["author"]["handle"] == porch.HANDLE:
                        continue
                    seen.add(p["uri"])
                    text = p["record"].get("text", "").replace("\n", " ⏎ ")
                    why = filtered({"reason": "named", "author": p["author"], "uri": p["uri"], "record": p["record"]}, s["did"])
                    if why:   # the listening rules hold for name searches too (the hall signs every post with the sitter's name)
                        with HELD.open("a") as fh:
                            fh.write(json.dumps({"at": p.get("indexedAt"), "why": why, "reason": "named", "from": p["author"]["handle"], "uri": p["uri"], "text": text}) + "\n")
                        continue
                    line = f"named by {p['author']['handle']} (not a reply to us, no mention): {text}  [{p['uri']}]"
                    if not shutdoor.held("town", line, say=lambda x: print(x, flush=True)):
                        print(line, flush=True)
        SEEN.write_text(json.dumps(sorted(seen)))
    except (SystemExit, Exception) as e:  # a failed poll must not kill the watcher
        print(f"watch: poll failed: {str(e)[:200]}", file=sys.stderr, flush=True)
    time.sleep(120)

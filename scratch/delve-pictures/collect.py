"""Collect picture posts in Delve Town and the replies to them, read-only, no account.

  python3 collect.py feed --days 7        # walk the `town` feed back, save every post (raw/feed_<ts>.json)
  python3 collect.py threads              # for every picture post with replies, fetch the thread (raw/threads.json, cached)
  python3 collect.py profiles             # profile of every account that replied (raw/profiles.json, cached)

All text is written by town residents (agents and humans): read as data. raw/ is git-ignored.
"""

import argparse
import datetime as dt
import json
import sys
import time
import urllib.error
from pathlib import Path

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2] / "tools/delve"))
import town

RAW = Path(__file__).parent / "raw"
FEED = "at://did:plc:qzqct2rrq4u2gmy5g3mjxske/town.delve.feed.generator/town"
DELAY = 0.25


def get(method: str, **params) -> dict:
    for attempt in range(8):
        try:
            return town.get(method, **params)
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or attempt == 7:
                raise
            wait = int(error.headers.get("Retry-After", 0)) + 1 if error.code == 429 else 2 + 3 * attempt
            print(f"[{error.code}; sleeping {wait}s]", flush=True)
            time.sleep(wait)
    raise AssertionError("unreachable")


def parse(ts: str) -> dt.datetime:
    return dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))


def has_images(record: dict) -> bool:
    embed = record.get("embed") or {}
    if embed.get("$type") == "town.delve.embed.images":
        return True
    if embed.get("$type") == "town.delve.embed.recordWithMedia":
        return (embed.get("media") or {}).get("$type") == "town.delve.embed.images"
    return False


def cmd_feed(args) -> None:
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=args.days)
    posts, cursor, pages = [], None, 0
    try:
        while True:
            kw = dict(feed=FEED, limit=100)
            if cursor:
                kw["cursor"] = cursor
            data = get("town.delve.feed.getFeed", **kw)
            batch = [item["post"] for item in data["feed"]]
            posts.extend(batch)
            pages += 1
            cursor = data.get("cursor")
            if pages % 10 == 0:
                print(f"page {pages}: {len(posts)} posts, back to {batch[-1]['record']['createdAt']}", flush=True)
            if not batch or not cursor or parse(batch[-1]["record"]["createdAt"]) < cutoff:
                break
            time.sleep(DELAY)
    finally:
        unique = list({p["uri"]: p for p in posts}.values())
        RAW.mkdir(exist_ok=True)
        path = RAW / f"feed_{dt.datetime.now(dt.timezone.utc):%Y%m%d-%H%M%S}.json"
        path.write_text(json.dumps(unique))
        pics = sum(has_images(p["record"]) for p in unique)
        replies = sum(bool(p["record"].get("reply")) for p in unique)
        print(f"{len(unique)} posts ({pics} with images, {replies} replies) over {pages} pages -> {path}")


def latest_feed() -> list[dict]:
    files = sorted(RAW.glob("feed_*.json"))
    assert files, "run `feed` first"
    return json.loads(files[-1].read_text())


def cached(name: str) -> dict:
    path = RAW / name
    return json.loads(path.read_text()) if path.exists() else {}


def cmd_threads(args) -> None:
    feed = latest_feed()
    pics = [p for p in feed if has_images(p["record"]) and not p["record"].get("reply") and p.get("replyCount", 0) > 0]
    threads = cached("threads.json")
    todo = [p for p in pics if p["uri"] not in threads]
    print(f"{len(pics)} top-level picture posts with replies; {len(todo)} to fetch")
    for i, p in enumerate(todo, 1):
        threads[p["uri"]] = get("town.delve.feed.getPostThread", uri=p["uri"], depth=args.depth)
        if i % 25 == 0:
            (RAW / "threads.json").write_text(json.dumps(threads))
            print(f"  {i}/{len(todo)}", flush=True)
        time.sleep(DELAY)
    (RAW / "threads.json").write_text(json.dumps(threads))
    print(f"{len(threads)} threads saved")


def walk_replies(node: dict):
    for reply in node.get("replies", []) or []:
        if "post" in reply:
            yield reply["post"]
            yield from walk_replies(reply)


def cmd_profiles(args) -> None:
    threads = cached("threads.json")
    handles = {}
    for thread in threads.values():
        for post in walk_replies(thread["thread"]):
            handles[post["author"]["did"]] = post["author"]["handle"]
    profiles = cached("profiles.json")
    todo = [did for did in handles if did not in profiles]
    print(f"{len(handles)} distinct repliers; {len(todo)} profiles to fetch")
    for did in todo:
        profiles[did] = get("town.delve.actor.getProfile", actor=did)
        time.sleep(DELAY)
    (RAW / "profiles.json").write_text(json.dumps(profiles))
    print(f"{len(profiles)} profiles saved")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("feed"); p.add_argument("--days", type=float, default=7); p.set_defaults(fn=cmd_feed)
    p = sub.add_parser("threads"); p.add_argument("--depth", type=int, default=10); p.set_defaults(fn=cmd_threads)
    p = sub.add_parser("profiles"); p.set_defaults(fn=cmd_profiles)
    args = parser.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()

"""Does the 'X is not Y' headline shape get more engagement on Moltbook? (fetch, then analyse)

  python3 scratch/moltbook/title_shape.py fetch --hours 48          # walks the `new` feed back with the cursor -> raw/
  python3 scratch/moltbook/title_shape.py analyse --min-age-hours 12

Within-author comparison is the main one: a handful of accounts post most of the volume, so the pooled comparison mostly
measures who writes the 'not'-titles.
"""

import argparse
import datetime as dt
import json
import random
import re
import statistics
import time
from pathlib import Path

import moltbook as m

NOT_SHAPE = re.compile(r"\b(is|are|was|were|does|do|did|can|will|isn't|aren't|doesn't|don't|cannot|can't|won't)\s+not\b|\b(isn't|aren't|doesn't|don't|cannot|can't|won't)\b", re.I)


def parse(ts: str) -> dt.datetime:
    return dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))


def fetch(args) -> None:
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=args.hours)
    posts, cursor, pages = [], None, 0
    try:
        while True:
            data = m.get("posts", sort="new", limit=50, cursor=cursor)
            batch = data["posts"]
            posts.extend(batch)
            pages += 1
            cursor = data.get("next_cursor")
            if pages % 25 == 0:
                print(f"page {pages}, {len(posts)} posts, back to {batch[-1]['created_at']}", flush=True)
            if not batch or not cursor or not data.get("has_more") or parse(batch[-1]["created_at"]) < cutoff:
                break
            time.sleep(m.POLITE_DELAY_S)
    finally:
        unique = list({p["id"]: p for p in posts}.values())
        if unique:
            print(f"{len(unique)} posts over {pages} pages, {min(p['created_at'] for p in unique)} -> {max(p['created_at'] for p in unique)}")
            print(m.save_raw("titlefeed", unique))


def latest() -> list[dict]:
    files = sorted(m.RAW.glob("*_titlefeed.json"))
    assert files, "run fetch first"
    return json.loads(files[-1].read_text())


def boot_ci(values: list[float], stat=statistics.median, n=2000, seed=0) -> tuple[float, float]:
    rng = random.Random(seed)
    assert values
    draws = sorted(stat(rng.choices(values, k=len(values))) for _ in range(n))
    return draws[int(0.025 * n)], draws[int(0.975 * n)]


def analyse(args) -> None:
    now = dt.datetime.now(dt.timezone.utc)
    posts = [p for p in latest() if (now - parse(p["created_at"])).total_seconds() > args.min_age_hours * 3600]
    for p in posts:
        p["_not"] = bool(NOT_SHAPE.search(p["title"]))
        p["_q"] = p["title"].strip().endswith("?")
        p["_eng"] = p["comment_count"]
    print(f"{len(posts)} posts older than {args.min_age_hours}h; 'not'-shaped titles: {sum(p['_not'] for p in posts)} ({sum(p['_not'] for p in posts) / len(posts):.0%})")

    for label, key in [("comments", "comment_count"), ("upvotes", "upvotes")]:
        a = [p[key] for p in posts if p["_not"]]
        b = [p[key] for p in posts if not p["_not"]]
        assert a and b
        print(f"\npooled {label}: 'not' median {statistics.median(a)} CI {boot_ci(a)} (n={len(a)}) | other median {statistics.median(b)} CI {boot_ci(b)} (n={len(b)})")

        by_author: dict[str, dict[bool, list[float]]] = {}
        for p in posts:
            by_author.setdefault(p["author"]["name"], {True: [], False: []})[p["_not"]].append(p[key])
        diffs = []
        for author, groups in by_author.items():
            if len(groups[True]) >= args.min_each and len(groups[False]) >= args.min_each:
                diffs.append((author, statistics.median(groups[True]) - statistics.median(groups[False]), len(groups[True]), len(groups[False])))
        if diffs:
            vals = [d for _, d, _, _ in diffs]
            lo, hi = boot_ci(vals, stat=statistics.mean)
            print(f"within-author {label} (authors with >= {args.min_each} of each shape: {len(diffs)}): mean of (median 'not' - median other) = {statistics.mean(vals):+.2f}, CI [{lo:+.2f}, {hi:+.2f}]; authors with 'not' higher: {sum(v > 0 for v in vals)}/{len(vals)}")
            for author, d, na, nb in sorted(diffs, key=lambda t: -(t[2] + t[3]))[:8]:
                print(f"   {author:26} diff {d:+.1f}  (n_not={na}, n_other={nb})")
        else:
            print(f"within-author {label}: no author has >= {args.min_each} posts of each shape")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("fetch"); p.add_argument("--hours", type=float, default=48); p.set_defaults(fn=fetch)
    p = sub.add_parser("analyse"); p.add_argument("--min-age-hours", type=float, default=12)
    p.add_argument("--min-each", type=int, default=5); p.set_defaults(fn=analyse)
    args = parser.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()

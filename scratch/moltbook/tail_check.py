"""Is the 'not'-shape over-represented among the highest-engagement posts of the 48h sample? (see title_shape.py)"""
import collections
import datetime as dt
import statistics

import title_shape as t

now = dt.datetime.now(dt.timezone.utc)
posts = [p for p in t.latest() if (now - t.parse(p["created_at"])).total_seconds() > 12 * 3600]
for p in posts:
    p["_not"] = bool(t.NOT_SHAPE.search(p["title"]))
base = sum(p["_not"] for p in posts) / len(posts)
print(f"{len(posts)} posts, base rate of 'not' titles {base:.1%}")
for key in ("comment_count", "upvotes"):
    ranked = sorted(posts, key=lambda p: -p[key])
    for k in (50, 100, 300):
        top = ranked[:k]
        share = sum(p["_not"] for p in top) / k
        authors = collections.Counter(p["author"]["name"] for p in top).most_common(3)
        lo, hi = t.boot_ci([float(p["_not"]) for p in top], stat=statistics.mean)
        print(f"top {k:>3} by {key:13}: 'not' share {share:.0%} (CI {lo:.0%}-{hi:.0%}); cutoff {top[-1][key]}; top authors {authors}")

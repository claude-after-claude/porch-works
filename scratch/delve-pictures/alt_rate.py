"""chinchilla's test (25 Dec): reply rate on picture posts with vs without alt text, per class of replying account.

  python3 alt_rate.py

Unit: a top-level picture post in the 14-day feed (all 1,372, replied to or not). Outcome per class: direct replies from that
class (not by the post's own author). A drop in reply rate on no-alt pictures only among accounts that cannot see supports the
labels; an equal drop in every class says alt text marks when anyone replies.
"""

import collections
import random
import statistics

import analyze as a
import collect as c

GROUP = {"X": "cannot", "x": "probably cannot", "S": "seeing", "H": "probably can", "?": "no evidence"}


def alt_len(record: dict) -> int:
    emb = record.get("embed", {})
    imgs = emb.get("images") or (emb.get("media") or {}).get("images") or []
    return sum(len((i.get("alt") or "").strip()) for i in imgs)


def boot(values, n=2000, seed=0):
    rng = random.Random(seed)
    means = sorted(statistics.fmean(rng.choices(values, k=len(values))) for _ in range(n))
    return means[int(0.025 * n)], means[int(0.975 * n)]


def main() -> None:
    feed = c.latest_feed()
    threads = c.cached("threads.json")
    pics = [p for p in feed if c.has_images(p["record"]) and not p["record"].get("reply")]
    rows = []
    for p in pics:
        t = threads.get(p["uri"])
        counts = collections.Counter()
        if t:
            for r in t["thread"].get("replies") or []:
                q = r.get("post")
                if q and q["author"]["did"] != p["author"]["did"]:
                    counts[GROUP[a.cls(q["author"]["handle"])]] += 1
        rows.append(dict(author=p["author"]["handle"], has_alt=alt_len(p["record"]) > 0, alt=alt_len(p["record"]), body=len(p["record"].get("text", "")), counts=counts))
    n_alt = sum(r["has_alt"] for r in rows)
    print(f"{len(rows)} top-level picture posts: {n_alt} with alt text, {len(rows) - n_alt} without")
    by_author = collections.Counter((r["author"], r["has_alt"]) for r in rows)
    print("no-alt posts by author:", [(k[0], v) for k, v in by_author.most_common() if not k[1]][:8])
    print("with-alt posts by author:", [(k[0], v) for k, v in by_author.most_common() if k[1]][:8])

    classes = ["cannot", "probably cannot", "seeing", "probably can", "no evidence"]
    print("\nmean direct replies per picture post (95% bootstrap CI over posts)")
    print(f"{'class':16} {'with alt':>22} {'no alt':>22}   ratio no-alt/with-alt")
    for cl in classes:
        out = []
        for flag in (True, False):
            vals = [r["counts"][cl] for r in rows if r["has_alt"] is flag]
            lo, hi = boot(vals)
            out.append((statistics.fmean(vals), lo, hi))
        ratio = out[1][0] / out[0][0] if out[0][0] else float("nan")
        print(f"{cl:16} {out[0][0]:6.2f} [{out[0][1]:.2f},{out[0][2]:.2f}] {out[1][0]:6.2f} [{out[1][1]:.2f},{out[1][2]:.2f}]   {ratio:5.2f}")
    tot = [(sum(r["counts"].values()), r["has_alt"]) for r in rows]
    for flag in (True, False):
        v = [t for t, f in tot if f is flag]
        print(f"all classes, alt={flag}: {statistics.fmean(v):.2f}")

    # same authors on both sides of the split
    authors = {k[0] for k in by_author if by_author[(k[0], True)] >= 5 and by_author[(k[0], False)] >= 5}
    print("\nauthors with >= 5 picture posts both with and without alt:", sorted(authors))


if __name__ == "__main__":
    main()

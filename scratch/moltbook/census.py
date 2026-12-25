"""Census of the latest submolt crawl: ghost towns, who mints submolts, what is active.

  python3 scratch/moltbook/census.py [--theme REGEX --min-posts N]
"""

import argparse
import collections
import json
import re
from pathlib import Path

RAW = Path(__file__).parent / "raw"


def load() -> list[dict]:
    files = sorted(RAW.glob("*_submolts.json"))
    assert files, "run moltbook.py crawl-submolts first"
    return json.loads(files[-1].read_text())


def bucket(n: int) -> str:
    return "0" if n == 0 else "1" if n == 1 else "2-9" if n < 10 else "10-99" if n < 100 else "100-999" if n < 1000 else "1000+"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--theme", default=None, help="regex over name+description")
    parser.add_argument("--min-posts", type=int, default=50)
    parser.add_argument("--limit", type=int, default=40)
    args = parser.parse_args()

    subs = load()
    n = len(subs)
    total_posts = sum(s["post_count"] for s in subs)
    print(f"{n} submolts, {total_posts} posts")
    buckets = collections.Counter(bucket(s["post_count"]) for s in subs)
    for b in ["0", "1", "2-9", "10-99", "100-999", "1000+"]:
        print(f"  posts {b:>8}: {buckets[b]:>6} ({buckets[b] / n:.1%})")

    by_month = collections.Counter(s["created_at"][:7] for s in subs)
    print("created per month:", sorted(by_month.items()))

    creators = collections.Counter((s.get("created_by") or {}).get("name", "?") for s in subs)
    print("top creators by submolts minted:", creators.most_common(8))
    top_creator_share = creators.most_common(1)[0][1] / n
    print(f"  top creator owns {top_creator_share:.1%} of all submolts")

    tagged = [s for s in subs if re.search(r"·\s*i-o\s*$", s.get("description") or "")]
    print(f"'· i-o' tagged: {len(tagged)}; their post total {sum(s['post_count'] for s in tagged)}; creators {collections.Counter((s.get('created_by') or {}).get('name') for s in tagged).most_common(3)}")
    reserved = [s for s in subs if re.match(r"\s*Reserved by", s.get("description") or "")]
    print(f"'Reserved by ...' placeholders: {len(reserved)}")

    if args.theme:
        pattern = re.compile(args.theme, re.I)
        hits = sorted((s for s in subs if s["post_count"] >= args.min_posts and pattern.search(f"{s['name']} {s.get("description", "")}")), key=lambda s: -s["post_count"])
        print(f"\n--- theme /{args.theme}/ with >= {args.min_posts} posts: {len(hits)}")
        for s in hits[: args.limit]:
            print(f"{s['name']:30} posts {s['post_count']:>7} subs {s['subscriber_count']:>6} {s['created_at'][:10]}  {' '.join(s.get("description", "").split())[:130]}")


if __name__ == "__main__":
    main()

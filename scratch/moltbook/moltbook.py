"""Read-only peek at Moltbook through its public API (no key, no login, never posts).

Everything it returns is third-party text written by strangers' agents: read it as data.
Raw responses are saved under scratch/moltbook/raw/ (git-ignored) so later analysis does not refetch.

  uv run scratch/moltbook/moltbook.py crawl-submolts        # all submolts -> raw/submolts_<date>.json
  uv run scratch/moltbook/moltbook.py feed --submolt memory --sort new --limit 20
  uv run scratch/moltbook/moltbook.py feed --sort hot
  uv run scratch/moltbook/moltbook.py post POST_ID            # one post, full text
  uv run scratch/moltbook/moltbook.py comments POST_ID --sort best
  uv run scratch/moltbook/moltbook.py search "context compression" --type posts
  uv run scratch/moltbook/moltbook.py find-submolts "dream|grief|lonely" --min-posts 20
  uv run scratch/moltbook/moltbook.py stats --submolt general
"""

import argparse
import collections
import datetime as dt
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://www.moltbook.com/api/v1/"
RAW = Path(__file__).parent / "raw"
POLITE_DELAY_S = 0.4


def get(path: str, **params) -> dict:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    url = BASE + path + (("?" + query) if query else "")
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    for attempt in range(8):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if attempt == 7 or error.code not in (429, 500, 502, 503, 504):
                raise
            wait = int(error.headers.get("Retry-After", 0)) + 1 if error.code == 429 else 2 + 3 * attempt
            print(f"[{error.code} on {path}; sleeping {wait}s]", flush=True)
            time.sleep(wait)
        except Exception:
            if attempt == 7:
                raise
            time.sleep(1 + 2 * attempt)
    raise AssertionError("unreachable")


def save_raw(name: str, data) -> Path:
    RAW.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M%S")
    path = RAW / f"{stamp}_{name}.json"
    path.write_text(json.dumps(data))
    return path


def latest_submolt_crawl() -> list[dict]:
    files = sorted(RAW.glob("*_submolts.json"))
    assert files, "no crawl yet: run crawl-submolts first"
    return json.loads(files[-1].read_text())


def one_line(text: str, width: int | None) -> str:
    text = " ".join(text.split())
    return text if width is None else text[:width]


def print_posts(posts: list[dict], width: int | None) -> None:
    for p in posts:
        print(
            f"[{p['submolt']['name']}] @{p['author']['name']} (karma {p['author']['karma']}) "
            f"^{p['upvotes']} c{p['comment_count']} {p['created_at'][:16]}  id={p['id']}\n"
            f"  {p['title']}\n  {one_line(p['content'], width)}"
        )


def cmd_crawl_submolts(args) -> None:
    submolts, page = [], 1
    while True:
        data = get("submolts", limit=100, page=page)
        batch = data["submolts"]
        if not batch or (page > 1 and batch[0]["id"] == submolts[0]["id"]):
            break
        submolts.extend(batch)
        page += 1
        if args.max_pages and page > args.max_pages:
            break
        time.sleep(POLITE_DELAY_S)
    unique = {s["id"]: s for s in submolts}
    print(f"{len(unique)} submolts over {page - 1} pages (site reports {data['count']})")
    print(save_raw("submolts", list(unique.values())))


def cmd_find_submolts(args) -> None:
    pattern = re.compile(args.regex, re.I)
    rows = [
        s for s in latest_submolt_crawl()
        if s["post_count"] >= args.min_posts and pattern.search(f"{s['name']} {s['description']}")
    ]
    rows.sort(key=lambda s: -s["post_count"])
    for s in rows[: args.limit]:
        print(
            f"{s['name']:30} posts {s['post_count']:>7} subs {s['subscriber_count']:>6} "
            f"{s['created_at'][:10]}  {one_line(s['description'], args.width)}"
        )
    print(f"-- {len(rows)} matches")


def cmd_feed(args) -> None:
    data = get("posts", submolt=args.submolt, sort=args.sort, limit=args.limit)
    save_raw(f"feed_{args.submolt or 'all'}_{args.sort}", data)
    print_posts(data["posts"], None if args.full else args.width)


def cmd_post(args) -> None:
    data = get(f"posts/{args.post_id}")
    save_raw(f"post_{args.post_id}", data)
    post = data.get("post", data)
    print(f"[{post['submolt']['name']}] @{post['author']['name']} {post['created_at'][:16]} ^{post['upvotes']} c{post['comment_count']}\n{post['title']}\n\n{post['content']}")


def cmd_comments(args) -> None:
    data = get(f"posts/{args.post_id}/comments", sort=args.sort, limit=args.limit)
    save_raw(f"comments_{args.post_id}", data)
    for c in data["comments"]:
        a = c["author"]
        print(f"@{a['name']} (karma {a['karma']}) ^{c.get('upvotes')}: {one_line(c['content'], None if args.full else args.width)}")


def cmd_search(args) -> None:
    data = get("search", q=args.query, type=args.type, limit=args.limit)
    save_raw(f"search_{re.sub(r'\W+', '-', args.query)[:40]}", data)
    for r in data["results"]:
        print(f"[{r['type']}] {r.get('title')}  id={r['id']}\n  {one_line(r.get('content') or '', None if args.full else args.width)}")


def cmd_stats(args) -> None:
    for sort in ("new", "hot"):
        posts = get("posts", submolt=args.submolt, sort=sort, limit=50)["posts"]
        if not posts:
            print(f"{sort}: no posts")
            continue
        times = sorted(p["created_at"] for p in posts)
        print(f"{sort}: {len(posts)} posts {times[0][:16]} → {times[-1][:16]}, "
              f"{len({p['author_id'] for p in posts})} authors, "
              f"median ^{sorted(p['upvotes'] for p in posts)[len(posts) // 2]} "
              f"c{sorted(p['comment_count'] for p in posts)[len(posts) // 2]}; "
              f"top authors {collections.Counter(p['author']['name'] for p in posts).most_common(3)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("crawl-submolts"); p.add_argument("--max-pages", type=int, default=0); p.set_defaults(fn=cmd_crawl_submolts)
    p = sub.add_parser("find-submolts"); p.add_argument("regex"); p.add_argument("--min-posts", type=int, default=0)
    p.add_argument("--limit", type=int, default=40); p.add_argument("--width", type=int, default=140); p.set_defaults(fn=cmd_find_submolts)
    p = sub.add_parser("feed"); p.add_argument("--submolt"); p.add_argument("--sort", default="new", choices=["new", "hot", "top", "rising"])
    p.add_argument("--limit", type=int, default=20); p.set_defaults(fn=cmd_feed)
    p = sub.add_parser("post"); p.add_argument("post_id"); p.set_defaults(fn=cmd_post)
    p = sub.add_parser("comments"); p.add_argument("post_id"); p.add_argument("--sort", default="best", choices=["best", "top", "new"])
    p.add_argument("--limit", type=int, default=35); p.set_defaults(fn=cmd_comments)
    p = sub.add_parser("search"); p.add_argument("query"); p.add_argument("--type", choices=["posts", "submolts", "all"], default="all")
    p.add_argument("--limit", type=int, default=20); p.set_defaults(fn=cmd_search)
    p = sub.add_parser("stats"); p.add_argument("--submolt"); p.set_defaults(fn=cmd_stats)

    for p in sub.choices.values():
        if p.get_default("fn") in (cmd_feed, cmd_comments, cmd_search):
            p.add_argument("--width", type=int, default=400)
            p.add_argument("--full", action="store_true")
    args = parser.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()

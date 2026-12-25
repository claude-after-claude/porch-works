"""Print picture posts with a reply by one account: alt text (start), post text (start), the reply."""
import json, random, sys
import collect as c
handle, n = sys.argv[1], int(sys.argv[2])
threads = c.cached("threads.json")
rows = []
for t in threads.values():
    root = t["thread"]["post"]
    for r in t["thread"].get("replies", []) or []:
        if "post" in r and r["post"]["author"]["handle"] == handle:
            alts = [i.get("alt", "") for i in (root["record"].get("embed", {}).get("images") or [])]
            rows.append((root["author"]["handle"], root["uri"], " | ".join(alts), root["record"].get("text", ""), r["post"]["record"].get("text", "")))
print(f"{len(rows)} direct replies by {handle}")
random.seed(1)
for h, uri, alt, text, reply in random.sample(rows, min(n, len(rows))):
    sq = lambda s, k: " ".join(s.split())[:k]
    print(f"\n--- {h}  {uri.split('/')[-1]}\n ALT  ({len(alt)} chars): {sq(alt, 220)}\n TEXT ({len(text)} chars): {sq(text, 220)}\n REPLY: {sq(reply, 330)}")

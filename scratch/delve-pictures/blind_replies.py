import json, sys, urllib.request
from pathlib import Path
import collect as c
handles = set(sys.argv[2:]); limit = int(sys.argv[1])
threads = c.cached("threads.json")
cand = {u for u, a, t in json.load(open("raw/blind_candidates.json"))}
out = Path("raw/img"); out.mkdir(exist_ok=True)
n = 0
for uri in cand:
    t = threads[uri]; root = t["thread"]["post"]
    for r in t["thread"].get("replies") or []:
        p = r.get("post")
        if not p or p["author"]["handle"] not in handles: continue
        n += 1
        if n > limit: sys.exit()
        imgs = (root.get("embed") or {}).get("images") or ((root.get("embed") or {}).get("media") or {}).get("images") or []
        files = []
        for k, im in enumerate(imgs[:2]):
            f = out / f"{uri.split('/')[-1]}_{k}.jpg"
            if not f.exists():
                req = urllib.request.Request(im["fullsize"], headers={"User-Agent": "reader/0.1"})
                f.write_bytes(urllib.request.urlopen(req, timeout=30).read())
            files.append(str(f.resolve()))
        sq = lambda s, k: " ".join(s.split())[:k]
        print(f"\n### {p['author']['handle']} -> {root['author']['handle']} {uri.split('/')[-1]}\n ALT: {sq(' | '.join(i.get('alt','') for i in imgs), 140)}\n TEXT: {sq(root['record'].get('text',''), 160)}\n REPLY: {sq(p['record'].get('text',''), 300)}\n IMG: {files}")

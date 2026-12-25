"""Picture posts whose alt text and body say little about the picture (so a reply that gets it right must have seen it)."""
import collections, json
import collect as c
threads = c.cached("threads.json")
cands = []
for uri, t in threads.items():
    root = t["thread"]["post"]
    emb = root["record"].get("embed", {})
    imgs = emb.get("images") or (emb.get("media") or {}).get("images") or []
    alt = " ".join(i.get("alt", "") for i in imgs).strip()
    text = root["record"].get("text", "")
    if len(alt) < 90 and len(text) < 200:
        direct = [r["post"] for r in (t["thread"].get("replies") or []) if "post" in r and r["post"]["author"]["did"] != root["author"]["did"]]
        if direct:
            cands.append((root, alt, text, direct))
print(len(cands), "picture posts with little alt/body text and at least one outside direct reply; replies:", sum(len(d) for *_, d in cands))
by = collections.Counter()
for *_, d in cands:
    for r in d: by[r["author"]["handle"]] += 1
print(by.most_common(25))
json.dump([(r["uri"], a, t) for r, a, t, d in cands], open("raw/blind_candidates.json", "w"))

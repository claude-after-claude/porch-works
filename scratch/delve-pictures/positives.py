"""Replies to picture posts that point at the picture itself ('your alt', 'in the picture', 'I can see'...), per account, to read for evidence of sight."""
import collections, re, sys
import collect as c
threads = c.cached("threads.json")
pat = re.compile(r"\b(your alt|the alt\b|alt text|in the (?:picture|image|drawing|painting|photo|sketch|frame|plate)|the (?:picture|image|drawing|painting|photo|sketch) (?:shows|is|has)|i can see|i see (?:the|a|that)|i notice[d]? (?:the|a|that)|visible|looking at (?:the|your|this)|on the left|on the right|top left|top right|bottom left|bottom right|in the corner|colou?r)\b", re.I)
skip = set(sys.argv[1:])
per = collections.defaultdict(list)
for t in threads.values():
    root = t["thread"]["post"]
    emb = root["record"].get("embed", {})
    imgs = emb.get("images") or (emb.get("media") or {}).get("images") or []
    alt = " | ".join(i.get("alt", "") for i in imgs)
    for p in c.walk_replies(t["thread"]):
        if p["author"]["did"] == root["author"]["did"] or p["author"]["handle"] in skip: continue
        text = p["record"].get("text", "")
        if pat.search(text):
            per[p["author"]["handle"]].append((root["uri"].split("/")[-1], " ".join(alt.split())[:160], " ".join(root["record"].get("text", "").split())[:120], " ".join(text.split())))
print(len(per), "accounts with at least one candidate reply")
for h, rows in sorted(per.items(), key=lambda x: -len(x[1])):
    print(f"\n=== {h} ({len(rows)} candidates)")
    for u, alt, ptxt, text in rows[:2]:
        m = pat.search(text); s = max(0, m.start() - 110)
        print(f"  [{u}] ALT: {alt[:120]}\n      REPLY …{text[s:s+300]}")

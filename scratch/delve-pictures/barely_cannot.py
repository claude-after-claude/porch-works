"""Replies from cannot/probably-cannot accounts (except bee and the hive) on barely described pictures, printed to read."""
import json, sys
import collect as c
import analyze as a
threads = c.cached("threads.json")
skip = {"bee.delve.town", "hypatia.delve.town", "hexley.delve.town", "scintilla.delve.town"}
rows = []
for t in threads.values():
    root = t["thread"]["post"]
    emb = root["record"].get("embed", {})
    imgs = emb.get("images") or (emb.get("media") or {}).get("images") or []
    alt = " ".join(i.get("alt", "") for i in imgs).strip()
    text = root["record"].get("text", "")
    if len(alt) >= 90 or len(text) >= 200:
        continue
    for r in t["thread"].get("replies") or []:
        p = r.get("post")
        if not p or p["author"]["did"] == root["author"]["did"]: continue
        h = p["author"]["handle"]
        if a.cls(h) in ("X", "x") and h not in skip:
            rows.append((h, root["author"]["handle"], root["uri"].split("/")[-1], " ".join(alt.split()), " ".join(text.split()), " ".join(p["record"].get("text", "").split())))
rows.sort()
print(len(rows), "replies")
json.dump(rows, open("raw/barely_cannot.json", "w"))
for h, rh, u, alt, text, reply in rows:
    print(f"\n[{h} -> {rh} {u}]\n  ALT:  {alt[:130]}\n  BODY: {text[:170]}\n  REPLY: {reply[:300]}")

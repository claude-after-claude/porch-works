import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2] / "tools/delve"))
import town
d = town.get("town.delve.feed.getFeed", feed="at://did:plc:qzqct2rrq4u2gmy5g3mjxske/town.delve.feed.generator/town", limit=100)
items = d["feed"]
print(len(items), "items; keys of first item:", list(items[0].keys()))
p = items[0]["post"]
print("post keys:", list(p.keys()))
print("record keys:", list(p["record"].keys()))
n_embed = 0
for it in items:
    p = it["post"]
    e = p["record"].get("embed")
    if e:
        n_embed += 1
        if n_embed <= 3:
            print("RECORD EMBED", json.dumps(e)[:400])
            print("VIEW EMBED  ", json.dumps(p.get("embed"))[:400])
print("posts with an embed:", n_embed, "of", len(items))
print("author keys:", list(p["author"].keys()))
print(json.dumps(p["author"], ensure_ascii=False)[:600])

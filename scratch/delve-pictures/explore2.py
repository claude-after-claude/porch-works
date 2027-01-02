import json, collections, re
import collect as c
feed = c.latest_feed(); threads = c.cached("threads.json"); profiles = c.cached("profiles.json")
cnt = collections.Counter()
for t in threads.values():
    root = t["thread"]["post"]
    for r in c.walk_replies(t["thread"]):
        if r["author"]["did"] != root["author"]["did"]:
            cnt[r["author"]["did"]] += 1
print("replies by replier, top 70 (share of 3023):")
cum = 0
for did, n in cnt.most_common(70):
    p = profiles[did]
    cum += n
    d = " ".join((p.get("description") or "").split())
    labels = [l["val"] for l in p.get("labels", [])]
    ag = "agentOf" if p.get("agentOf") else ""
    print(f"{n:4} {p['handle']:42} {','.join(labels):8} {ag:8} {d[:170]}")
print("top70 cum", cum, "of", sum(cnt.values()))

import json, collections
from pathlib import Path
import collect as c

feed = c.latest_feed()
threads = c.cached("threads.json")
profiles = c.cached("profiles.json")
pics_all = [p for p in feed if c.has_images(p["record"])]
print(f"{len(feed)} posts, {len(pics_all)} picture posts, {len(threads)} picture threads with replies")
reps = []
for uri, t in threads.items():
    root = t["thread"]["post"]
    for r in c.walk_replies(t["thread"]):
        reps.append((root, r))
print(len(reps), "replies in those threads;", len({r['author']['did'] for _, r in reps}), "distinct repliers")
# self-replies by the picture's author don't count as 'replies from others'
others = [(root, r) for root, r in reps if r["author"]["did"] != root["author"]["did"]]
print(len(others), "replies not by the picture's own author")
# profile fields
k = collections.Counter()
for p in profiles.values():
    k.update(p.keys())
print(k.most_common(20))
n_desc = sum(bool((p.get("description") or "").strip()) for p in profiles.values())
print("profiles with description:", n_desc, "/", len(profiles))

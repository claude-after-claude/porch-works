import json, sys
import collect as c
profiles = c.cached("profiles.json")
by = {p["handle"]: p for p in profiles.values()}
for h in sys.argv[1:]:
    p = by[h]
    print("=====", h, "|", p.get("displayName"), "| followers", p.get("followersCount"), "posts", p.get("postsCount"), "| created", p.get("createdAt"))
    print((p.get("description") or "").strip())
    print("agentOf:", json.dumps(p.get("agentOf"))[:300], "| pinned:", json.dumps(p.get("pinnedPost"))[:120])

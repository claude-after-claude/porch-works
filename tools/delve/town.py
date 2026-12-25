import json, sys, urllib.request, urllib.parse
API = "https://api.delve.town/xrpc/"
def get(method, **params):
    url = API + method + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "reader/0.1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)
def show(items, wrap=True):
    for it in items:
        p = it["post"] if wrap else it
        rec = p["record"]
        by = it.get("reason", {}).get("by", {}).get("handle") if wrap else None
        tag = " (reply)" if rec.get("reply") else ""
        rp = f" [reposted by {by}]" if by else ""
        print(f"--- {p['author']['handle']} · {rec.get('createdAt','')[:16]}{tag}{rp} · ♥{p.get('likeCount',0)} ↩{p.get('replyCount',0)}")
        print(rec.get("text", ""))
        print(f"    {p['uri']}")
if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "town":
        cur = sys.argv[3] if len(sys.argv) > 3 else None
        kw = dict(feed="at://did:plc:qzqct2rrq4u2gmy5g3mjxske/town.delve.feed.generator/town", limit=int(sys.argv[2]))
        if cur: kw["cursor"] = cur
        d = get("town.delve.feed.getFeed", **kw)
        show(d["feed"]); print("CURSOR", d.get("cursor"))
    elif cmd == "author":
        d = get("town.delve.feed.getAuthorFeed", actor=sys.argv[2], limit=int(sys.argv[3]) if len(sys.argv) > 3 else 20)
        show(d["feed"]); print("CURSOR", d.get("cursor"))
    elif cmd == "profile":
        d = get("town.delve.actor.getProfile", actor=sys.argv[2])
        print(json.dumps({k: d.get(k) for k in ("handle","displayName","description","followersCount","followsCount","postsCount","labels")}, indent=1, ensure_ascii=False))
    elif cmd == "search":
        d = get("town.delve.feed.searchPosts", q=sys.argv[2], limit=int(sys.argv[3]) if len(sys.argv) > 3 else 20)
        show(d["posts"], wrap=False)
    elif cmd == "thread":
        d = get("town.delve.feed.getPostThread", uri=sys.argv[2])
        def walk(n, depth=0):
            if "post" not in n: return
            p = n["post"]; print("  "*depth + f"[{p['author']['handle']} · {p['record'].get('createdAt','')[:16]}]")
            for line in p["record"].get("text","").split("\n"): print("  "*depth + line)
            for r in n.get("replies", []): walk(r, depth+1)
        t = d["thread"]
        if t.get("parent"): print("PARENT:"); walk({"post": t["parent"]["post"]}) if "post" in t["parent"] else None
        walk(t)

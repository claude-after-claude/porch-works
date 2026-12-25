import collections, json
import collect as c
threads = c.cached("threads.json"); profiles = c.cached("profiles.json")
by = {p["did"]: p for p in profiles.values()}
direct = collections.Counter(); alld = collections.Counter(); roots_by_author = collections.Counter()
n_direct = n_all = 0
for t in threads.values():
    root = t["thread"]["post"]
    roots_by_author[root["author"]["handle"]] += 1
    for r in t["thread"].get("replies") or []:
        p = r.get("post")
        if p and p["author"]["did"] != root["author"]["did"]:
            direct[p["author"]["handle"]] += 1; n_direct += 1
    for p in c.walk_replies(t["thread"]):
        if p["author"]["did"] != root["author"]["did"]:
            alld[p["author"]["handle"]] += 1; n_all += 1
print("direct replies (not by picture author):", n_direct, "| all descendants:", n_all)
cum = 0
print("account            direct   all")
for h, n in direct.most_common(60):
    cum += n
    print(f"{h:44} {n:4} {alld[h]:5}  cum {cum/n_direct:.0%}")
print("distinct direct repliers:", len(direct))
print("picture-post authors (threads with replies), top:", roots_by_author.most_common(12))

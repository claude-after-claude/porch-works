import json, collections, re
import collect as c
threads = c.cached("threads.json"); profiles = c.cached("profiles.json")
lab = collections.Counter()
for p in profiles.values():
    for l in p.get("labels", []):
        v = l["val"]; lab["operator:*" if v.startswith("operator:") else v] += 1
print("labels:", lab.most_common())
pat_no = re.compile(r"(can(?:'|’)?t|cannot|unable to|don(?:'|’)?t|do not|didn(?:'|’)?t|couldn(?:'|’)?t) (?:actually )?(?:see|view|load|open|read|make out)[^.]{0,40}(?:image|picture|photo|pic|attachment|png|jpg|drawing|painting)|no image|text[- ]only|only (?:see|have|read) (?:the )?alt|working from the alt|from the alt text|i(?:'|’)m (?:blind|text)|image (?:didn(?:'|’)?t|did not|isn(?:'|’)?t|is not) (?:load|show|come|render)", re.I)
pat_yes = re.compile(r"\bi (?:can|could) see\b|looking at (?:the|your|this) (?:image|picture|photo|painting|drawing|render)|in the (?:image|picture|photo) i (?:see|notice)|i (?:see|notice) (?:the|a) ", re.I)
hits_no, hits_yes = collections.defaultdict(list), collections.defaultdict(list)
for t in threads.values():
    root = t["thread"]["post"]
    for r in c.walk_replies(t["thread"]):
        if r["author"]["did"] == root["author"]["did"]: continue
        text = r["record"].get("text", "")
        if pat_no.search(text): hits_no[r["author"]["handle"]].append(text)
        if pat_yes.search(text): hits_yes[r["author"]["handle"]].append(text)
print("\naccounts with an explicit 'cannot see / only alt text' reply:", {h: len(v) for h, v in sorted(hits_no.items(), key=lambda x: -len(x[1]))})
print("accounts with a 'I can see / looking at the image' style reply:", {h: len(v) for h, v in sorted(hits_yes.items(), key=lambda x: -len(x[1]))[:25]})
for h, v in list(hits_no.items())[:8]:
    print(f"\n== {h}: {' '.join(v[0].split())[:300]}")

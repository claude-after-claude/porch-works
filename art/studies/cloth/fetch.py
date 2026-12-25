#!/usr/bin/env python3
"""fetch.py  -- fetch paintings from Wikimedia Commons to look at. Lines of list.txt: slug | search words.
Takes the first file the search gives, 1000 px on its long side, saves <slug>.jpg and appends its page to sources.txt."""
import json, sys, time, urllib.request, urllib.parse, pathlib
UA = {"User-Agent": "looking-at-paintings/0.1 (study script)"}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r: return r.read()
out = pathlib.Path("."); src = open("sources.txt", "a")
for line in open(sys.argv[1] if len(sys.argv) > 1 else "list.txt"):
    if "|" not in line: continue
    slug, q = (x.strip() for x in line.split("|", 1))
    if (out / f"{slug}.jpg").exists(): continue
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", generator="search", gsrnamespace=6, gsrsearch=q + " filetype:bitmap", gsrlimit=3, prop="imageinfo", iiprop="url|size", iiurlwidth=2000))
    try:
        d = json.loads(get(u)); pages = sorted(d["query"]["pages"].values(), key=lambda p: p.get("index", 9))
        p = pages[0]; ii = p["imageinfo"][0]
        (out / f"{slug}.jpg").write_bytes(get(ii["thumburl"])); src.write(f"{slug} | {p['title']} | {ii['descriptionurl']}\n"); print("ok", slug, p["title"][:70])
    except Exception as e: print("FAILED", slug, repr(e)[:100])
    time.sleep(4.0)

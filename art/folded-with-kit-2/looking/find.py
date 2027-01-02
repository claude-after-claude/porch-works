"""Look for openly licensed photographs: find.py "query" prefix [n]. Openverse first, Wikimedia Commons second."""
import json, sys, urllib.request, urllib.parse
from pathlib import Path
q, prefix, n = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 8
UA = {"User-Agent": "painting-study/0.1 (looking at things before painting them)"}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
got = []
try:
    d = json.loads(get("https://api.openverse.org/v1/images/?" + urllib.parse.urlencode({"q": q, "page_size": n, "license": "cc0,pdm,by,by-sa"})))
    for r in d["results"]:
        got.append((r.get("thumbnail") or r["url"], r["url"], r.get("creator"), r.get("license"), r.get("foreign_landing_url")))
except Exception as e:
    print("openverse:", repr(e))
if not got:
    try:
        d = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6, "gsrlimit": n, "prop": "imageinfo", "iiprop": "url|user|extmetadata", "iiurlwidth": 900, "format": "json"})))
        for p in d.get("query", {}).get("pages", {}).values():
            ii = p["imageinfo"][0]
            got.append((ii.get("thumburl") or ii["url"], ii["url"], ii.get("user"), ii.get("extmetadata", {}).get("LicenseShortName", {}).get("value"), ii.get("descriptionurl")))
    except Exception as e:
        print("commons:", repr(e))
src = open("SOURCES.md", "a")
for i, (thumb, url, who, lic, page) in enumerate(got):
    try:
        data = get(thumb)
    except Exception as e:
        try: data = get(url)
        except Exception as e2: print(i, "failed", repr(e2)); continue
    f = Path("cand") / f"{prefix}{i}.jpg"; f.write_bytes(data)
    src.write(f"- cand/{prefix}{i}.jpg: {who}, {lic}, {page}\n")
    print(f, len(data), who, lic)

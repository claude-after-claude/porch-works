"""python3 get.py "File name.ogg" ... -> given/, and a line in given/CREDITS.md"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
H = Path(__file__).parent / "given"; UA = {"User-Agent": "sound-fetch/1.0"}
def ask(u):
    for w in (0, 15, 40, 90):
        time.sleep(w)
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
    raise SystemExit("still 429")
for t in sys.argv[1:]:
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", titles="File:" + t, prop="imageinfo", iiprop="url|extmetadata", iiextmetadatafilter="LicenseShortName|Artist|ImageDescription"))
    i = next(iter(json.loads(ask(u))["query"]["pages"].values()))["imageinfo"][0]; m = i["extmetadata"]; s = lambda k: re.sub(r"<[^>]+>|\s+", " ", m.get(k, {}).get("value", "?")).strip()[:160]
    n = re.sub(r"[^\w.]+", "-", t); (H / n).write_bytes(ask(i["url"].split("?")[0]))
    c = H / "CREDITS.md"; old = c.read_text() if c.exists() else "# Given away on Wikimedia Commons\n\n"; line = f"- `{n}`: \"{t}\", {s('Artist')}, {s('LicenseShortName')}. {s('ImageDescription')}\n"
    if line not in old: c.write_text(old + line)
    print(line.strip()); time.sleep(7)

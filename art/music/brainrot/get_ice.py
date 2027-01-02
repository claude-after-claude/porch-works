"""Ice that really cracks, and a metal thing that really drops. Wikimedia Commons."""
import json, re, subprocess, time, urllib.parse, urllib.request
from pathlib import Path
H = {"User-Agent": "porch-music/1.0"}; out = []
for name, t in {"ice-crack": "Sound of cracking ice.ogg", "metal-drop": "Dropmetalthing.ogg"}.items():
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", titles="File:" + t, prop="imageinfo", iiprop="url|extmetadata"))
    i = next(iter(json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=20))["query"]["pages"].values()))["imageinfo"][0]; m = i["extmetadata"]; c = lambda k: re.sub(r"\s+", " ", re.sub("<[^>]+>", "", m.get(k, {}).get("value", "?"))).strip()
    f = Path("given") / f"{name}.ogg"; f.write_bytes(urllib.request.urlopen(urllib.request.Request(i["url"], headers=H), timeout=30).read()); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-ac", "1", "-ar", "44100", f.with_suffix(".flac")], check=True)
    out.append(f"{name}.ogg  {t} | {c('Artist')[:60]} | {c('LicenseShortName')} | {c('ImageDescription')[:140]} | {i['descriptionurl']}"); time.sleep(3)
Path("given/CREDITS-ice.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))

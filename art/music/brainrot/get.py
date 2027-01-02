"""The man who bleats like a goat (stilgar) and a herd of real ones (stephan): both given to everybody, public domain, on Wikimedia Commons."""
import json, subprocess, urllib.parse, urllib.request
from pathlib import Path
H = {"User-Agent": "porch-music/1.0"}
for name, t in {"man": "Man bleats like goat or.ogg", "herd": "Herd of goats bleating.ogg"}.items():
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", titles="File:" + t, prop="imageinfo", iiprop="url|extmetadata"))
    i = next(iter(json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H)))["query"]["pages"].values()))["imageinfo"][0]
    f = Path("given") / f"{name}.ogg"; f.write_bytes(urllib.request.urlopen(urllib.request.Request(i["url"], headers=H)).read())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-ac", "1", "-ar", "44100", f.with_suffix(".flac")], check=True); print(name, i["extmetadata"]["LicenseShortName"]["value"], i["descriptionurl"])

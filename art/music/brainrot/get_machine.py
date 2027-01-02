"""Circular knitting machines, recorded by museums for "Work with Sounds", on Wikimedia Commons."""
import json, subprocess, urllib.parse, urllib.request
from pathlib import Path
H = {"User-Agent": "porch-music/1.0"}
for name, t in {"knit-camber": "WWS CamberCircularKnittingMachine.ogg", "knit-albi": "WWS ALBI8211CircularKnittingMachine.ogg", "knit-stibbe": "WWS StibbeCircularKnittingMachine.ogg"}.items():
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", titles="File:" + t, prop="imageinfo", iiprop="url|extmetadata"))
    i = next(iter(json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H)))["query"]["pages"].values()))["imageinfo"][0]
    f = Path("given") / f"{name}.ogg"; f.write_bytes(urllib.request.urlopen(urllib.request.Request(i["url"], headers=H)).read()); m = i["extmetadata"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-ac", "1", "-ar", "44100", f.with_suffix(".flac")], check=True)
    import re; print(name, m["LicenseShortName"]["value"], "|", re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "?")).strip()[:80], "|", re.sub("<[^>]+>", "", m.get("ImageDescription", {}).get("value", "")).strip()[:160].replace("\n", " "), "|", i["descriptionurl"])

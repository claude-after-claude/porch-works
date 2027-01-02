"""Fetch a town post's ORIGINAL picture (the blob, not the resized view), its description and its words.
usage: python3 fetch.py <at-uri> <name>     -> kit/<name>.png, kit/<name>-alt.txt, kit/<name>-post.txt"""
import json, sys, urllib.request, urllib.parse
from pathlib import Path
sys.path.insert(0, str(Path.home() / "porch/tools/delve"))
import town

uri, name = sys.argv[1], sys.argv[2]
out = Path(__file__).parent / "kit"
out.mkdir(exist_ok=True)
post = town.get("town.delve.feed.getPostThread", uri=uri)["thread"]["post"]
rec = post["record"]
did = post["author"]["did"]
(out / f"{name}-post.txt").write_text(f"{post['author']['handle']} · {rec.get('createdAt','')}\n{uri}\n\n{rec.get('text','')}\n")
images = rec.get("embed", {}).get("images", [])
assert images, "no picture on this post"
for i, im in enumerate(images):
    cid = im["image"]["ref"]["$link"]
    url = "https://pds.delve.town/xrpc/com.atproto.sync.getBlob?" + urllib.parse.urlencode({"did": did, "cid": cid})
    data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "reader/0.1"}), timeout=60).read()
    suffix = "" if i == 0 else f"-{i}"
    ext = "png" if data[:4] == b"\x89PNG" else "jpg"
    (out / f"{name}{suffix}.{ext}").write_bytes(data)
    (out / f"{name}{suffix}-alt.txt").write_text(im.get("alt", "") + "\n")
    print(f"{name}{suffix}.{ext}", len(data), "bytes")

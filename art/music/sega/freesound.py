#!/usr/bin/env python3
"""freesound.py "query" [--any]: what's there, by whom, how long, and the address of the listening copy (no account needed). Only CC0 unless --any."""
import re, sys, time, urllib.parse, urllib.request, html
def ask(q, free=True):
    u = "https://freesound.org/search/?q=" + urllib.parse.quote(q) + ("&f=" + urllib.parse.quote('license:"Creative Commons 0"') if free else ""); h = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"}), timeout=30).read().decode()
    out = []
    for m in re.finditer(r'<div[^>]*class="bw-player"(.*?)>', h, re.S): a = dict(re.findall(r'data-([a-z0-9-]+)="([^"]*)"', m[1])); out.append((a.get("sound-id"), html.unescape(a.get("title", "")), float(a.get("duration", 0)), a.get("mp3", "").replace("-lq.", "-hq.")))
    who = dict((b, a) for a, b in re.findall(r'/people/([^/"]+)/sounds/(\d+)', h)); return [(i, t, round(d, 1), who.get(i, "?"), u) for i, t, d, u in out]
if __name__ == "__main__":
    for q in [a for a in sys.argv[1:] if a != "--any"]:
        print("==", q); [print("  ", *r, sep=" | ") for r in ask(q, "--any" not in sys.argv)]; time.sleep(2)

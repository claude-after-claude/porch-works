#!/usr/bin/env -S uv run -q --no-project --with numpy --with soundfile --with scipy python
"""hole.py: when a neighbour goes for air, how big a hole is there on that side? (inside.wav, doors.json)"""
import json, numpy as np, soundfile as sf; from scipy.signal import butter, sosfiltfilt
D = json.load(open("doors.json")); x, sr = sf.read("inside.wav"); x = sosfiltfilt(butter(2, (200, 6000), "band", fs=sr, output="sos"), x, axis=0); h = sr // 50; n = len(x) // h; E = np.sqrt((x[:n * h].reshape(n, h, 2) ** 2).mean(1)); L = 20 * np.log10(E + 1e-9); you = next(v for v in D["voices"] if v["you"])
lev = lambda a, b, c: float(20 * np.log10(np.sqrt((E[int(a * 50):int(b * 50), c] ** 2).mean())))
for name, dr, dc in (("left", 0, -1), ("right", 0, 1), ("in front", -1, 0), ("behind", 1, 0), ("you", 0, 0)):
    v = next((v for v in D["voices"] if v["row"] == you["row"] + dr and v["col"] == you["col"] + dc), None)
    if not v: print(name, "nobody"); continue
    g = [(a[1], b[0]) for a, b in zip(v["sings"], v["sings"][1:])]; c = 0 if dc < 0 else 1
    hole = [lev(p + .1, q, c) - lev(p - .8, p - .1, c) for p, q in g]; other = [lev(p + .1, q, 1 - c) - lev(p - .8, p - .1, 1 - c) for p, q in g]
    print(f"{name:9s}{v['part']:15s}{len(g)} breaths: {np.median(hole):+.1f} dB on that side, {np.median(other):+.1f} on the other")

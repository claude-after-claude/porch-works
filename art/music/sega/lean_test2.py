#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""lean_test2.py: ten more, in the calmer mix, with half the lean as well. -> test/more-SEED-KIND.mp3"""
import subprocess, drums; from drums import *
full = {k: tuple(v) for k, v in LEAN.items()}
for seed in range(1, 11):
    bpm = (98, 102, 106, 110, 114, 118, 100, 108, 112, 120)[seed - 1]
    for kind, by in (("none", 0.), ("half", .5), ("real", 1.)):
        for k in LEAN: LEAN[k] = tuple(by * x for x in full[k])
        B = Band(Time([(0, bpm), (40, bpm + 2)], 36), 36, "real" if by else "none", seed)
        for b in range(18):
            P = dict(BAR)
            if b % 8 == 7: P = {0: ("boum", 1.), 1: ("tak", .5), 2: ("TAK", .7), 3: ("TAK", .8), 4: ("tak", .6), 4.5: ("tak", .6), 5: ("TAK", .95)}
            ravanne(B, b, P); maravanne(B, b, 1.3); triangle(B, b) if b > 1 else None
        sf = __import__("soundfile"); sf.write("t2.wav", finish(yard(sum(B.bus.values()))), SR); subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "t2.wav", "-c:a", "libmp3lame", "-b:a", "192k", f"test/more-{seed}-{kind}.mp3"], check=True)
Path("t2.wav").unlink(); print("ok")

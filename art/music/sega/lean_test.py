#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""lean_test.py: the same drums three times, only the lean is different: none, random, real. -> test/lean-*.wav"""
import sys, soundfile as sf; from pathlib import Path; from drums import *
(H / "test").mkdir(exist_ok=True)
for seed in (1, 2, 3, 4):
    bpm = (104, 112, 118, 108)[seed - 1]
    for lean in ("none", "random", "real"):
        B = Band(Time([(0, bpm), (48, bpm + 3)], 44), 44, lean, seed)
        for b in range(22):
            fill = b % 8 == 7; P = dict(BAR)
            if fill: P = {0: ("boum", 1.), 1: ("tak", .5), 2: ("TAK", .7), 3: ("TAK", .8), 3.5: ("tak", .5), 4: ("tak", .6), 4.5: ("tak", .6), 5: ("TAK", .95)}
            elif b % 4 == 3: P[1] = ("boum", .5)
            ravanne(B, b, P); maravanne(B, b) if b > 1 else None; triangle(B, b) if b > 3 else None
        x = finish(yard(sum(B.bus.values()))); sf.write(H / f"test/lean-{seed}-{lean}.wav", x, SR)
        print(seed, lean, round(len(x) / SR, 1), {k: round(float(20 * np.log10(rms(v))), 1) for k, v in B.bus.items()})

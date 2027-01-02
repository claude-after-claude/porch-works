#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""strokes_lib.py: cuts the given-away recordings into single strokes, says what each is, writes lib/*.npy and lib.json. Sounds: see CREDITS.md"""
import json, numpy as np, soundfile as sf; from pathlib import Path; from scipy.signal import butter, sosfiltfilt
F = Path("/var/tmp/sega/free"); H = Path(__file__).resolve().parent; SR = 44100; L = {}; (H / "lib").mkdir(exist_ok=True)
def cut(name, rise=9, floor=32, gap=.06, most=.6):
    x, sr = sf.read(F / f"{name}.wav"); assert sr == SR; x = np.r_[np.random.default_rng(0).normal(size=4410) * 1e-5, x]; h = 110; e = np.sqrt(np.convolve(x ** 2, np.hanning(331) / np.hanning(331).sum(), "same") + 1e-12)[::h]; D = 20 * np.log10(e); d = np.r_[np.zeros(4), D[4:] - D[:-4]]; top = D.max(); on = []
    for i in range(4, len(D) - 9):
        if d[i] > rise and d[i] >= d[i - 1] and d[i] > d[i + 1] and D[i:i + 9].max() > top - floor and (not on or (i - on[-1]) * h / SR > gap): on.append(i)
    out = []
    for a, b in zip(on, on[1:] + [len(D)]):
        s = a * h; w = x[max(0, s - 500):s + 300]; thr = .12 * abs(x[s:s + 900]).max(); q = np.nonzero(abs(w) > thr)[0]; s = max(0, max(0, s - 500) + (int(q[0]) if len(q) else 500) - 30); y = x[s:min(b * h - 250, s + int(most * SR))].copy()
        if len(y) < 1200: continue
        n = len(y); y[-min(600, n // 3):] *= np.linspace(1, 0, min(600, n // 3)); z = y[:int(.12 * SR)]; P = np.abs(np.fft.rfft(z * np.exp(-np.arange(len(z)) / len(z)), 16384)) ** 2; f = np.fft.rfftfreq(16384, 1 / SR); tot = P[f > 30].sum(); part = lambda lo, hi: float(P[(f >= lo) & (f < hi)].sum() / tot)
        out.append((y, dict(at=round(s / SR, 2), peak=float(abs(y).max()), loud=float(np.sqrt((y[:int(.06 * SR)] ** 2).mean())), low=part(40, 150), mid=part(150, 600), high=part(1500, 9000), cent=float((P * f).sum() / P.sum()), long=round(n / SR, 3))))
    return out
def keep(key, items):
    for i, (y, m) in enumerate(items): np.save(H / "lib" / f"{key}{i:02d}.npy", (y / abs(y).max()).astype("float32"))
    L[key] = [m for _, m in items]; print(f"{key:12s} {len(items):3d}", " ".join(f"{m['at']}s(low{m['low']:.2f} high{m['high']:.3f} {m['long']})" for _, m in items[:6]))
D = cut("framedrum18-subax-548258"); M = max(m["loud"] for _, m in D)
print("lowest:", sorted([(round(q[1]["low"], 2), q[1]["long"], round(q[1]["loud"] / M, 2), q[1]["at"]) for q in D], reverse=True)[:16]); boum = sorted([q for q in D if q[1]["low"] > .25 and q[1]["long"] > .14 and q[1]["loud"] > .06 * M], key=lambda q: -q[1]["low"] * min(.35, q[1]["long"]))[:10]; keep("boum", boum)
tak = sorted([q for q in D if q[1]["low"] < .45 and q[1]["high"] > .05 and q[1]["loud"] > .12 * M], key=lambda q: -q[1]["high"])[:16]; keep("tak", tak)
ti = sorted([q for q in D if q[1]["loud"] < .2 * M and q[1]["low"] < .6 and q[1]["long"] < .3], key=lambda q: q[1]["loud"])[:20]; keep("ti", ti)
keep("bendir", cut("bendir-barisbozkurt-140291", most=1.2)); keep("deep", cut("framedrum-cabled_mess-345636", most=1.5)[:1])
S = cut("poppyseed-Roger-439733", rise=5, floor=14, gap=.07, most=.22); S = [q for q in S if .08 < q[1]["long"]]; keep("seeds", sorted(S, key=lambda q: -q[1]["loud"])[10:90])
T = cut("latintriangle-Freddythehat", rise=7, floor=26, most=1.3); keep("ting", [q for q in T if q[1]["long"] > .45]); keep("tik", [q for q in T if q[1]["long"] <= .5][:20])
keep("clap", sorted(cut("claps-Yuval-197435", rise=8, floor=14, gap=.05, most=.25), key=lambda q: -q[1]["loud"])[:60])
(H / "lib.json").write_text(json.dumps(L, indent=0))

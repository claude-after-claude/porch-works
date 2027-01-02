#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy python
"""strokes.py x.npz ROT: for each of the six places in the two-beat bar: how many eighths after its own place does the stroke come, how hard, how much does that vary? The beat is smoothed over 12 beats, so that a stroke can really be early."""
import sys, json, numpy as np; from scipy.signal import savgol_filter
Z = np.load(sys.argv[1]); rot = int(sys.argv[2]); T = Z["beats"] - Z["a"]; DT = float(Z["dt"]); T = savgol_filter(T, 13, 2); T = T[rot:]; R = np.random.default_rng(0); cyc = (len(T) - 1) // 2; out = {}
def strokes(v):
    thr = np.percentile(v, 60); A = np.full((cyc, 6), np.nan); G = np.zeros((cyc, 6))
    for c in range(cyc):
        for p in range(6):
            k, r = 2 * c + p // 3, p % 3; e = (T[k + 1] - T[k]) / 3; m = T[k] + r * e; i0, i1 = int((m - .36 * e) / DT), int((m + .36 * e) / DT) + 1
            if i0 < 0 or i1 >= len(v): continue
            w = v[i0:i1]; j = int(np.argmax(w)); G[c, p] = w[j]
            if w[j] > thr and 0 < j < len(w) - 1: A[c, p] = ((i0 + j) * DT - m) / e
    return A, G
ms = np.median(np.diff(T)) / 3 * 1000; print(f"{cyc} bars of two beats; an eighth is {ms:.0f} ms in the middle")
for n in ("low", "body", "slap", "air"):
    A, G = strokes(Z[n]); g = np.median(G, 0); g /= g.max(); line = []
    for p in range(6):
        d = A[:, p]; d = d[np.isfinite(d)]; b = [np.median(R.choice(d, len(d))) for _ in range(400)]; line.append((round(float(np.median(d)), 3), round(float(np.percentile(b, 2.5)), 3), round(float(np.percentile(b, 97.5)), 3), round(float(np.subtract(*np.percentile(d, (75, 25)))) / 1.35, 3), round(float(g[p]), 2), len(d)))
    out[n] = line; print(f"\n{n}"); [print(f"   {p}: {q[0]:+.3f} eighths [{q[1]:+.3f} {q[2]:+.3f}] = {q[0] * ms:+4.0f} ms, spread {q[3] * ms:3.0f} ms, hard {q[4]:.2f}, n {q[5]}") for p, q in enumerate(line)]
    h = cyc // 2; A1, A2 = np.nanmedian(A[:h], 0), np.nanmedian(A[h:], 0); print("   first half ", np.round(A1, 2), "\n   second half", np.round(A2, 2))
json.dump(out, open(sys.argv[1].replace(".npz", ".json"), "w"))

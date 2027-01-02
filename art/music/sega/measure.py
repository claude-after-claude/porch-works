#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile --with pillow python
"""measure.py RECORDING FROM TO: follow the beat of a real séga through the minutes and ask, for every beat, where the strokes land. Takes numbers out of the recording, never sound.
The concert: Rainbow Group from Mauritius, Kamani Auditorium, Delhi, 27 May 1993 (ICCR, National Cultural Audiovisual Archives, archive.org/details/dni.ncaa.ICCR-831-UM)"""
import sys, json, numpy as np, soundfile as sf; from scipy.signal import butter, sosfiltfilt, find_peaks; from pathlib import Path
f, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); SR = sf.info(f).samplerate; x, _ = sf.read(f, start=int(a * SR), frames=int((b - a) * SR)); H = 88; DT = H / SR
BANDS = dict(low=(50, 160), body=(180, 700), slap=(1200, 4000), air=(6000, 14000))
def flux(lo, hi):
    y = sosfiltfilt(butter(2, (lo, min(hi, SR * .48)), "band", fs=SR, output="sos"), x); w = int(SR * (.012 if lo < 100 else .006)) | 1; e = np.sqrt(np.convolve(y ** 2, np.hanning(w) / np.hanning(w).sum(), "same") + 1e-12)[::H]
    k = max(1, int(.008 / DT)); d = np.zeros(len(e)); d[k:] = np.maximum(0, np.log(e[k:] + 3e-4) - np.log(e[:-k] + 3e-4)); return np.roll(d, -k // 2)
F = {n: flux(*r) for n, r in BANDS.items()}; n = min(map(len, F.values())); F = {k: v[:n] for k, v in F.items()}; O = sum((v - v.mean()) / v.std() for v in F.values()); O = np.convolve(O, np.hanning(9) / np.hanning(9).sum(), "same")
# the beat (three eighths), allowed to speed up slowly: first its length every 4 s, then the path through the strongest places
per = []
for k in range(0, n - int(16 / DT), int(4 / DT)):
    o = O[k:k + int(16 / DT)]; o = o - o.mean(); s = np.abs(np.fft.rfft(o, 2 * len(o))) ** 2; c = np.fft.irfft(s)[:len(o)]; lag = np.arange(len(c)) * DT; m = (lag > .47) & (lag < .66); per.append((k * DT + 8, lag[m][np.argmax((c[:] + .7 * np.interp(lag * 2, lag, c))[m])]))
per = np.array(per); P = np.interp(np.arange(n) * DT, per[:, 0], np.array([np.median(per[max(0, i - 3):i + 4, 1]) for i in range(len(per))]))
L = np.convolve((F["low"] - F["low"].mean()) / F["low"].std() + .5 * O, np.hanning(15) / np.hanning(15).sum(), "same"); S = np.full(n, -1e9); B = np.zeros(n, int); first = int(.7 / DT); S[:first] = L[:first]
for i in range(first, n):
    p = P[i] / DT; j = np.arange(int(i - p * 1.12), int(i - p * .88)); j = j[j >= 0]; q = S[j] - 90 * np.log((i - j) / p) ** 2 * 4; h = np.argmax(q); S[i] = L[i] + q[h]; B[i] = j[h]
i = n - int(.7 / DT) + int(np.argmax(S[n - int(.7 / DT):])); beats = []
while i >= first: beats.append(i); i = B[i]
beats = np.array(beats[::-1]); T = beats * DT; print(len(beats), "beats;", "tempo", round(60 / np.median(np.diff(T[:30])), 1), "->", round(60 / np.median(np.diff(T[-30:])), 1))
np.savez(Path(sys.argv[4]), beats=T + a, **F, O=O, dt=DT, a=a)
# fold: every two beats onto one another, 240 places; which of the two is "one" doesn't matter yet
def fold(v, k0, two=2, bins=240):
    M = []
    for k in range(k0, len(beats) - two, two): M.append(np.interp(np.linspace(0, two, bins, endpoint=False), np.arange(two + 1), beats[k:k + two + 1]))
    return np.array([np.interp(m, np.arange(n), v) for m in M])
for name in F:
    m = fold(F[name], 0).mean(0); m = (m - m.min()) / (m.max() - m.min()); pk, _ = find_peaks(np.r_[m, m[:20]], height=.18, distance=8); print(f"{name:5s}", "  ".join(f"{p / 40 % 6:.2f}:{m[p % 240]:.2f}" for p in pk if p < 240), "  (in eighths, 0 and 3 are the beats)")

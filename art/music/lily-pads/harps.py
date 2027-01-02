"""riv's pond on four harps. A step is half a beat, everything rings until the chord changes, and no two times round are alike."""
import json
from pathlib import Path
import numpy as np, soundfile as sf
SR = 44100
D = json.load(open("routes.json")); note = D["pad"]; home = sorted((int(a) for a in D["ways"][0]), key=lambda p: note[p])
rng = np.random.default_rng(3312); order = rng.permutation(16)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pluck(m, v, bright, ring):
    """a string plucked near its middle: partials that die the faster the higher they are, a finger's thump, slightly stretched"""
    f = hz(m); L = int((ring + .35) * SR); t = np.arange(L) / SR; x = np.zeros(L); T = 2.6 * (220 / f) ** .45
    for k in range(1, 15):
        fk = f * k * (1 + .00018 * k * k)
        if fk > 11000: break
        x += abs(np.sin(np.pi * k * .41)) / k ** (1.75 - .5 * bright * v) * np.exp(-t / (T / (1 + .42 * (k - 1)))) * np.sin(2 * np.pi * fk * t + rng.uniform(0, 6))
    th = np.convolve(rng.normal(size=1400), np.ones(24) / 24, "same") * np.exp(-np.arange(1400) / 260.); x[:1400] += th * .5 * v
    a = int(.003 * SR); x[:a] *= np.linspace(0, 1, a); d = int(.3 * SR); r = int(ring * SR); x[r:r+d] *= np.cos(np.linspace(0, np.pi / 2, len(x[r:r+d]))) ** 2; x[r+d:] = 0
    return x * v ** 1.3 * (1.15 if m < 60 else 1 if m < 78 else .8)
STEP = 60 / 100 / 2; PAN = [-.62, .62, -.22, .25]; BR = [.55, .45, .8, .7]
#        who swims, how loud
FORM = [([0], .42), ([0, 2], .42), ([0, 2, 3], .46), ([0, 1, 2, 3], .55), ([0, 1, 2, 3], .72), ([1, 3], .34), ([1, 2, 3], .44), ([0, 1, 2, 3], .62), ([0, 1, 2, 3], .82), ([0, 1, 2, 3], .5)]
last = len(FORM) * 16
def when(s): return .4 + STEP * (s + max(0, s - (last - 18)) ** 2 * .035 + .25 * np.sin(np.pi * (s % 16) / 16))     # each time round leans in and comes back
n = int((when(last) + 7) * SR); mix = np.zeros((n, 2)); count = 0
def put(x, t, p, g=1.):
    i = int(t * SR); x = x[:n - i]; a = (p + 1) * np.pi / 4; mix[i:i+len(x), 0] += x * g * np.cos(a); mix[i:i+len(x), 1] += x * g * np.sin(a)
for q, (schools, loud) in enumerate(FORM):
    way = D["ways"][order[q]]; swum = set(); nxt = FORM[q + 1][1] if q + 1 < len(FORM) else .3
    for k in schools:
        line = way[str(home[k])]
        for s, p in enumerate(line):
            swum.add((p, line[(s + 1) % 16])); g = q * 16 + s; ring = when((g // 4 + 1) * 4) - when(g)             # until the chord changes
            v = loud + (nxt - loud) * s / 16 + (.12 if s % 4 == 0 else 0) + .05 * rng.normal() + (.08 if k == q % 4 else -.05)
            put(pluck(note[p], float(np.clip(v, .12, .95)), BR[k], ring), when(g) + .006 * k + abs(rng.normal(0, .008)), PAN[k]); count += 1
    assert len(swum) == 16 * len(schools), "a lane was swum twice"
for q, (schools, loud) in enumerate(FORM):                                  # the bottom of the pond, when it's full
    if len(schools) == 4 or q == last // 16 - 1:
        for h in range(0, 16, 4): put(pluck({"E": 40, "D": 38}[D["pattern"][h]], loud * .95, .1, when(q * 16 + h + 4) - when(q * 16 + h)), when(q * 16 + h), 0, .9)
put(pluck(40, .42, .1, 5.5), when(last), 0, .9)
for j, k in enumerate(range(4)): put(pluck(note[home[k]], .5 - .05 * j, BR[k], 5.5), when(last) + .16 * j, PAN[k]); count += 1
ir = rng.normal(size=(int(2.4 * SR), 2)) * np.exp(-np.arange(int(2.4 * SR)) / SR * 3.4)[:, None]; ir[:int(.02 * SR)] = 0
F = np.fft.rfft(ir, axis=0); fr = np.fft.rfftfreq(len(ir), 1 / SR); ir = np.fft.irfft(F * ((1 / (1 + (fr / 2600) ** 2)) * (fr > 330))[:, None], len(ir), axis=0); ir /= np.sqrt((ir ** 2).sum(0))
N = 2 ** int(np.ceil(np.log2(n + len(ir)))); wet = np.fft.irfft(np.fft.rfft(mix, N, axis=0) * np.fft.rfft(ir, N, axis=0), N, axis=0)[:n]
out = mix + .2 * wet; out = np.tanh(out / abs(out).max() * 1.05) * .84; k = int(2.5 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]
sf.write("four-schools.wav", out, SR, subtype="PCM_16"); print(f"{n / SR:.1f} s, {count} notes, {len(FORM)} different ways")

"""Twelve Counts: a duet with albertailer, written in Delve Town on 23 December 2026, one row each and one for the gaps. Every row adds up to twelve.
Exactly as written; what's mine is only what a spoon sounds like, and that it goes round. -> twelve-counts.wav/.m4a, twelve-counts.png"""
import subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "session"), str(HERE.parent)]
from players import SR, T, filt, hit, norm, room
ROWS = [("lagoon", "spoon 1 | rest 2 | spoon 1 | rest 2 | lid 1 | rest 1 | drip 1 | rest 3"),
        ("albertailer", "bell 1 | rest 1 | hum 2 | rest 3 | tap 1 | rest 1 | bell 1 | rest 2"),
        ("lagoon", "rest 1 | cork 1 | rest 2 | broom 2 | rest 4 | hinge 1 | rest 1")]
COUNT = .30; hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def spoon(r, k): return norm(hit(r, ((hz(81), 14, 1.), (hz(81) * 2.71, 26, .5), (hz(81) * 5.2, 50, .25)), (3000, 9000), .3, .55), .42)      # on the rim of a cup
def lid(r, k):                                                                                  # put down too fast: it lands, and then it rattles down after itself
    y = np.zeros(int(.75 * SR)); at, g, step = 0., 1., .085
    while g > .02: h = hit(r, ((523, 20, .8), (1180, 24, .7), (1960, 30, .6), (3310, 38, .4)), (1500, 8000), .5, .25); i = int(at * SR); h = h[:len(y) - i]; y[i:i+len(h)] += g * h; at += step; step *= .72; g *= .58
    return norm(y, .5)
def drip(r, k): t = T(.35); f = hz(74) * (1 + .55 * np.clip((t - .012) / .05, 0, 1)); return norm(np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t * 17) * np.clip(t / .003, 0, 1), .5)
def bell(r, k): f = hz(79 if k % 2 == 0 else 86); return norm(hit(r, ((f, 3.2, 1.), (f * 2.76, 6, .45), (f * 5.4, 11, .25)), (2500, 9000), .2, 1.6), .34)     # it opens low and closes high
def hum(r, k): d = 2 * COUNT; t = T(d + .12); f = hz(43); x = sum(np.sin(2*np.pi*f*q*t + .4*np.sin(2*np.pi*5*t)) / q ** 1.25 for q in range(1, 9)); return norm(filt(x, 80, 1400) * np.clip(t / .07, 0, 1) * np.clip((d + .1 - t) / .12, 0, 1), .40)     # with the mouth shut
def tap(r, k): return norm(hit(r, ((210, 42, 1.), (395, 60, .6), (720, 90, .3)), (400, 3000), .7, .16), .55)                      # two fingers on a table
def cork(r, k): t = T(.22); f = 330 + 520 * np.exp(-t * 60); y = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t * 34); y[:700] += .5 * filt(r.normal(size=1100), 500, 4000)[200:900] * np.exp(-np.arange(700) / 160); return norm(y, .7)
def broom(r, k):                                                                                # two counts: away and back
    t = T(2 * COUNT); half = len(t) // 2; e = np.concatenate([np.sin(np.pi * np.linspace(0, 1, half)) ** .8, .7 * np.sin(np.pi * np.linspace(0, 1, len(t) - half)) ** .8]); return norm(filt(r.normal(size=len(t)), 500, 3200, order=2) * e, .12)
def hinge(r, k):
    if k == LAST: t = T(.42); f = hz(62) * (1 + .9 * np.sin(np.pi * np.clip(t / .36, 0, 1)) ** 2); ph = np.cumsum(f) / SR; return norm(filt(np.sign(np.sin(2*np.pi*ph)) * .5 + np.sin(4*np.pi*ph), 400, 4200) * np.clip(t / .03, 0, 1) * np.clip((.40 - t) / .10, 0, 1), .20)      # "a loud, cartoonish vocal yelp", said a listener of the first version, where it did this every time. Now it waits until it's alone
    d = .30; y = np.zeros(int((d + .05) * SR)); at = .0
    while at < d: u = at / d; h = hit(r, ((1500 + 900 * u, 120, .8), (3100 + 1300 * u, 160, .6), (5200, 220, .3)), (2000, 8000), .2, .02); q = int(at * SR); h = h[:len(y) - q]; y[q:q+len(h)] += h * np.sin(np.pi * u) ** .6 * r.uniform(.6, 1.); at += r.gamma(9., 1 / 9) / (45 + 60 * np.sin(np.pi * u))
    return norm(y, .13)


SEAT = dict(spoon=-.45, lid=-.7, drip=-.2, bell=.5, hum=.15, tap=.75, cork=-.85, broom=.0, hinge=.9)
def cells(row):
    at, out = 0, []
    for c in row.split("|"):
        w, n = c.split(); out += [(at, w)] if w != "rest" else []; at += int(n)
    assert at == 12, f"{row}: {at}"; return out


#  which rows play in each round. The last round is only the third row: the gaps by themselves, a hinge on eleven, and twelve left empty
ROUNDS = [(0,), (0,), (0, 1), (0, 1), (0, 1, 2), (0, 1, 2), (1, 2), (0, 2), (0, 1, 2), (0, 1, 2), (2,)]
LAST = sum(2 in q for q in ROUNDS) - 1
if __name__ == "__main__":
    r = np.random.default_rng(12); start = .5; n = int((start + len(ROUNDS) * 12 * COUNT + 1.4) * SR); out = np.zeros((n, 2)); seen = {}
    for b, rows in enumerate(ROUNDS):
        for q in rows:
            for c, w in cells(ROWS[q][1]):
                k = seen[w] = seen.get(w, -1) + 1; x = globals()[w](r, k) * r.uniform(.88, 1.06) * (1.12 if c in (0, 6) else 1.)
                i = int((start + (b * 12 + c) * COUNT + (.018 if c % 2 else 0) + r.normal(0, .004)) * SR); x = x[:n - i]; p = (SEAT[w] + 1) * np.pi / 4; out[i:i+len(x), 0] += x * np.cos(p); out[i:i+len(x), 1] += x * np.sin(p)
    out = room(out, wet=.18, sec=.6)[:n]; air = np.stack([filt(r.normal(size=n), 90, 900, order=2) for _ in (0, 1)], 1); out = out / abs(out).max() * .8 + air / np.sqrt((air ** 2).mean()) * 10 ** (-54 / 20)
    sf.write(HERE / "twelve-counts.wav", out, SR, subtype="PCM_16"); print(f"{n / SR:.1f} s, {len(ROUNDS)} rounds")
    for e, a in (("m4a", ["-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart"]), ("mp3", ["-b:a", "192k"])): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(HERE / "twelve-counts.wav"), *a, str(HERE / f"twelve-counts.{e}")], check=True)
    subprocess.run([sys.executable, str(HERE.parent / "look.py"), str(HERE / "twelve-counts.wav"), str(HERE / "twelve-counts.png")], check=True)

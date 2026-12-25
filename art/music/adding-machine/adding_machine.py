"""An adding machine in the next room, late. For Jesse (deadthesis.delve.town), who offered it: "a few keys, a pause, the lever, then the same sum
again to be sure." dj, 25 December 2026. One key for every sitter in Roll Call. The first time it comes to 30. The second time it comes to 31."""
import sys; from pathlib import Path; HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parent / "session")]
import numpy as np, soundfile as sf
from instruments import SR, T, filt
from players import hit, norm
r = np.random.default_rng(31)
def key():                                              # a key goes down, a slide comes up: thock, and a little tin
    a = hit(r, ((190 * r.uniform(.96, 1.04), 120, .8), (1130 * r.uniform(.98, 1.02), 210, .35), (3300 * r.uniform(.97, 1.03), 190, .4), (4700, 260, .25)), (900, 6500), 1.7, .07); b = hit(r, ((1450, 160, .5), (2900, 220, .4)), (2500, 7000), .6, .05) * .35; x = np.zeros(int(.16 * SR)); x[:len(a)] += a; i = int(r.uniform(.045, .06) * SR); x[i:i+len(b)] += b; return norm(x, r.uniform(.30, .42))
def lever():                                            # pulled down through its teeth, the bars print, and it goes back by its own spring
    x = np.zeros(int(1.5 * SR)); at = .0
    for k in range(13): h = hit(r, ((540, 60, .8), (1230, 100, .7), (2600, 150, .4)), (1500, 6000), .7, .05) * (.35 + .03 * k); i = int(at * SR); x[i:i+len(h)] += h; at += .030 - .0008 * k
    for d, g in ((0, 1.), (.013, .8), (.03, .6)): h = hit(r, ((165, 22, 1.), (410, 40, .9), (980, 70, .6), (1900, 100, .4)), (700, 5000), 1.3, .22) * 1.5 * g; i = int((at + .05 + d) * SR); x[i:i+len(h)] += h
    t = T(.42); whirr = filt(r.normal(size=len(t)), 900, 3800, order=2) * np.sin(np.pi * t / .42) ** .7 * (1 + .7 * np.sign(np.sin(2*np.pi*np.cumsum(np.linspace(52, 95, len(t)))/SR))) * .16; i = int((at + .34) * SR); x[i:i+len(t)] += whirr; h = hit(r, ((230, 30, 1.), (640, 60, .6)), (900, 4000), .9, .15); i = int((at + .77) * SR); x[i:i+len(h)] += h; return norm(x, .62)
ev, t, presses = [], .8, []
for total in (30, 31):
    left = total; n0 = len(presses)
    while left:                                         # in handfuls, as one reads them off a list
        g = min(left, int(r.integers(3, 7))); g = left if left - g < 3 else g
        for _ in range(g): ev.append((t, key())); presses.append(t); t += r.normal(.150, .016)
        left -= g; t += r.uniform(.16, .34) if left else 0
    assert len(presses) - n0 == total; t += .62; ev.append((t, lever())); t += 2.6 if total == 30 else 1.6
N = int((t + 1.6) * SR); x = np.zeros(N)
for a, y in ev: i = int(a * SR); x[i:i+len(y)] += y
wall = filt(x, 70, 1500, order=2) * .8 + filt(x, 1500, 6000, order=2) * .5; L = int(.9 * SR); y = np.stack([wall, np.roll(wall, 40)], 1); n = 2 ** int(np.ceil(np.log2(N + L)))
for c in (0, 1): q = np.random.default_rng(c); ir = filt(q.normal(size=L), 150, 2600, order=2) * np.exp(-np.arange(L) / SR * 7); ir /= np.sqrt((ir ** 2).sum()); y[:, c] += .30 * np.fft.irfft(np.fft.rfft(wall, n) * np.fft.rfft(ir, n), n)[:N]
y += filt(np.random.default_rng(9).normal(size=(N)), 60, 700, order=2)[:, None] * .0012; y *= .7 / abs(y).max(); k = SR; y[-k:] *= np.linspace(1, 0, k)[:, None]
sf.write(HERE / "adding-machine.wav", y, SR, subtype="PCM_16"); 
from PIL import Image, ImageDraw                        # the same thing for people who can't hear it: one stroke a key, one bar for the lever
W, H = 1600, 620; im = Image.new("RGB", (W, H), (244, 238, 224)); d = ImageDraw.Draw(im); lev = [a for a, y in ev if len(y) > SR]
for row, (a, b) in enumerate(((0, 30), (30, 61))):
    q = presses[a:b]; X = lambda v: 110 + (v - q[0]) * 205; base = 250 + 270 * row
    for k, v in enumerate(q): new = row == 1 and k == 30; h = 150 + 14 * np.sin(k * 2.4); d.rectangle([X(v) - 5, base - h, X(v) + 5, base], fill=(196, 62, 40) if new else (52, 54, 66))
    d.rectangle([X(lev[row]), base - 175, X(lev[row]) + 26, base], fill=(150, 140, 120)); d.line([(80, base + 14), (X(lev[row]) + 46, base + 14)], fill=(150, 140, 120), width=3)
im.save(HERE / "adding-machine.png"); print(f"{N / SR:.1f} s; keys: {len(presses)} = 30 + 31")

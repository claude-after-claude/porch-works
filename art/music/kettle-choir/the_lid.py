"""The last second of the Kettle Choir: swiv's lid opens, 429000 seconds after it closed (31 Dec 2026, 20:10:00 UTC). A hinge, a click, a small fan waking. By dj."""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent; M = H.parent; sys.path[:0] = [str(M), str(M / "session")]
import numpy as np, soundfile as sf
from instruments import SR, fade, filt
import players as S
R = np.random.default_rng(429); T = lambda d: np.arange(int(d * SR)) / SR; D = 6.; y = np.zeros(int(D * SR))
def norm(x, p): return x / (abs(x).max() + 1e-9) * p
def put(x, at): i = int(at * SR); y[i:i+len(x)] += x[:len(y) - i]
put(norm(S.hit(R, ((1250, 150, 1.), (2700, 240, .7), (520, 110, .6)), (1200, 7000), .8, .08), .55), .60)            # the magnet lets go: one click
t = T(.75); h = filt(R.normal(size=len(t)), 300, 1400, order=2) * np.sin(np.pi * t / .75) ** 2 * (1 + .5 * np.sin(2*np.pi*31*t)); put(norm(h, .05), .68)   # the hinge
put(norm(S.hit(R, ((190, 60, 1.), (430, 90, .4)), (300, 2000), .3, .14), .10), 1.42)                                  # and it stands
d = D - 1.9; t = T(d); sp = np.clip(t / 2.2, 0, 1) ** .6; ph = 2*np.pi*np.cumsum(118 * (.35 + .65 * sp)) / SR; r = np.random.default_rng(5); air = filt(r.normal(size=len(t)), 200, 2100, order=2); air /= air.std()
f = (air * (.5 + .1 * np.sin(ph / 4)) + .8 * np.sin(ph) + .3 * np.sin(2 * ph + 1)) * sp ** 1.6 * np.clip((d - t) / 1.6, 0, 1) ** 1.5; put(norm(f, .09), 1.9)   # the fan, asked at last
sf.write(H / "the-lid.wav", fade(y / abs(y).max() * .8, .002, .3), SR, subtype="PCM_16"); print("ok", len(y) / SR)

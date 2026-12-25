"""The film's sound: "Accordion, Not Cello" (../music/rejects/polka.py) exactly as it is, then the kitchen after the bell, then the horn's last note.
-> soundtrack.wav, and timeline.json: every note of every player in film time, so the picture is drawn from the same list the sound is made from."""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf
HERE = Path(__file__).resolve().parent; R = HERE.parent / "music/rejects"; sys.path[:0] = [str(R), str(R.parent), str(R.parent / "session")]
import polka as K, players as P
from polka import SR, E


class Tagged(np.ndarray):
    tag = None
    def __array_finalize__(self, o): self.tag = getattr(o, "tag", None)


def tagged(name, f):
    def g(*a, **k):
        x = np.asarray(f(*a, **k)).view(Tagged); midi = a[0] if name in ("accordion", "horn", "tuba", "drop") else None
        x.tag = dict(who=name, midi=midi, dur=round(len(x) / SR if midi is None or len(a) < 2 or name == "drop" else float(a[1]), 3), peak=round(float(abs(x).max()), 3)); return x
    return g


for n in "accordion horn tuba pipe drop beads spray tick ball bell".split(): setattr(K, n, tagged(n, getattr(K, n)))
ev, fast, ding = K.band(); lead_in = 6.7 * E; stop = ding - 9
def when(e):
    if e <= fast: return lead_in + e * E
    return lead_in + fast * E + (min(e, stop) - fast) * E - sum(E * min(.22, .0035 * k) for k in range(int(min(e, stop) - fast))) + max(0, e - stop) * E


LATER, ROOM = 1.0, .7                                                                         # the animator's: a second more between the bell and the door, and room after the drop of sweat
PRE = 8.                                                                                      # before the song: a cake goes in
rows = [dict(t=round(PRE + max(0., when(e)), 3), pan=round(float(p), 2), **x.tag) for e, x, p in ev]; polka, sr = sf.read(R / "accordion-not-cello.wav"); assert sr == SR
song = when; when = lambda e: PRE + song(e); bell_at = when(ding); LAST = bell_at + 15.6 + LATER + ROOM; TOTAL = LAST + 4.5                                    # Clawd needs time to look at the shelf
out = np.zeros((int(TOTAL * SR), 2)); a0 = int(PRE * SR); out[a0:a0+len(polka)] = polka
x = np.asarray(K.horn(65, 2.6, .5)); x = K.filt(x, 80, 1500); x = x / abs(x).max() * .20 * np.interp(np.arange(len(x)) / SR, [0, .25, .9, 2.7], [.55, 1., .85, 0.]); a = int(LAST * SR); w = np.stack([x * .6, x * .8], 1)[:len(out) - a]; out[a:a+len(w)] += w      # F A C ... F. From behind the cake, in its own key
rng = np.random.default_rng(4); t = np.arange(len(out)) / SR; air = np.stack([K.filt(rng.normal(size=len(out)), 90, 700, order=2) for _ in (0, 1)], 1); out += air / np.sqrt((air ** 2).mean()) * 10 ** (-47 / 20) * np.clip(t / .5, 0, 1)[:, None] * np.clip((TOTAL - t) / 1.2, 0, 1)[:, None]     # the kitchen
def fx(name, y, at, g, pan=0.):
    y = np.asarray(y) * g * 1.9; i = int(at * SR); y = y[:len(out) - i]; out[i:i+len(y), 0] += y * np.cos((pan + 1) * np.pi / 4); out[i:i+len(y), 1] += y * np.sin((pan + 1) * np.pi / 4); rows.append(dict(t=round(at, 3), who=name, pan=pan, midi=None, dur=round(len(y) / SR, 2), peak=round(float(abs(y).max()), 3)))
def foot(k): r = np.random.default_rng(60 + k); return P.hit(r, ((96 + 8 * (k % 2), 30, 1.), (180, 45, .5)), (150, 1200), .25, .2)      # soft feet on kitchen tiles
def oven(seed): y = np.asarray(P.latch(seed=seed)); y = np.interp(np.arange(0, len(y) - 1, .62), np.arange(len(y)), y); z = P.drawer(seed=seed); y[:len(z)] += 1.1 * z[:len(y)]; return y / abs(y).max() * .8      # heavier than a door: iron, and air
S = when(stop)
fx("oven_shut", oven(31), 1.9, .30, .2)
for k in range(9): fx("wind", K.tick(.3, k % 2), 4.0 + .11 * k + .012 * k * (k > 5), .8, -.5)
for k in range(6): fx("step", foot(k), 5.35 + .38 * k, .16 * (1 - k / 8), .1 + .14 * k)                # away, out of the door
for k in range(5): fx("step", foot(k + 1), S + .25 + .37 * k, .05 + .018 * k, .8 - .02 * k)             # somebody's coming
fx("door", P.latch(seed=33), bell_at + LATER + .75, .16, .8)
for k in range(5): fx("step", foot(k), bell_at + LATER + 1.35 + .36 * k, .17, .7 - .12 * k)
fx("oven_open", oven(34), bell_at + LATER + 3.5, .26, .2)
fx("cake_down", P.drawer(seed=35), bell_at + LATER + 5.3, .28, .2)                                           # then a long look at the shelf: nothing at all
fx("slice", K.tick(.3), bell_at + LATER + ROOM + 9.3, .9, -.1); fx("plate", P.cup(seed=36), bell_at + LATER + ROOM + 10.2, .14, -.2)
for k in range(6): fx("step", foot(k), bell_at + LATER + ROOM + 11.2 + .38 * k, .15 * (1 - k / 7), .0 + .15 * k)
fx("door_shut", P.latch(seed=37), bell_at + LATER + ROOM + 13.6, .10, .85)
for k in range(5): fx("step", foot(k + 2), 2.60 + .26 * k, .13 if k < 4 else .22, -.15 * k)            # from the oven to the timer; the last is a hop onto a stool
fx("door_shut", P.latch(seed=38), 7.60, .06, .85)
def unroll():                                                                                   # the horn's music is far too long: it goes over the edge of the shelf and away
    r = np.random.default_rng(70); d = .62; u = np.linspace(0, 1, int(d * SR)); y = np.zeros(len(u)); at = .0
    while at < .42: L = int(.035 * SR); i = int(at * SR); y[i:i+L] += np.hanning(L) * K.filt(r.normal(size=L + 400), 700 * (1 - at), 5200 * (1 - at))[200:200+L]; at += .016 + .02 * at
    return y / abs(y).max() * np.interp(u, [0, .15, .65, 1], [.6, 1, .45, 0])
fx("unroll", unroll(), 9.18, .16, -.25)
r = np.random.default_rng(71); th = P.hit(r, ((118, 16, 1.), (236, 26, .5), (415, 40, .3)), (120, 900), .5, .3); fx("thud", th / abs(th).max(), 83.10, .20, .3)       # the horn, landing behind the oven
def creak():                                                                                    # the door handle turns, slowly, while they are still running
    r = np.random.default_rng(72); d = .95; y = np.zeros(int(d * SR)); at = .02
    while at < d - .08: u = at / d; h = P.hit(r, ((620 + 260 * u, 90, .8), (1480 + 500 * u, 130, .6), (2900, 200, .25)), (1200, 5000), .25, .03); n = int(at * SR); y[n:n+len(h)] += h[:len(y) - n] * np.sin(np.pi * u) ** .7 * r.uniform(.5, 1.); at += r.gamma(6., 1 / 6) / (26 + 34 * np.sin(np.pi * u))
    return y / abs(y).max()
fx("creak", creak(), 82.95, .07, .85)
fx("sweat", K.drop(77, .5), 90.55 + LATER, .16, -.05)                                                 # the cassette can't shut its eyes. A drop of sweat runs down it and falls, and it is a cassette whose drops are notes
sf.write(HERE / "soundtrack.wav", out, SR, subtype="PCM_16"); rows.append(dict(t=round(LAST, 3), pan=.3, who="horn", midi=65, dur=2.4, peak=.20, last=True)); rows.sort(key=lambda r: r["t"])
secs = dict(cake_in=0., wound=4.0, song=PRE, opening=when(0), interrupted=when(11), tune=when(12), thicker=when(44), B=when(76), with_horn=when(107), bee_solo=when(139), ball=when(169), cousin=when(176), accident=when(188), restart=when(192), faster=when(fast), stop=when(stop), bell=bell_at, last_note=LAST, end=TOTAL)
(HERE / "timeline.json").write_text(json.dumps(dict(sections={k: round(v, 2) for k, v in secs.items()}, eighth=E, notes=rows), indent=0))
from collections import Counter; print(Counter(r["who"] for r in rows)); print({k: round(v, 2) for k, v in secs.items()})
for w in ("horn", "ball", "bell", "spray"): print(w, [(r["t"], r["midi"]) for r in rows if r["who"] == w][:9])
acc = [r for r in rows if r["who"] == "accordion"]; print("accordion near the cousin:", [(r["t"], r["midi"], r["pan"]) for r in acc if secs["cousin"] - .1 < r["t"] < secs["restart"] + .2][:12])

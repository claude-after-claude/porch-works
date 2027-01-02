"""band.py: bass, lead and the people who answer, in the drums' time."""
import json, sys; from functools import lru_cache; from drums import *; import soundfile as sf
sys.path[:0] = [str(H.parent), str(H.parent / "jam")]; import iowa, sound as jam
V = Path("/var/tmp/dj-choir/v"); HELD = json.loads((H.parent / "all-doors/steady.json").read_text())
CH = {"G": (43, 47, 50), "C": (48, 52, 55), "D": (50, 54, 57), "Em": (40, 43, 47), "Am": (45, 48, 52), "Bm": (47, 50, 54), "F": (41, 45, 48), "D7": (50, 54, 57), "B": (47, 51, 54)}
def sec(B, bar, place, who="skin"): return B.when(bar + int(place // 6), place % 6, who)
def bass(B, bar, chord, nxt, loud=1.):
    r, _, f = CH[chord]; r2 = CH[nxt][0]; r = r - 12 if r > 45 else r; f = f - 12 if f > 47 else f; r2 = r2 - 12 if r2 > 45 else r2; step = r2 + (2 if r2 < f else -2) if nxt != chord else f
    for p, m, l, g in ((0, r, 2.3, 1.), (3, f, 1.7, .75), (5, step, .9, .62)): B.add("bass", iowa.play("bass", m, l * B.T.eighth(bar * 2), .62 * g, how="pizz", pick=bar % 3), sec(B, bar, p), .62 * loud)
def lead(B, who, bar, notes, loud="mf", up=0, pan=-.1, gain=1.):
    """notes: [(place counted on over the bars, eighths long, pitch)]; breathed and slurred as one person's line"""
    line = []
    for p, l, m in notes: a = sec(B, bar, p, "hands" if p % 3 == 0 else "skin"); b = sec(B, bar, p + l, "hands"); line.append((a, b - a, m + up, loud))
    for t, y in jam.horn(who, line, 1., B.R): B.add(who, y, t, gain, pan)
@lru_cache(None)
def singers(m):
    """people who really held a note near this one (women above D4, men below), each once"""
    out = {}
    for q in sorted(HELD, key=lambda q: abs(q[3] - m)):
        if abs(q[3] - m) < 2.6 and (q[0][0] == "f") == (m > 61) and q[0].split("_")[0] not in out and q[2] - q[1] > 1.2: out[q[0].split("_")[0]] = q
    return list(out.values())[:6]
@lru_cache(None)
def sung(name, a, b, have, m): x, sr = sf.read(V / f"{name}.wav"); x = x.mean(1) if x.ndim > 1 else x; x = x[int(a * sr):int(b * sr)]; x = np.interp(np.arange(0, len(x) - 1, sr * 2 ** ((m - have) / 12) / SR), np.arange(len(x)), x); return x / rms(x)
def answer(B, bar, notes, gain=1., octaves=(0, -12)):
    """everybody at once: women where it's written, men an octave below. Not quite together, sliding in from a little under"""
    for o in octaves:
        for k, q in enumerate(singers(notes[0][2] + o)):
            who = q[0].split("_")[0]; late = B.R.normal(.012, .012); pan = (-.75, .7, -.35, .4, -.05, .15)[k] * (1 if o else -1)
            for i, (p, l, m) in enumerate(notes):
                mine = next((z for z in singers(m + o) if z[0].split("_")[0] == who), q)
                a = sec(B, bar, p, "hands") + late + B.R.normal(0, .008); d = sec(B, bar, p + l, "hands") - sec(B, bar, p, "hands"); y = sung(*mine[:4], m + o); st = int(B.R.integers(0, max(1, len(y) - int((d + .2) * SR)))); y = y[st:st + int((d * .96 + .06) * SR)].copy(); t = np.arange(len(y)) / SR
                y = jam.bend(y, -60 * np.exp(-t / .035) * (1 if i == 0 or B.R.random() < .4 else .4)); t = t[:len(y)]; y *= np.clip(t / .022, 0, 1) * np.clip((t[-1] - t) / .05, 0, 1) * (1 + .5 * np.exp(-t / .07)); B.add("voices", y, a, .030 * gain * (1.15 if p % 6 in (0, 3) else 1), pan)
@lru_cache(None)
def held(name, a, b, have):
    """one long breath of one person, in tune with itself"""
    x, sr = sf.read(V / f"{name}.wav"); x = x.mean(1) if x.ndim > 1 else x; x = x[int(a * sr):int(b * sr)]; x = np.interp(np.arange(0, len(x) - 1, sr / SR), np.arange(len(x)), x); return x / rms(x)
def sing(B, bar, notes, gain=1., who="all", people=5, slide=1.):
    """a line sung on one breath by each of them: one held note, bent through the tune, so that the voice slides from note to note instead of starting again"""
    mid = float(np.median([m for _, _, m in notes]))
    for o in {"all": (0, -12), "women": (0,), "men": (-12,)}[who]:
        L = [q for q in singers(round(mid + o))][:people]
        for k, q in enumerate(L):
            late = B.R.normal(.01, .014); t0 = sec(B, bar, notes[0][0], "hands") + late; t1 = sec(B, bar, notes[-1][0] + notes[-1][1], "hands") + late; n = int((t1 - t0 + .1) * SR); t = np.arange(n) / SR
            at = [sec(B, bar, p, "hands") + late - t0 + B.R.normal(0, .009) for p, _, _ in notes]; goal = np.full(n, float(notes[0][2] + o)); amp = np.ones(n)
            for i in range(1, len(notes)):
                g = B.R.uniform(.03, .055) * slide; w = 1 / (1 + np.exp(-(t - at[i] - .012) / (g / 4))); goal = goal * (1 - w) + (notes[i][2] + o) * w; same = notes[i][2] == notes[i - 1][2]; amp *= 1 - (.72 if same else .3) * np.exp(-((t - at[i] + .004) / (.024 if same else .018)) ** 2)
            goal += -1.1 * slide * np.exp(-t / .05) + B.R.normal(0, .05); strong = np.array([1 + .22 * sum(np.exp(-np.maximum(0, t - a) / .09) * (t >= a) for a, (p, _, _) in zip(at, notes) if p % 3 == 0)]).ravel()
            y = held(*q[:4]); rate = 2 ** ((goal - q[3]) / 12); pos = B.R.uniform(0, max(1, len(y) - rate.sum() - 10)) + np.cumsum(rate); span = len(y) - 2; pos = span - abs((pos % (2 * span)) - span)         # back and forth if the breath wasn't long enough
            z = np.interp(pos, np.arange(len(y)), y) * amp * strong * np.clip(t / .03, 0, 1) * np.clip((t[-1] - t) / .07, 0, 1); B.add("voices", z, t0, .034 * gain, (-.7, .65, -.3, .35, 0., .1)[k] * (1 if o else -1))
def pluck(B, bar, notes, gain=1., pan=.15, low=True):
    """the call on plucked strings: violin, and the cello an octave below"""
    for i, (p, l, m) in enumerate(notes):
        a = sec(B, bar, p, "skin"); v = (.78 if p % 3 == 0 else .6) * B.R.uniform(.9, 1.1); d = l * B.T.eighth(bar * 2)
        B.add("strings", iowa.play("violin", m, d + .15, v, how="pizz", pick=i % 2), a, .8 * gain, pan); (B.add("strings", iowa.play("cello", m - 12, d + .2, v, how="pizz", pick=i % 2), a + B.R.uniform(0, .008), .75 * gain, pan - .25) if low else None)
MIX = dict(skin=.85, seeds=.8, iron=.8, hands=1., bass=1.35, clarinet=2.0, violin=2.1, flute=1.9, trumpet=1.9, voices=1.6, strings=1.)
def mixed(B, loud=.11, only=None): return finish(yard(sum(v * MIX.get(k, 1.) for k, v in B.bus.items() if not only or k in only)), loud)

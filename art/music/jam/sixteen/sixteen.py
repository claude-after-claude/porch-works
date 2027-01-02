"""sixteen.py: sixteen bands who have never met, all starting in the same second. Three sets, then how it was. -> sixteen.wav, times.json"""
import json, sys; from functools import lru_cache; from pathlib import Path; import numpy as np, soundfile as sf
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent), str(H.parent.parent)]
import sound; from instruments import SR, filt, fade
BPM = 112; BEAT = 60 / BPM; W = json.loads((H / "words.json").read_text()); BANDS = list(W); T = {b: json.loads((H.parent / "takes" / f"{b}.json").read_text()) for b in BANDS}; r = np.random.default_rng(16)
# sixteen rooms: where each stands (left to right) and how far off; the nearest four are in front
pan = np.linspace(-.92, .92, len(BANDS)); r.shuffle(pan); far = np.tile([0., .35, .7, 1.], len(BANDS))[:len(BANDS)]; PAN = dict(zip(BANDS, pan)); FAR = dict(zip(BANDS, far)); out = np.zeros((int(140 * SR), 2)); times = {}
def put(y, at, side=0., gain=1.):
    a = int(at * SR); y = y[:len(out) - a]
    if y.ndim == 1: y = np.stack([y * np.sqrt((1 - side) / 2), y * np.sqrt((1 + side) / 2)], 1)
    out[a:a + len(y)] += y * gain
def voice(name, lo=None, hi=None):
    x, sr = sf.read(H / "say" / f"{name}.wav"); x = np.interp(np.arange(0, len(x) - 1, sr / SR), np.arange(len(x)), x); x = filt(x, lo, hi) if lo or hi else x; b = filt(x, 250, 5000); return x / np.sqrt((b[abs(b) > .02 * abs(b).max()] ** 2).mean()) * .1
def band(b, which, a, z, i):
    """rounds a to z of one band, in its own room: mono, duller and wetter the farther off"""
    R = T[b][which][a:z]; x = sound.render(R, BPM, only=("trumpet", "clarinet", "trombone", "piano", "bass"), raw=True, seed=100 + i * 7) + (.8 if FAR[b] == 0 else .15) * sound.render(R, BPM, only=("drums",), raw=True, seed=100 + i * 7); x = x if FAR[b] == 0 else np.stack([filt(x[:, c], 110, None) for c in (0, 1)], 1); m = x.mean(1); n = int(((z - a) * 8 * BEAT + .5) * SR); m = m[:n + int(1.4 * SR)].copy(); m[n:] *= np.linspace(1, 0, len(m) - n) ** 2; f = FAR[b]
    m = filt(m, 45, 11000 - 7500 * f); w = x[:len(m)] * .35 * np.minimum(1, np.linspace(0, 1, len(m))[:, None] * 0 + 1); s = PAN[b]; y = np.stack([m * np.sqrt((1 - s) / 2), m * np.sqrt((1 + s) / 2)], 1) * (1 - .5 * f) + w * (.2 + .25 * f); return y, n
def rms(y): return np.sqrt((y ** 2).mean())
def sticks(at): [put(sound.drum("hat", "f") * .55, at + k * BEAT, .1) for k in range(4)]; return at + 4 * BEAT
def words(kind, at, rounds):
    "each band's own words, once, spread over the first bars"
    order = [b for b in BANDS if kind in W[b]]; r.shuffle(order); span = rounds * 8 * BEAT - 1.6
    for k, b in enumerate(order): put(voice(f"{b}-{kind}", 150, 9000 - 4500 * FAR[b]), at + .2 + span * (k + r.uniform(-.3, .3)) / len(order), PAN[b], (1.25 if kind == "first" else 1.5) * (1 - .45 * FAR[b]))
def play(which, at, a, z, gain):
    have = [b for b in BANDS if T[b].get(which)]; mix = None
    for i, b in enumerate(have):
        y, n = band(b, which, a, z, i); y = y * min(3., .05 / rms(y) * (1. if which != "first" else .8)); mix = y if mix is None else mix + y
    mix = mix / np.sqrt(len(have)) * gain; put(mix, at); print(f"{which}: {len(have)} bands at {at:.1f} s, rms {rms(mix):.3f} peak {abs(mix).max():.2f}"); return at + n / SR - .5
def door(b, which, who, at, beats, side, gain, say=None, late=0., vg=1.5):
    "one room, the microphone beside who plays it; the door opens at once and shuts at once, whatever anybody is saying"
    x = sound.render(T[b][which][:1], BPM, only=who, raw=True, seed=100 + BANDS.index(b) * 7); n = int((beats * BEAT - .07) * SR); a = int(.08 * SR); x = x[a:a + n].copy(); x *= min(4., .062 / rms(x)) * gain
    if say: v = voice(say, 120); k = int(late * BEAT * SR); v = v[:n - k]; x[k:k + len(v)] += v[:, None] * vg
    e = int(.006 * SR); x[:e] *= np.linspace(0, 1, e)[:, None]; x[-e:] *= np.linspace(1, 0, e)[:, None]; l, rr = np.sqrt((1 - side) / 2) * 1.414, np.sqrt((1 + side) / 2) * 1.414; put(x * [l, rr], at); return at + beats * BEAT
LOW = ("trombone", "bass", "drums")
t = .4; times["ann1"] = t; x = voice("ann-a1"); put(x, t, 0, 1.5); t += len(x) / SR + .35; t = sticks(t); times["first doors"] = t
for k, b in enumerate(["band02", "band08", "late02", "band04"]): t = door(b, "first", LOW, t, 4, [-.5, .5, -.3, .3][k], .9, f"{b}-door1", .6, 1.35)
times["first"] = t; words("first", t, 2); t = play("first", t, 0, 2, 1.)
t += .9; times["ann2"] = t; x = voice("ann-a2"); put(x, t, 0, 1.5); t += len(x) / SR + .3; t = sticks(t); times["heard doors"] = t
for k, b in enumerate(["band08", "band05", "band09", "band11", "late03", "band10", "late02", "band04", "band12", "band03"]):
    n = 4 if k < 4 else 2 if k < 8 else 1; v = W[b]["door2"][1] / BEAT; t = door(b, "heard", LOW, t, n, (-1) ** k * .5, 1.15, f"{b}-door2", max(.1, n - .07 / BEAT - v * (1.02 if k == 0 else .5 if "ut me" in W[b]["door2"][0] else .64)), 1.7)   # the first may finish; after that it shuts in the middle of the word
times["heard"] = t; words("heard", t, 2); t = play("heard", t, 0, 2, 1.3)
t += 1.1; times["ann3"] = t; x = voice("ann-a3"); put(x, t, 0, 1.5); t += len(x) / SR + .5; t = sticks(t); times["third doors"] = t
for k, b in enumerate(["band05", "band02", "band07", "late03"]): t = door(b, "third", None, t, 4, [-.4, .4, -.2, .2][k], 1.25)
times["third"] = t; t = play("third", t, 0, 2, 1.1)
t += 1.3; times["ann4"] = t; x = voice("ann-a4"); put(x, t, 0, 1.5); t += len(x) / SR + .9; times["after"] = t
have = [b for b in BANDS if "after" in W[b]]; from collections import Counter; same = Counter(W[b]["after"][1] for b in have).most_common(1)[0]; last = [b for b in have if W[b]["after"][1] == same[0]][:3]; print("word for word the same:", same); rest = [b for b in have if b not in last]; gap = 2.6
for k, b in enumerate(rest):                                                 # one by one, then over each other, then everybody
    x = voice(f"{b}-short"); put(x, t, PAN[b] * .8, 1.45); print(f"  {t:.1f} {b}: {W[b]['short'][1]}"); t += max(.24, min(len(x) / SR + .25, gap)); gap *= .76
t += 2.0; times["word for word"] = t
for k, b in enumerate(last): x = voice(f"{b}-after"); put(x, t, [-.35, .35, 0][k], 1.45); print(f"  {t:.1f} {b}: {W[b]['after'][1]}"); t += len(x) / SR + [.55, .35, 1.3][k]
x = voice("ann-a5"); times["still"] = t; put(x, t, 0, 1.5); t += len(x) / SR + .9; out = out[:int(t * SR)]
p = np.percentile(abs(out), 99.95); out = np.tanh(out / p * .85) * .88; out[-int(.3 * SR):] *= np.linspace(1, 0, int(.3 * SR))[:, None]; sf.write(H / "sixteen.wav", out, SR); times["end"] = t; (H / "times.json").write_text(json.dumps({k: round(v, 2) for k, v in times.items()})); print({k: round(v, 1) for k, v in times.items()})

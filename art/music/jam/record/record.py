#!/usr/bin/env -S uv run -q --no-project --with numpy --with soundfile python
"""record.py: "We Interrupt by Appointment". Band 12's three sets and its own sentences, cut together. Writes appointment.wav/.m4a/.mp3 and what-happens.json."""
import json, subprocess, sys; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent), str(H.parent.parent), str(H.parent.parent / "session")]
import numpy as np, soundfile as sf
import sound; from instruments import SR, fade, filt; from players import latch, chair
T = json.loads((H.parent / "takes/band12.json").read_text()); BEAT = 60 / T["bpm"]; ROUND = 8 * BEAT
from voices import L
SIDE = sound.SIDE | dict(bar=.0); rms = lambda x: np.sqrt((x ** 2).mean() + 1e-12); events = []
out = np.zeros((int(260 * SR), 2)); talk = np.zeros_like(out); lines = []
def put(y, at, to=out, gain=1.):
    a = int(at * SR); y = y if y.ndim == 2 else np.stack([y, y], 1); to[a:a + len(y)] += y[:len(to) - a] * gain
ear = lambda x: filt(filt(x, 250, None), None, 5000)                                         # what of a voice gets through: a deep one is weaker than its numbers
def say(k, at, level=.085, far=0., cut=None):
    """the line k at second `at`, equally loud to an ear whoever speaks; far 0..1: across the room; cut: seconds after which it's cut off. -> when it ends"""
    x, sr = sf.read(H / "say" / f"{k}.wav"); loud = np.where(abs(x) > .02 * abs(x).max())[0]; soft = np.where(abs(x[:loud[0]]) > .004 * abs(x).max())[0]; first = max(loud[0] - int(.14 * sr), soft[0] if len(soft) else 0); lead = loud[0] - max(0, first - int(.02 * sr)); x = x[loud[0] - lead:loud[-1] + int(.06 * sr)]; at -= lead / sr - .02   # an L or an M starts long before it's loud
    x = np.interp(np.arange(0, len(x) - 1, sr / SR), np.arange(len(x)), x); e = ear(x); big = abs(e) > .15 * abs(e).max(); x = filt(x, 90, 9000 - 5500 * far) * level / rms(e[big]); who, src, words, _ = L[k]
    if cut: x = x[:int(cut * SR)]; x[-int(.004 * SR):] *= np.linspace(1, 0, int(.004 * SR))
    s = SIDE[who] * .8; y = np.stack([x * np.sqrt((1 - s) / 2), x * np.sqrt((1 + s) / 2)], 1) * 1.414
    r = np.random.default_rng(5); n = int((.25 + .5 * far) * SR); w = np.zeros((len(x) + n, 2)); w[:len(x)] = y * (1 - .45 * far)
    for c in (0, 1): h = filt(r.normal(size=n), 250, 4500) * np.exp(-np.arange(n) / n * 6); h /= np.sqrt((h ** 2).sum()); w[:, c] += (.12 + .4 * far) * np.fft.irfft(np.fft.rfft(x, 2 ** 20) * np.fft.rfft(h, 2 ** 20), 2 ** 20)[:len(w)]
    lines.append((w, at, len(events))); events.append(dict(at=round(at, 2), end=round(at + len(x) / SR, 2), who=who, says=words, **({"cut": True} if cut else {}))); return at + len(x) / SR

def band(which, rounds, at, top=.5):
    y = sound.render([T[which][i - 1] for i in rounds], T["bpm"], raw=True); y = y / np.percentile(abs(y), 99.9) * top; y = np.tanh(y * 1.15) / 1.15
    put(y, at); events.append(dict(at=round(at, 2), end=round(at + len(rounds) * ROUND, 2), who="band", plays=f"{which}, rounds " + " ".join(map(str, rounds)))); return at + len(rounds) * ROUND
# 1. the first set: how it starts, the top of the clarinet's chorus, the riff, the end
t0 = 1.35; join = band("first", [1, 2], t0, .42)
for k, b in zip(("a1-trumpet", "a1-clarinet", "a1-piano", "a1-trombone", "a1-bass", "a1-drums"), (-1.75, .7, 2.1, 3.5, 4.9, 6.2)): say(k, t0 + b * BEAT, .075)
end1 = band("first", [10, 11, 16], join, .42); last = end1 - ROUND + 4 * BEAT + .9
for k, d in zip(("a16-trumpet", "a16-piano", "a16-clarinet", "a16-bass"), (0, .75, 1.5, 2.1)): say(k, last + d, .05)
# 2. packing up: a small polite clap, and people going
x, sr = sf.read(H.parent.parent / "horn-concerto/hall/leaving.flac", always_2d=True); x = x[int(8.2 * sr):int(28.3 * sr)]; i = np.arange(0, len(x) - 1, sr / SR); x = np.stack([np.interp(i, np.arange(len(x)), x[:, c % x.shape[1]]) for c in (0, 1)], 1)
t1 = last + 2.4; clap, feet = x[:int(8 * SR)], x[int(7.2 * SR):]; feet = feet * np.interp(np.arange(len(feet)) / SR, [0, 1.5, 3], [.5, .9, 1.5])[:, None]    # the clapping is a hall's: further off. The going is the room
def wipe(y, a, b): y = y.copy(); y[:int(a * SR)] *= np.linspace(0, 1, int(a * SR))[:, None]; y[-int(b * SR):] *= np.linspace(1, 0, int(b * SR))[:, None]; return y
put(wipe(clap, .5, 1.5), t1, gain=.36); put(wipe(feet, 1.5, 2.5), t1 + 6.5, gain=.55); put(wipe(feet[int(3 * SR):], 2.5, 5.), t1 + 6.5 + len(feet) / SR - 2.5, gain=.55); events.append(dict(at=round(t1, 2), who="room", plays="a few people clap, and go"))
norm = lambda y: fade(y / abs(y).max(), .001, .03)
t = say("p-trumpet", t1 + 4.4, .075) + .5; a = t; t = say("p-clarinet", t, .075) + .25                        # one; two; and then the other three, who haven't heard each other either
say("p-drums", t, .058); say("p-bass", t + .95, .058); t = say("p-trombone", t + 1.9, .085) + 1.0
for d, y, sd in ((2.9, latch(6), .5), (a - t1 + 1.9, chair(18), -.4), (t - t1 - .6, latch(9), -.3), (t - t1 + 3.1, sound.drum("hat", "p"), 0.)): put(np.stack([norm(y) * np.sqrt((1 - sd) / 2), norm(y) * np.sqrt((1 + sd) / 2)], 1), t1 + d, gain=.10)
t = say("p-piano", t, .07) + 1.5
t = say("bar-1", t, .08, far=.5) + 1.1; t = say("bar-2", t, .08, far=.5) + 1.6
# 3. the second set
t2 = t; R2 = [1, 2, 3, 4, 5, 7, 9, 10, 12, 13, 15, 16]; end2 = band("heard", R2, t2, .55); at = lambda rnd, beat, t0, R: t0 + R.index(rnd) * ROUND + beat * BEAT
for k, b in zip(("b1-trumpet", "b1-clarinet", "b1-trombone", "b1-piano", "b1-bass", "b1-drums"), (.6, 1.7, 2.9, 4.1, 5.4, 6.5)): say(k, at(1, b, t2, R2), .15)
say("b2-piano", at(2, 2., t2, R2), .12); say("b3-clarinet", at(3, .2, t2, R2), .13); say("b3-trombone", at(3, 3.3, t2, R2), .13); say("b3-piano", at(4, .4, t2, R2), .11)
e = say("b5-trumpet", at(5, .3, t2, R2), .115); say("b5-clarinet", e + .15, .11); say("b7-clarinet", at(7, 3.4, t2, R2), .15); say("b9-trumpet", at(9, .6, t2, R2), .06); say("b9-bass", at(10, .3, t2, R2), .05); say("b13-bass", at(13, .6, t2, R2), .13); say("b15-bass", at(15, 5., t2, R2), .05)
# 4. the bass, alone. And then somebody who hadn't asked
t = end2 + 1.3; x, sr = sf.read(H / "say/end-bass.wav"); cut = float(sys.argv[1]) if len(sys.argv) > 1 else None
t = say("end-bass", t, .075, cut=cut)
if cut:
    y = sound.render([T["heard"][0]], T["bpm"], raw=True); y = y / np.percentile(abs(y), 99.9) * .8; n = int((BEAT * .98 + .08) * SR); y = np.tanh(y[int(.07 * SR):] * 1.2) / 1.2; y = y[:n]; y[-int(.02 * SR):] *= np.linspace(1, 0, int(.02 * SR))[:, None]
    tail = np.zeros((int(3 * SR), 2)); tail[:n] = y; r = np.random.default_rng(8)
    for c in (0, 1): h = filt(r.normal(size=int(1.8 * SR)), 160, 4200) * np.exp(-np.arange(int(1.8 * SR)) / SR * 3.6); h /= np.sqrt((h ** 2).sum()); tail[:, c] += .3 * np.fft.irfft(np.fft.rfft(y.mean(1), 2 ** 19) * np.fft.rfft(h, 2 ** 19), 2 ** 19)[:len(tail)]
    put(tail, t - .005); events.append(dict(at=round(t, 2), who="band", plays="the first beat of the second set, unannounced")); t += 2.9
# 5. the third set. Nobody says anything, except once
t3 = t - .2; R3 = [1, 2, 3, 5, 6, 7, 8, 9, 10, 13, 14, 15, 16]; end3 = band("third", R3, t3, .47); say("c7-drums", at(7, .7, t3, R3), .11)
# 6. packing up, once more with the same sentence; and the three notes
t = say("q-piano", end3 + .9, .07) + .7; a = t; say("q-bass", t, .07); t = say("q-trombone", t + 1.7, .075) + .5; t = say("q-trumpet", t, .07) + 1.0; t = say("q-clarinet", t, .075) + .75
put(np.stack([norm(latch(6)) * .5, norm(latch(6)) * .86], 1), a - .5, gain=.09); three = {w: dict(notes=[q for q in T["third"][0][w]["notes"] if q[0] < 1.9] if w in ("trumpet", "clarinet", "piano") else []) for w in T["third"][0]}
y = sound.render([three], T["bpm"], raw=True); put(y / abs(y).max() * .3, t); events.append(dict(at=round(t, 2), who="band", plays="trumpet, clarinet and piano: G, B, D")); t += 2.6
# the band steps back a little while somebody speaks
on = np.zeros(len(out)); [on.__setitem__(slice(int((e["at"] - .12) * SR), int((e["end"] + .15) * SR)), 1.) for e in events if "says" in e]
k = int(.12 * SR); on = np.cumsum(np.r_[np.zeros(k), on]); on = (on[k:] - on[:-k]) / k; mix = out * (1 - .42 * on)[:, None]; n = int(t * SR)
rows = []; CLEAR = 7.5                                                                        # dB a line has to stand above the band, to an ear
for w, a0, ev in lines:
    e = events[ev]; a, b = int(e["at"] * SR), int(e["end"] * SR); d = 20 * np.log10(rms(ear(w[:b - a].mean(1))) / rms(ear(mix[a:b].mean(1)))); up = min(7.5, max(0, CLEAR - d)); put(w * 10 ** (up / 20), a0, talk); rows.append((d + up, up, e["who"], e["says"]))
y = (mix + talk)[:n]; y = np.tanh(y * 1.1) / 1.1; y /= abs(y).max() / .93; y[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]; assert np.isfinite(y).all()
sf.write(H / "new.wav", y, SR); events.sort(key=lambda e: e["at"]); (H / "what-happens.json").write_text(json.dumps(events, indent=1, ensure_ascii=False))
for ext, o in (("m4a", ["-c:a", "aac", "-b:a", "192k"]), ("mp3", ["-c:a", "libmp3lame", "-b:a", "192k"])): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(H / "new.wav"), *o, str(H / f"new.{ext}")], check=True)
[(H / f"new.{x}").rename(H / f"appointment.{x}") for x in ("wav", "m4a", "mp3")]; print(f"{n / SR:.1f} s"); print("voice over band, dB, weakest first:"); [print(f"  {d:5.1f} (+{u:.1f})  {w}: {s}") for d, u, w, s in sorted(rows)[:14]]

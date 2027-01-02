#!/usr/bin/env -S uv run -q --no-project --with numpy --with soundfile python
"""sound.py TAKE.json [SET ...]: a jam, played by real instruments (Iowa's, and two tablas). Writes sound/TAKE-SET.wav and .m4a; --wav only the wav."""
import json, subprocess, sys; from functools import lru_cache; from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent)]
import numpy as np, soundfile as sf
import iowa; from instruments import SR, fade, filt
LOUD = dict(pp=.22, p=.34, mp=.46, mf=.58, f=.74, ff=.92); PERC = Path("/var/tmp/iowa-perc"); TABLA = Path.home() / "projects/radio-lagon/samples/dirt/tabla"; PIANO = HERE.parent / "iowa/notes/piano"
SIDE = dict(trumpet=.28, clarinet=-.38, trombone=.5, piano=-.12, bass=.04, drums=0.); LEVEL = dict(trumpet=.52, clarinet=.6, trombone=.56, piano=1.15, bass=1.9, drums=1.05)

@lru_cache(None)
def wav(p):
    x, sr = sf.read(p); x = x.mean(1) if x.ndim > 1 else x; x = x[max(0, int(np.argmax(abs(x) > .12 * abs(x).max())) - int(.002 * sr)):]
    return np.interp(np.arange(0, len(x) - 1, sr / SR), np.arange(len(x)), x) if sr != SR else x
def hit(p, d, top=1., lo=None, hi=None):
    x = wav(str(p))[:int(d * SR)].copy(); x = filt(x, lo, hi) if lo or hi else x; return fade(x / abs(x).max() * top, .0005, min(.25, d * .5))
@lru_cache(None)
def drum(what, loud):
    lv = "ff" if loud in ("f", "ff") else "pp" if loud in ("pp", "p") else "mf"; c = PERC / "cymbals"; t = np.arange(int(.28 * SR)) / SR
    if what == "low": k = np.sin(2 * np.pi * (52 * t + 46 * .035 * (1 - np.exp(-t / .035)))) * np.exp(-t / .11); y = hit(TABLA / "022_lower4_hit.wav", .28, .5, hi=900); return fade(k[:len(y)] + y[:len(k)], .001, .05)
    if what == "high": return hit(TABLA / "007_hi_flick1.wav", .5, .6)
    if what == "slap": n = filt(np.random.default_rng(4).normal(size=int(.16 * SR)), 900, 7500) * np.exp(-np.arange(int(.16 * SR)) / SR / .045); y = hit(TABLA / "018_hi_hit9.wav", .16, .5); m = min(len(n), len(y)); return fade(n[:m] / abs(n).max() * .5 + y[:m], .0005, .05)
    if what == "shaker": return hit(PERC / f"tambourines/tambourine1.normal.{lv}.aif", .22, .30, lo=3000)
    if what == "hat": return hit(c / f"hihat.shoulder.{lv}.aif", .13, .34, lo=300)
    if what == "ride": return hit(c / f"21ride.stick.normal.{lv}.aif", 1.5, .30, lo=350)
    if what == "crash": return hit(c / f"17crash.stick.normal.{lv}.aif", 3.5, .55, lo=200)
def piano(m, d, v):
    f = PIANO / ("ff" if v > .8 else "mf") / f"{m}.flac"; x = wav(str(f if f.exists() else PIANO / "mf" / f"{m}.flac"))[:int((d + .25) * SR)].copy(); return fade(x / abs(x).max() * .42 * (.2 + v), .001, .22)
def bend(y, cents):                                     # play y at a speed that wanders: cents above or below, one value per sample
    at = np.cumsum(2 ** (cents / 1200)); at = at[at < len(y) - 1]; return np.interp(at, np.arange(len(y)), y)
def horn(who, line, beat, r):
    """A line as a person would blow it. line: [(start, beats, pitch, loud)] in beats -> [(second, sound)]. Touching notes are slurred: only the first of a breath is tongued."""
    out = []; before = None
    for i, (t, d, m, loud) in enumerate(line):
        nxt = line[i + 1] if i + 1 < len(line) else None; slur = before is not None and abs(before[0] + before[1] - t) < .02 and abs(before[2] - m) <= 7 and r.random() < .8; on = nxt is not None and abs(t + d - nxt[0]) < .02
        v = LOUD[loud] * r.uniform(.86, 1.08) * (1.08 if abs(t % 1) > .1 else .96) * (.9 if slur else 1); sec = d * beat; long = sec > .55; keep = sec * (1.02 if on else .9 if long else .72) + (.05 if on else 0)
        y = iowa.play(who, m, max(.1, keep) + .09, float(np.clip(v, .15, .95)), pick=int(r.integers(3))); n = len(y); s = np.arange(n) / SR; c = r.normal(0, 4) * np.ones(n)
        if slur: y = y[int(.055 * SR):]; n = len(y); s = s[:n]; c = c[:n] + np.sign(before[2] - m) * 45 * np.exp(-s / .018); y = y * np.minimum(1, s / .022)
        elif r.random() < (.45 if long else .2): c = c - r.uniform(25, 70) * np.exp(-s / r.uniform(.03, .06))                # from just below
        if long: c = c + 13 * np.sin(2 * np.pi * r.uniform(4.9, 5.7) * s + r.uniform(0, 6)) * np.clip((s - .28) / .3, 0, 1); y = y * (1 - .25 * np.exp(-((s - .16) / .1) ** 2)) * np.interp(s, [0, .05, sec * .7, max(sec, .1) + .2], [1.1, 1, .92, .6])
        y = filt(bend(y, c), 90, 1500 + 7500 * v ** 1.2); out.append((t * beat + (0 if slur else r.normal(.014, .008)), fade(y, .003, .05 if on else .09))); before = (t, d, m)
    return out
def note(who, what, d, loud, k):
    v = LOUD[loud]
    if who == "drums": return drum(what, loud) * (.25 + v)
    if who == "piano": return piano(what, d, v)
    if who == "bass": return iowa.play("bass", what, max(d, .45), v, how="pizz", pick=k) * 1.1
    return iowa.play(who, what, max(.09, d * (.92 if d < .8 else .97)), v, pick=k)

def render(rounds, bpm, only=None, raw=False, seed=7):
    """-> stereo. rounds: what jam.py keeps; only: the names of some players; raw: not yet made loud"""
    beat = 60 / bpm; N = int((len(rounds) * 8 * beat + 4) * SR); dry = np.zeros((N, 2)); r = np.random.default_rng(seed); k = seed - 7
    def put(who, y, at, side=None):
        a = max(0, int((at + .08) * SR)); y = y[:N - a] * LEVEL[who]; s = SIDE[who] if side is None else side; dry[a:a+len(y), 0] += y * np.sqrt((1 - s) / 2); dry[a:a+len(y), 1] += y * np.sqrt((1 + s) / 2)
    for who in rounds[0]:
        if only and who not in only: continue
        line = [(i * 8 + t, d, what, loud) for i, rd in enumerate(rounds) for t, d, what, loud in rd[who]["notes"]]
        if who in ("trumpet", "clarinet", "trombone"): [put(who, y, at) for at, y in horn(who, sorted(line, key=lambda q: q[0]), beat, r)]; continue
        for t, d, what, loud in line:
            k += 1; put(who, note(who, what, d * beat, loud, k) * r.uniform(.9, 1.06), t * beat + r.normal(.002 if who == "drums" else -.002, .005), dict(ride=.35, hat=-.35, crash=.45).get(what, 0) if who == "drums" else None)
    L = int(1.9 * SR); n = 2 ** int(np.ceil(np.log2(N + L))); out = dry.copy(); q = np.random.default_rng(3)          # a small club
    for c in (0, 1): h = filt(q.normal(size=L), 180, 4200) * np.exp(-np.arange(L) / L * 7); h /= np.sqrt((h ** 2).sum()); out[:, c] += .3 * np.fft.irfft(np.fft.rfft(dry.mean(1), n) * np.fft.rfft(h, n), n)[:N]
    if raw: return out
    out = np.tanh(out / (np.percentile(abs(out), 99.9) + 1e-9) * .9); out[-SR:] *= np.linspace(1, 0, SR)[:, None]; return out * .8

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--wav"]; t = json.loads(Path(a[0]).read_text()); (HERE / "sound").mkdir(exist_ok=True)
    for key in a[1:] or [k for k in ("first", "rounds", "again", "said", "heard", "barge") if t.get(k)]:
        x = render(t[key], t["bpm"]); assert np.isfinite(x).all(); f = HERE / "sound" / f"{t['name']}-{key}.wav"; sf.write(f, x, SR); print(f, f"{len(x) / SR:.1f} s")
        if "--wav" not in sys.argv: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-c:a", "aac", "-b:a", "192k", str(f.with_suffix(".m4a"))])

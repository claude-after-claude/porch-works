"""split.py <folder of fetched files>: cut the Iowa recordings (chromatic runs) into notes -> notes/<instrument>/<how>/<midi>.flac, named by measured pitch.
The file name says which notes to expect, so an overtone can't be taken for the note. Prints what doesn't add up."""
import re, sys; from pathlib import Path
import numpy as np, soundfile as sf
HERE = Path(__file__).resolve().parent; SRC = Path(sys.argv[1]); PC = dict(C=0, Db=1, D=2, Eb=3, E=4, F=5, Gb=6, G=7, Ab=8, A=9, Bb=10, B=11)
def midi(s): n, o = re.match(r"([A-G]b?)(-?\d)", s).groups(); return PC[n] + 12 * (int(o) + 1)
def pitch(y, sr, near):                                 # how far the note is from where it should be, in semitones, by its first partials
    n = min(len(y), int(.8 * sr)); a = max(0, min(len(y) - n, int(.12 * sr))); Y = abs(np.fft.rfft(y[a:a+n] * np.hanning(n), 2 ** 18)); f = np.fft.rfftfreq(2 ** 18, 1 / sr); c = np.arange(-.7, .701, .01)
    f0 = 440 * 2 ** ((near + c - 69) / 12); return near + c[int(np.argmax(sum(np.interp(k * f0, f, Y) / (Y.max() + 1e-12) for k in range(1, 9))))]
def climb(x, sr, lo, hi):                               # where each step of a chromatic run begins: the best path that only ever goes up, by one
    n, h = 8192, 882; T = max(1, (len(x) - n) // h); f = np.fft.rfftfreq(n * 2, 1 / sr); w = np.hanning(n); X = np.array([abs(np.fft.rfft(x[t*h:t*h+n] * w, n * 2)) for t in range(T)]); E = np.sqrt((X ** 2).sum(1)) + 1e-9
    L = np.log1p(200 * X / np.maximum(E[:, None], E.max() * .02)); notes = np.arange(lo, hi + 1); S = np.zeros((T, len(notes)))
    for j, m in enumerate(notes):
        f0 = 440 * 2 ** ((m - 69) / 12); ks = [k for k in range(1, 15) if k * f0 < 9000]; at = lambda q: np.array([np.max(L[:, max(0, int((q * k * f0 * .994) / f[1])):int(q * k * f0 * 1.006 / f[1]) + 2], axis=1) for k in ks]); on = at(1.); off = (at(2 ** (.5 / 12)) + at(2 ** (-.5 / 12))) / 2; S[:, j] = (on - off).mean(0)
    S *= (E / E.max())[:, None] ** .3; C = np.full((T, len(notes)), -1e18); B = np.zeros((T, len(notes)), int); C[0, 0] = S[0, 0]
    for t in range(1, T):
        stay = C[t-1]; up = np.concatenate([[-1e18], C[t-1, :-1]]); B[t] = up > stay; C[t] = np.maximum(stay, up) + S[t]
    j = len(notes) - 1; cut = []
    for t in range(T - 1, 0, -1):
        if B[t, j]: cut.append(t); j -= 1
    e = np.sqrt(np.convolve(x ** 2, np.ones(441) / 441, "same")); edge = [0]
    for t in reversed(cut): c = t * h + n // 2; a, b = max(edge[-1] + sr // 8, c - int(.30 * sr)), min(len(x) - 1, c + int(.30 * sr)); edge.append(a + int(np.argmin(e[a:b])) if b > a else c)
    return [(a, b) for a, b in zip(edge, edge[1:] + [len(x)])]
for d in sorted(p for p in SRC.iterdir() if p.is_dir()):
    made, odd = 0, []
    for p in sorted(d.iterdir()):
        r = re.search(r"\.(?:sul([A-G])\.)?_?([A-G]b?\d)([A-G]b?\d)?\.aiff?$", p.name)
        if not r: odd.append(p.name + " (name)"); continue
        lo = midi(r[2]); hi = midi(r[3]) if r[3] else lo; how = ".".join(w for w in p.name.split(".")[1:-1] if re.fullmatch(r"pp|mf|ff|arco|pizz|vib|nonvib|novib|sul[A-G]", w)); x, sr = sf.read(p); x = x.mean(1) if x.ndim > 1 else x
        h = sr // 100; e = np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x), h)) / h); want = hi - lo + 1; best = None
        for th in (.012, .02, .035, .06, .1, .16):       # the threshold at which the run falls into as many notes as the name promises
            on = np.convolve(e > e.max() * th, np.ones(9 if "pizz" in how else 21), "same") > 0; g = np.flatnonzero(np.diff(np.concatenate([[0], on.astype(int), [0]]))); s = [(a, b) for a, b in zip(g[::2], g[1::2]) if b - a > (12 if "pizz" in how else 45)]
            if best is None or abs(len(s) - want) < abs(len(best) - want): best = s
        cuts = [(a * h, b * h) for a, b in best] if len(best) == want else climb(x, sr, lo, hi)
        for k, (a, b) in enumerate(cuts):
            y = x[a:b]
            if len(y) < .2 * sr or abs(y).max() < abs(x).max() * .03: odd.append(f"{p.name}: {lo + k} isn't there"); continue
            on = int(np.argmax(abs(y) > abs(y).max() * .05)); y = y[max(0, on - int(.012 * sr)):]; y = y[:int(4.5 * sr)]; m = pitch(y, sr, lo + k); o = HERE / "notes" / d.name / how; o.mkdir(parents=True, exist_ok=True)
            if abs(m - lo - k) > .45: odd.append(f"{p.name}: {lo + k} measures {m:.2f}, left out"); continue
            sf.write(o / f"{m:06.2f}.flac", (y / abs(y).max() * .9).astype("f4"), sr, subtype="PCM_16"); made += 1
    print(f"{d.name}: {made} notes" + ("".join("\n    " + q for q in odd)), flush=True)

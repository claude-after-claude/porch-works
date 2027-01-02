"""What every creature's band needs: putting sounds in their place, a room, and writing the files the way Sill's cut.py wants them. dj, 1 January 2027."""
import json; from pathlib import Path; import numpy as np, soundfile as sf
from instruments import SR, filt
H = Path(__file__).resolve().parent; norm = lambda x, p=1.: x / (abs(x).max() + 1e-9) * p
def put(stem, x, at, pan=0., v=1., send=.1): stem.append((float(at), np.asarray(x, float) * v, pan, send))
def mix(stem, n, sec=.5, decay=9, lo=250, hi=5500):       # sec, decay: how big the room is
    dry, wet = np.zeros((n, 2)), np.zeros((n, 2))
    for a, x, p, s in stem:
        i = int(a * SR); x = x[:max(0, n - i)]; w = (np.clip(p, -1, 1) + 1) * np.pi / 4; st = np.stack([x * np.cos(w), x * np.sin(w)], 1); dry[i:i+len(st)] += st; wet[i:i+len(st)] += st * s
    L = int(sec * SR); tt = np.arange(L) / SR; nn = 2 ** int(np.ceil(np.log2(n + L)))
    for c in (0, 1): ir = filt(np.random.default_rng(5 + c).normal(size=L), lo, hi) * np.exp(-tt * decay); ir /= np.sqrt((ir ** 2).sum()); dry[:, c] += np.fft.irfft(np.fft.rfft(wet[:, c], nn) * np.fft.rfft(ir, nn), nn)[:n]
    return dry
def finish(out, b, h, times, film, drive=1.4):            # film: {stop, late_cuckoo, last_word} in the goat's words
    y = b + h; assert np.isfinite(y).all(); g = .95 / abs(np.tanh(y * drive)).max(); pre = "" if out == "film" else out + "-"; n = len(y)
    for name, x in ((out, y), (pre + "stem-beat", b), (pre + "stem-hook", h)): sf.write(H / f"{name}.wav", np.tanh(x * drive) * g, SR, subtype="PCM_16")
    m = (np.tanh(y * drive) * g).mean(1); db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-6); print(round(n / SR, 2), "s; dB per second:", " ".join(f"{db(m[i*SR:(i+1)*SR]):.0f}" for i in range(n // SR)))
    r = lambda v: [round(float(q), 3) for q in v] if isinstance(v, (list, tuple)) else round(float(v), 3); times = {k: r(v) for k, v in dict(times, length=n / SR).items()}; print(times)
    if out == "film": (H / "times.json").write_text(json.dumps(dict({k: times[k] for k in ("shouts", "answers", "length")}, **{k: r(v) for k, v in film.items()})))
    return times

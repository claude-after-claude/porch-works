"""Vealhurl's "whoo", said politely into a dictionary, sung out loud: the same voice, higher (it's a head voice that goes woo), swooping up, and held open at the end so it isn't a woof."""
import numpy as np, soundfile as sf, pyworld as pw
from pathlib import Path
H = Path(__file__).parent; x, sr = sf.read(H / "given/LL-Q1860-eng-Vealhurl-whoo.flac"); x = x[int(.225 * sr):int(.68 * sr)].astype(float)
f, t = pw.harvest(x, sr, f0_floor=90, f0_ceil=700); sp = pw.cheaptrick(x, f, t, sr); ap = pw.d4c(x, f, t, sr); v = np.flatnonzero(f > 0); print("said:", np.round(f[v][::6]).astype(int), len(f) * .005, "s")
a, b = v[0], v[-1]; N = 104; u = np.linspace(0, 1, N); src = a + (b - a) * np.interp(u, [0, .25, .8, 1], [0, .34, .62, .70]); lo = np.floor(src).astype(int); w = (src - lo)[:, None]; hi = np.minimum(lo + 1, len(f) - 1)     # stay in the vowel: the lips never close
S = sp[lo] ** (1 - w) * sp[hi] ** w; A = np.clip(ap[lo] * (1 - w) + ap[hi] * w, 0, 1); k = np.arange(S.shape[1]); S = np.stack([np.exp(np.interp(k / 1.03, k, np.log(r + 1e-12))) for r in S])                # the same mouth, wide open
F = 523.25 * 2 ** (np.interp(u, [0, .10, .30, .55, 1], [-11, -7, .4, 0, -2.6]) / 12); y = pw.synthesize(F, S.copy(order="C"), A.copy(order="C"), sr); t = np.arange(len(y)) / sr
y *= np.interp(t / t[-1], [0, .06, .30, .62, 1], [0, .55, 1, .85, 0]); y = np.tanh(y / abs(y).max() * 1.5); sf.write(H / "say/woo.flac", y / abs(y).max() * .95, sr); print("sung:", round(len(y) / sr, 3), "s, C5 at the top")

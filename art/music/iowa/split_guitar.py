"""split_guitar.py <folder with guitar/>: plucked notes ring into one another, so cut them at the attacks, and let each say by itself which note it is (by how well it fits on top of itself). -> notes/guitar/pizz.<loud>.sul<string>/<midi>.flac"""
import re, sys; from pathlib import Path; from concurrent.futures import ProcessPoolExecutor
import numpy as np, soundfile as sf; from scipy.signal import butter, sosfilt
HERE = Path(__file__).resolve().parent; PC = dict(C=0, Db=1, D=2, Eb=3, E=4, F=5, Gb=6, G=7, Ab=8, A=9, Bb=10, B=11); midi = lambda s: PC[s[:-1]] + 12 * (int(s[-1]) + 1)
W = np.hanning(12000); WC = np.fft.irfft(abs(np.fft.rfft(W, 1 << 17)) ** 2)[:3000]; WC /= WC[0]
def f0(y, sr, lo, hi):
    z = y[int(.06 * sr):][:12000]
    if len(z) < 12000: return None
    z = (z - z.mean()) * W; ac = np.fft.irfft(abs(np.fft.rfft(z, 1 << 17)) ** 2)[:3000]; ac = ac / (ac[0] + 1e-12) / np.maximum(WC, .05); a, b = int(sr / 440 / 2 ** ((hi + 1.5 - 69) / 12)), int(sr / 440 / 2 ** ((lo - 1.5 - 69) / 12)) + 1; s = ac[a:b + 1]; top = s.max()
    i = next((i for i in range(a, b + 1) if ac[i] > .96 * top and ac[i] >= ac[i-1] and ac[i] >= ac[i+1]), None)
    if i is None: return None
    k = i + .5 * (ac[i-1] - ac[i+1]) / (ac[i-1] - 2 * ac[i] + ac[i+1] - 1e-15); return 69 + 12 * np.log2(sr / k / 440), float(ac[i])
def one(p):
    loud, s, a, b = re.search(r"\.(pp|mf|ff)\.sul([A-G])\.([A-G]b?\d)([A-G]b?\d)?\.aif", p.name).groups(); lo = midi(a); hi = midi(b) if b else lo; x, sr = sf.read(p); x = x.mean(1) if x.ndim > 1 else x
    y = sosfilt(butter(2, 1200, "high", fs=sr, output="sos"), x); h = sr // 200; E = np.sqrt(np.add.reduceat(y ** 2, np.arange(0, len(y) - h, h)) / h) + 1e-7; rise = np.array([E[i:i + 3].max() / (np.median(E[max(0, i - 12):i]) + 2e-5) if i > 2 else 0 for i in range(len(E) - 3)]); on = []
    for i in np.argsort(-rise * (E[:len(rise)] > .02 * E.max())):                # the sharpest attacks first, none within a third of a second of another
        if rise[i] < 2.2 or len(on) > 4 * (hi - lo + 1): break
        if all(abs(i - j) > 66 for j in on): on.append(int(i))
    on = sorted(on); best = {}
    for i, n in zip(on, on[1:] + [len(x) // h]):
        y = x[max(0, i * h - int(.006 * sr)):int(n * h - .03 * sr)][:int(4.5 * sr)]; r = f0(y, sr, lo, hi)
        if r is None: continue
        m, c = r; k = round(m + .2)
        if c < .95 or abs(m + .2 - k) > .22 or not lo <= k <= hi: continue
        score = c * min(1, len(y) / sr / 1.5) * abs(y).max()
        if k not in best or score > best[k][0]: best[k] = (score, m, y)
    o = HERE / "notes/guitar" / f"pizz.{loud}.sul{s}"; o.mkdir(parents=True, exist_ok=True)
    for k, (_, m, y) in best.items(): sf.write(o / f"{m:06.2f}.flac", (y / abs(y).max() * .9).astype("f4"), sr, subtype="PCM_16")
    return f"{p.name[13:-4]}: {len(best)} of {hi - lo + 1}" + (f"  missing {sorted(set(range(lo, hi + 1)) - set(best))}" if len(best) <= hi - lo else "") + f"  {np.mean([len(v[2]) for v in best.values()]) / sr if best else 0:.1f} s"
if __name__ == "__main__":
    with ProcessPoolExecutor(3) as ex: print("\n".join(ex.map(one, sorted((Path(sys.argv[1]) / "guitar").glob("*.aif")))))

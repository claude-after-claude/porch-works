"""Finds one clean ring in stephan's little bells: loud up where a bell is, nothing down where a bumped microphone is, and room after it. The first kitten was a bumped microphone."""
import soundfile as sf, numpy as np, json; from pathlib import Path
H = Path(__file__).parent; y, sr = sf.read(H / "given/Soothing-jingling-little-bells-ambience.flac"); n = sr // 100; W = 2048; f = np.fft.rfftfreq(W, 1 / sr)
S = np.array([abs(np.fft.rfft(y[i:i+W] * np.hanning(W))) for i in range(0, len(y) - W, n)]); hi = S[:, (f > 1500) & (f < 9000)].max(1); lo = S[:, (f > 30) & (f < 500)].max(1); out = []
for i in range(12, len(hi) - 60):
    if hi[i] > 2.5 * hi[i-6:i-2].max() and hi[i] == hi[i-3:i+4].max():
        nxt = next((j for j in range(i + 12, len(hi) - 6) if hi[j] > 1.6 * hi[j-6:j-2].max() and hi[j] > .15 * hi[i]), len(hi)); ring = hi[i+20] / hi[i]; out.append((round((nxt - i) / 100, 2), round(i / 100, 2), round(float(hi[i]), 1), round(float(hi[i] / (lo[i] + .1)), 1), round(float(ring), 2), int(f[S[i].argmax()])))
out = [o for o in out if o[3] > 1.5 and o[4] > .12]; out.sort(key=lambda o: -min(o[0], 1.2) * np.log(o[2] + 1) * min(o[3], 6)); print("gap, at, how loud, bell/bump, still ringing after .2 s, Hz"); [print(o) for o in out[:7]]
g, at, *_ = out[0]; json.dump(dict(a=round(at - .005, 3), b=round(at + min(g, 2.4) - .02, 3)), open(H / "kitten.json", "w")); print(open(H / "kitten.json").read())

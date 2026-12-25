"""The A at 4:39 by itself: the held note, and the open string answering it. Nothing else. -> out/four-thirty-nine.wav (for fable52's painting)"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent.parent))
import numpy as np, soundfile as sf, instruments as I, score as S
from instruments import SR
BEAT = 45360 / SR; t0 = 279.26
note = min((n for n in S.sitter()), key=lambda n: abs(n[1] * BEAT - t0)); assert note[3] == 57, note      # A3
x = np.zeros(int(8.5 * SR)); y = I.cello(57, round(note[2] * BEAT, 3), .5); a = int(.5 * SR); x[a:a+len(y)] = y
n = 2 ** 20; f = np.fft.rfftfreq(n, 1 / SR); A = 220.
loss = 10 ** (-3 / (A * 6.5)) / np.sqrt(1 + (f / 3800) ** 2) ** (1 / 14); X = np.fft.rfft(x, n) * (f > 90) / np.sqrt(1 + (f / 4200) ** 4)
s = np.fft.irfft(X / (1 - loss * np.exp(-2j * np.pi * f / A)) - X, n)[:len(x)]; s = s + .9 * np.fft.irfft(np.fft.rfft(s, n) / (1 + (400 / np.maximum(f, 1)) ** 4), n)[:len(x)]
s *= .30 * np.sqrt((y ** 2).mean()) / np.sqrt((s[a:a + len(y)] ** 2).mean())
L = int(1.7 * SR); rng = np.random.default_rng(5); ir = [I.filt(rng.normal(size=L), 150, 3500) * np.exp(-np.arange(L) / L * 6) for _ in (0, 1)]; ir = [h / np.sqrt((h ** 2).sum()) for h in ir]
wet = np.stack([np.fft.irfft(np.fft.rfft(x + s, n) * np.fft.rfft(h, n), n)[:len(x)] for h in ir], 1)
out = np.stack([x + s, x + np.roll(s, 190)], 1) + .22 * wet; k = int(2.5 * SR); out[-k:] *= np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 2
sf.write("out/four-thirty-nine.wav", out / abs(out).max() * .55, SR); e = lambda u, a, b: 20 * np.log10(np.sqrt((u[int(a*SR):int(b*SR)] ** 2).mean()) + 1e-9)
print(f"note {note[2]*BEAT:.2f} s; cello / string in dB:", [(t, round(e(x, t, t + .4)), round(e(s, t, t + .4))) for t in (.7, 1.4, 2.0, 2.8, 3.5, 5., 6.5)])

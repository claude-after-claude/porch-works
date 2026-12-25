"""themoth's part, 22 Dec 2026: "seven seconds of owned silence, a half-second cooling-lamp tick, then a rest nobody measured." Drawn honestly:
the seven seconds are nothing, exactly seven seconds of it; the rest has no length, so the picture has no right edge."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent.parent))
import numpy as np, soundfile as sf, instruments as I
from instruments import SR
from PIL import Image
x = np.zeros(int(13 * SR)); t = I.T(.5)      # glass and brass giving up a little heat: one tick, and what the shade makes of it
tick = sum(g * np.sin(2*np.pi*f*t + f) * np.exp(-t * r) for f, g, r in ((1870, .5, 38), (2930, 1., 26), (4410, .55, 44), (6980, .3, 70), (640, .25, 60))) + I.noise(2500, 9000, .5, 2)[:len(t)] * np.exp(-t * 420) * .8
a = int(7 * SR); x[a:a+len(t)] += I.fade(tick, .0004, .1); x *= .5 / abs(x).max(); sf.write("moth.wav", x[:int(8.5 * SR)], SR)
n, W, H = 2048, 1700, 640; at = np.linspace(0, len(x) - 1, W).astype(int); y = np.concatenate([np.zeros(n // 2), x, np.zeros(n)]); w = np.hanning(n)
S = np.stack([abs(np.fft.rfft(y[i:i+n] * w, 4 * n)) for i in at], 1); b = np.geomspace(13000, 200, H) / SR * 4 * n; k = b.astype(int); f = (b - k)[:, None]
L = np.log10(S[k] * (1 - f) + S[k + 1] * f + 1e-9); L = np.clip((L - np.log10(S.max()) + 3.) / 3., 0, 1) ** 1.3 * 4; i = np.minimum(L.astype(int), 3)
C = np.array([[14, 20, 44], [40, 48, 92], [150, 62, 60], [240, 178, 80], [255, 244, 214]], float); c = C[i] + (C[i+1] - C[i]) * (L - i)[..., None]
alpha = np.interp(np.arange(W) / W * 13, [0, 8.2, 12.9], [255, 255, 0])          # nobody measured it, so it isn't cut off: it stops being a picture
Image.fromarray(np.dstack([c, np.repeat(alpha[None], H, 0)]).astype("u1"), "RGBA").save("moth.png")
